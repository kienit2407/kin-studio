#!/usr/bin/env python3
"""Validate the skill inventory, frontmatter, local links and migration references."""
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit('Install check dependencies: python3 -m pip install -r scripts/requirements-check.txt')

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = set('''architect bare-repo-worktree blast-radius build-speed ci-release
decision-gate deep-question delegate diagnosing-bugs escalate fix-loop flow-diagram
foresee harness-handoff how implicit-state in-your-own-words ketchup kin-self-improve
kin-skill-creator kin-studio long-task optimize-performance perfect-docs probe-issue
production-gaps real-test recall security-check session-retro setup-kin-studio
show-me-your-work tdd typescript-best-practices ui unslop why write-for-human'''.split())
CORE = '''kin-studio kin-skill-creator setup-kin-studio delegate escalate real-test
session-retro production-gaps foresee decision-gate probe-issue long-task implicit-state
security-check flow-diagram optimize-performance unslop'''.split()
# Split obsolete identifiers so the migration scanner does not match its own rules.
OBSOLETE = [a + b for a, b in [('cl', 'aude'), ('son', 'net'), ('op', 'us'),
            ('hai', 'ku'), ('fa', 'ble'), ('quoc', '-studio'), ('quoc', '-skill'),
            ('quoc', '-self'), ('auto', 'research'), ('code-literature', '-review'),
            ('llama', 'cpp')]]


def check():
    failures = []
    skills = {p.parent.name: p for p in ROOT.glob('*/SKILL.md')}
    if set(skills) != EXPECTED:
        failures.append(f'inventory mismatch: missing={EXPECTED - set(skills)}, extra={set(skills) - EXPECTED}')
    for folder in ROOT.iterdir():
        if folder.is_dir() and not folder.name.startswith('.') and folder.name not in ('docs', 'scripts'):
            if not (folder / 'SKILL.md').is_file():
                failures.append(f'{folder.name}: missing SKILL.md')
    for name, path in skills.items():
        text = path.read_text(encoding='utf-8')
        match = re.match(r'\A---\n(.*?)\n---(?:\n|$)', text, re.S)
        if not match:
            failures.append(f'{name}: missing YAML frontmatter')
            continue
        try:
            data = yaml.safe_load(match.group(1))
            if not isinstance(data, dict):
                raise ValueError('frontmatter must be a mapping')
            if len(name) > 64 or data.get('name') != name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
                raise ValueError('name must match folder and use lowercase hyphens')
            if not isinstance(data.get('description'), str) or not data['description'].strip() or len(data['description']) > 1024:
                raise ValueError('description must be nonempty text, at most 1024 characters')
            if set(data) - {'name', 'description', 'license', 'metadata', 'allowed-tools'}:
                raise ValueError('unsupported manifest fields; use documented skill metadata')
        except (yaml.YAMLError, ValueError) as error:
            failures.append(f'{name}: {error}')
    if (ROOT / 'core.txt').read_text().splitlines() != CORE:
        failures.append('core.txt must list the 17 intended core skills in order')
    for path in ROOT.rglob('*'):
        if not path.is_file() or '.git' in path.parts or '__pycache__' in path.parts:
            continue
        if path.name.startswith('._') or path.suffix in ('.pyc', '.pyo'):
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            failures.append(f'{path.relative_to(ROOT)}: unexpected binary artifact')
            continue
        if path.suffix == '.md':
            for link in re.findall(r'\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text):
                if re.match(r'[a-z]+:', link, re.I) or link.startswith('#'):
                    continue
                destination = link.split('#', 1)[0]
                if destination and not (path.parent / destination).exists():
                    failures.append(f'{path.relative_to(ROOT)}: broken link {link}')
        if path.name in ('LICENSE', 'THIRD-PARTY-NOTICES.md'):
            continue
        if path == ROOT / 'README.md':
            text = text.partition('\n## Credits\n')[0]
        for obsolete in OBSOLETE:
            if obsolete in text.lower():
                failures.append(f'{path.relative_to(ROOT)}: obsolete reference {obsolete}')
    for name in ('.' + 'cl' + 'aude-plugin', 'hooks', 'auto' + 'research-create',
                 'auto' + 'research-finalize', 'auto' + 'research-hooks',
                 'code-literature' + '-review', 'llama' + 'cpp', 'llama' + 'cpp-quantize',
                 'llama' + 'cpp-speed'):
        if (ROOT / name).exists():
            failures.append(f'removed path still exists: {name}')
    return failures


if __name__ == '__main__':
    problems = check()
    if problems:
        print('\n'.join(f'FAIL: {problem}' for problem in problems))
        sys.exit(1)
    print('ok - 38 skills, valid YAML names/descriptions, 17 core entries, local links and migration scan')
