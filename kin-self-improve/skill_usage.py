#!/usr/bin/env python3
"""Count skill reads and inferred corrections in explicitly supplied agy stream-json exports."""
import argparse
from collections import Counter
from datetime import datetime, timezone, timedelta
import json
from pathlib import Path
import re
import sys

SKILL_PATH = re.compile(r'(?:^|[/\\])([a-z0-9-]+)/SKILL\.md\b')
SLASH = re.compile(r'(?<!\w)/([a-z0-9-]+)\b')
THEMES = {
    'too long': r'dài quá|quá dài|too long|verbose|shorter',
    'wrong': r'\bsai\b|không đúng|\bwrong\b|incorrect|not right',
    'redo': r'(làm|sửa|thử|chạy) lại|\bredo\b',
    'language': r'tiếng (anh|việt)|english|vietnamese',
    'format': r'markdown|định dạng|\bformat\b|\bbảng\b|\btable\b',
    'path': r'đường dẫn|absolute path|abs path',
    'missing': r'thiếu|missing|forgot|quên',
    'stop': r'\bđừng\b|\bdon.t\b|\bstop\b',
}


def installed(project, extra_roots=()):
    roots = [Path.home() / '.agents/skills', Path.home() / '.gemini/antigravity/skills',
             Path.home() / '.gemini/config/skills', project / '.agents/skills', *extra_roots]
    return {p.name for root in roots if root.is_dir() for p in root.iterdir()
            if (p / 'SKILL.md').is_file()}


def text_content(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return ' '.join(b['text'] for b in content if isinstance(b, dict)
                        and b.get('type') == 'text' and isinstance(b.get('text'), str))
    return ''


def scan(path, known, cutoff):
    """One export per fresh run; never inspect tool output for skill usage."""
    uses, corrections, recent, seen = Counter(), [], set(), set()
    malformed = unsupported = user_messages = recognized = 0
    fallback = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError('expected object')
            stamp = event.get('timestamp')
            moment = datetime.fromisoformat(stamp.replace('Z', '+00:00')) if stamp else fallback
            if moment.tzinfo is None:
                raise ValueError('timestamp must include timezone')
        except (ValueError, TypeError, AttributeError):
            malformed += 1
            continue
        if moment < cutoff:
            continue
        kind = event.get('event')
        if kind in ('init', 'result'):
            recognized += 1
            continue
        if kind == 'user':
            message = event.get('message')
            text = text_content(message.get('content')) if isinstance(message, dict) else ''
            if text:
                recognized += 1
                user_messages += 1
                themes = [key for key, pattern in THEMES.items() if re.search(pattern, text, re.I)]
                if themes and recent:
                    corrections.append({'skills': sorted(recent), 'themes': themes,
                                        'text': text[:140], 'line': number})
                recent = set()
                names = {name for name in SLASH.findall(text) if name in known}
                uses.update(names)
                recent.update(names)
            else:
                unsupported += 1
            continue
        if kind != 'step_update' or not isinstance(event.get('step_update'), dict):
            unsupported += 1
            continue
        step = event['step_update']
        recognized += 1
        if step.get('step_type') == 'user_input':
            # Output-only streams lack user text. Never attribute across an unknown turn.
            recent = set()
            continue
        if step.get('step_type') != 'tool' or step.get('state') != 'DONE':
            continue
        index = step.get('step_index')
        if type(index) is not int:
            unsupported += 1
            continue
        conversation = step.get('conversation_id')
        if conversation is not None and not isinstance(conversation, str):
            unsupported += 1
            continue
        key = (conversation, index)
        if key in seen:
            continue
        seen.add(key)
        info = step.get('tool_info')
        if isinstance(info, dict) and info.get('error'):
            continue
        parameters = info.get('parameters') if isinstance(info, dict) else None
        if not isinstance(parameters, dict):
            unsupported += 1
            continue
        # Count explicit file/command paths in parameters, never names merely quoted by an answer.
        names = set(SKILL_PATH.findall(json.dumps(parameters, ensure_ascii=False)))
        uses.update(names)
        recent.update(names)
    return {'path': str(path), 'uses': dict(uses), 'corrections': corrections,
            'malformed_lines': malformed, 'unsupported_events': unsupported,
            'recognized_events': recognized, 'user_messages': user_messages}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', nargs='+', type=Path, help='single-run JSONL exports or directories')
    parser.add_argument('--project-root', type=Path, default=Path.cwd())
    parser.add_argument('--skills-root', action='append', type=Path, default=[])
    parser.add_argument('--days', type=int, default=7)
    parser.add_argument('--corrections', action='store_true')
    parser.add_argument('--top', type=int, default=8)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    if args.days <= 0 or args.top <= 0:
        parser.error('--days and --top must be positive')
    files = set()
    for source in args.inputs:
        source = source.expanduser().resolve()
        if source.is_dir():
            files.update(source.rglob('*.jsonl'))
        elif source.is_file():
            files.add(source)
        else:
            parser.error(f'input not found: {source}')
    if not files:
        parser.error('no JSONL exports found; no usage conclusion can be drawn')
    known = installed(args.project_root.expanduser().resolve(),
                      [p.expanduser() for p in args.skills_root])
    cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)
    try:
        reports = [scan(path, known, cutoff) for path in sorted(files)]
    except (OSError, UnicodeError) as error:
        parser.exit(2, f'cannot read export: {error}\n')
    calls, runs, themes, samples = Counter(), Counter(), {}, {}
    for report in reports:
        calls.update(report['uses'])
        runs.update(report['uses'].keys())
        for correction in report['corrections']:
            for skill in correction['skills']:
                themes.setdefault(skill, Counter()).update(correction['themes'])
                samples.setdefault(skill, []).append(correction['text'])
    rows = [{'skill': name, 'runs': runs[name], 'calls': calls[name], 'installed': name in known}
            for name in sorted(known | set(calls), key=lambda n: (-runs[n], n))]
    summary = {'exports_scanned': len(reports), 'recognized_events': sum(r['recognized_events'] for r in reports),
               'malformed_lines': sum(r['malformed_lines'] for r in reports),
               'unsupported_events': sum(r['unsupported_events'] for r in reports),
               'user_messages': sum(r['user_messages'] for r in reports),
               'window_days': args.days, 'skills': rows,
               'limitations': 'Counts cover supplied exports only; missing timestamps use file mtime. '
                              'One file is one run. No usage is not proof a skill is unused. '
                              'Corrections require exported user events and are heuristic.'}
    if args.corrections:
        summary['corrections'] = [{'skill': name, 'themes': dict(themes[name]), 'samples': samples[name][:3]}
                                  for name in sorted(themes, key=lambda n: -sum(themes[n].values()))[:args.top]]
    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print(f"exports: {summary['exports_scanned']} | recognized events: {summary['recognized_events']} | "
              f"malformed lines: {summary['malformed_lines']} | unsupported events: {summary['unsupported_events']}")
        print('skill                          runs   calls')
        for row in rows:
            print(f"{row['skill'] + ('' if row['installed'] else '*'):30} {row['runs']:5} {row['calls']:7}")
        if args.corrections:
            print(json.dumps(summary['corrections'], ensure_ascii=False, indent=2))
        print(summary['limitations'])
        print('* means referenced in exports but not found in the selected skill roots')
    if not summary['recognized_events']:
        print('No supported events in window; no usage conclusion can be drawn.', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
