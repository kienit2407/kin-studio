#!/usr/bin/env python3
"""Persist and resolve kin-studio role models using only the Python standard library."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

MODES = {
    'cheap': {'work': 'gemini-4-hydrogen-medium', 'review': 'gemini-4-neon-high',
              'grade': 'gemini-4-hydrogen-high'},
    'budget': {'work': 'gemini-4-neon-medium', 'review': 'gemini-4-neon-high',
               'grade': 'gemini-4-hydrogen-high'},
    'heavy': {'work': 'gemini-4-neon-high', 'review': 'gemini-4-carbon-high',
              'grade': 'gemini-4-neon-high'},
}


def selection(mode='budget', straightforward=False):
    if mode not in MODES:
        raise ValueError('mode must be cheap, budget, or heavy')
    if straightforward and mode != 'budget':
        raise ValueError('--straightforward is only valid with budget')
    models = dict(MODES[mode])
    if straightforward:
        models['work'] = 'gemini-4-hydrogen-high'
    return {'version': 1, 'mode': mode, 'models': models}


def validate(value):
    if not isinstance(value, dict) or type(value.get('version')) is not int or value['version'] != 1:
        raise ValueError('expected a version 1 config object')
    mode, models = value.get('mode'), value.get('models')
    if not isinstance(mode, str) or mode not in MODES:
        raise ValueError('config mode must be cheap, budget, or heavy')
    if not isinstance(models, dict):
        raise ValueError('config requires a models object')
    allowed = [selection(mode)]
    if mode == 'budget':
        allowed.append(selection(mode, True))
    if not any(models == candidate['models'] for candidate in allowed):
        raise ValueError('model mapping does not match the selected mode; rerun setup')
    return value


def project_root(start=None):
    start = Path(start or Path.cwd()).expanduser().resolve()
    result = subprocess.run(['git', '-C', str(start), 'rev-parse', '--show-toplevel'],
                            capture_output=True, text=True)
    return Path(result.stdout.strip()) if result.returncode == 0 else start


def paths(root=None, global_config=None):
    return (project_root(root) / '.agents/kin-studio-config.json',
            Path(global_config).expanduser() if global_config else
            Path.home() / '.agents/kin-studio-config.json')


def read(path):
    try:
        return validate(json.loads(path.read_text(encoding='utf-8')))
    except (OSError, ValueError) as error:
        raise ValueError(f'{path}: {error}') from error


def resolve(root=None, global_config=None):
    for path in paths(root, global_config):
        if path.exists() or path.is_symlink():
            return read(path), str(path)
    return selection(), 'default (no config file)'


def save(path, value):
    validate(value)
    if path.is_symlink():
        raise ValueError(f'refusing to replace symlink: {path}')
    if path.exists():
        read(path)  # Do not silently overwrite malformed or unrelated config.
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent,
                                         prefix=f'.{path.name}.', delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(value, stream, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('set', 'show', 'resolve'):
        command = commands.add_parser(name)
        command.add_argument('--project-root', type=Path,
                             help='project directory (defaults to current Git root or cwd)')
        command.add_argument('--global-config', type=Path,
                             help='alternate global config path, useful for isolated checks')
        if name == 'set':
            command.add_argument('mode', choices=MODES)
            command.add_argument('--scope', choices=('global', 'project'), default='global')
            command.add_argument('--straightforward', action='store_true')
        elif name == 'resolve':
            command.add_argument('role', choices=('work', 'review', 'grade', 'escalate'))
    args = parser.parse_args(argv)
    try:
        if args.command == 'set':
            project, global_path = paths(args.project_root, args.global_config)
            destination = project if args.scope == 'project' else global_path
            save(destination, selection(args.mode, args.straightforward))
        value, source = resolve(args.project_root, args.global_config)
        if args.command == 'resolve':
            if args.role == 'escalate':
                print('gemini-4-carbon-high' if value['mode'] == 'heavy' else 'gemini-4-neon-high')
            else:
                print(value['models'][args.role])
        else:
            output = {**value, 'source': source}
            if args.command == 'set':
                output['saved_to'] = str(destination)
            print(json.dumps(output, indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, f'config error: {error}\n')


if __name__ == '__main__':
    main()
