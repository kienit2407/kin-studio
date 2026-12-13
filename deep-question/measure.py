#!/usr/bin/env python3
"""Summarize explicit agy JSON result envelopes, one completed fresh run per input file."""
import argparse
import json
import math
from pathlib import Path
import sys


def percentile(values, fraction):
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(fraction * len(ordered)))]


def summarize(paths):
    durations, words, tokens = [], [], []
    for path in paths:
        try:
            result = json.loads(path.read_text(encoding='utf-8'))
            if not isinstance(result, dict) or result.get('status') != 'SUCCESS':
                raise ValueError('expected successful agy --output-format json envelope')
            duration = result.get('duration_seconds')
            if type(duration) not in (int, float) or not math.isfinite(duration) or duration < 0:
                raise ValueError('missing or invalid duration_seconds')
            response = result.get('response')
            if not isinstance(response, str):
                raise ValueError('missing response text')
            usage = result.get('usage')
            total = usage.get('total_tokens') if isinstance(usage, dict) else None
            if type(total) is not int or total < 0:
                raise ValueError('missing or invalid usage.total_tokens')
        except (OSError, ValueError) as error:
            raise ValueError(f'{path}: {error}') from error
        durations.append(duration)
        words.append(len(response.split()))
        tokens.append(total)
    if not durations:
        raise ValueError('no runs supplied; no percentiles available')
    return {'runs': len(durations), **{
        name: {f'p{int(fraction * 100)}': percentile(values, fraction) for fraction in (.5, .75, .9)}
        for name, values in [('duration_seconds', durations), ('final_words', words), ('total_tokens', tokens)]}}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path, nargs='+')
    args = parser.parse_args(argv)
    try:
        print(json.dumps(summarize(args.inputs), indent=2))
    except ValueError as error:
        parser.exit(2, f'metrics error: {error}\n')


if __name__ == '__main__':
    main()
