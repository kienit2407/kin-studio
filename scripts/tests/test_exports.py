from datetime import datetime, timedelta, timezone
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


usage = load('usage', 'kin-self-improve/skill_usage.py')
metrics = load('metrics', 'deep-question/measure.py')


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.cutoff = datetime.now(timezone.utc) - timedelta(days=7)

    def export(self, events):
        path = self.root / 'run.jsonl'
        path.write_text('\n'.join(json.dumps(e) for e in events) + '\n')
        return path

    def tool(self, state='DONE'):
        return {'event': 'step_update', 'step_update': {
            'conversation_id': 'session', 'step_index': 2, 'state': state, 'step_type': 'tool',
            'tool_info': {'name': 'read_file', 'parameters': {'path': '/project/.agents/skills/ui/SKILL.md'},
                          'output': '/project/.agents/skills/foresee/SKILL.md'}}}

    def test_counts_finished_tool_once_and_ignores_output_and_answer_mentions(self):
        path = self.export([self.tool('ACTIVE'), self.tool(), self.tool(),
                            {'event': 'result', 'result': {'response': '/skills/foresee/SKILL.md'}}])
        report = usage.scan(path, {'ui', 'foresee'}, self.cutoff)
        self.assertEqual(report['uses'], {'ui': 1})
        self.assertEqual(report['corrections'], [])

    def test_corrections_require_explicit_user_input_and_reset_at_unknown_turn(self):
        path = self.export([self.tool(), {'event': 'user', 'message': {'content': 'Sai rồi, sửa lại'}},
                            {'event': 'user', 'message': {'content': 'Sai nữa'}}])
        report = usage.scan(path, {'ui'}, self.cutoff)
        self.assertEqual(len(report['corrections']), 1)
        self.assertEqual(report['corrections'][0]['skills'], ['ui'])
        path = self.export([self.tool(), {'event': 'step_update', 'step_update': {'step_type': 'user_input'}},
                            {'event': 'user', 'message': {'content': 'wrong'}}])
        self.assertEqual(usage.scan(path, {'ui'}, self.cutoff)['corrections'], [])

    def test_malformed_unsupported_and_old_records_do_not_become_usage(self):
        old = self.tool()
        old['timestamp'] = '2000-01-01T00:00:00Z'
        path = self.export([None, old, {'event': 'unknown'}, {'event': 'init'}])
        with path.open('a') as stream:
            stream.write('{invalid\n')
        report = usage.scan(path, {'ui'}, self.cutoff)
        self.assertEqual(report['uses'], {})
        self.assertEqual(report['malformed_lines'], 2)
        self.assertEqual(report['unsupported_events'], 1)

    def test_only_known_slash_commands_count_as_skills(self):
        path = self.export([{'event': 'user', 'message': {'content': '/ui then /unrelated'}}])
        self.assertEqual(usage.scan(path, {'ui'}, self.cutoff)['uses'], {'ui': 1})

    def test_failed_tools_and_invalid_conversation_ids_are_not_usage(self):
        failed = self.tool()
        failed['step_update']['tool_info']['error'] = {'message': 'file not found'}
        invalid = self.tool()
        invalid['step_update']['conversation_id'] = {'invalid': 'object'}
        report = usage.scan(self.export([failed, invalid]), {'ui'}, self.cutoff)
        self.assertEqual(report['uses'], {})
        self.assertEqual(report['unsupported_events'], 1)

    def test_empty_metrics_and_invalid_envelopes_fail(self):
        with self.assertRaises(ValueError):
            metrics.summarize([])
        path = self.root / 'run.json'
        for value in [[], {'status': 'ERROR'}, {'status': 'SUCCESS', 'duration_seconds': -1},
                      {'status': 'SUCCESS', 'duration_seconds': float('nan')},
                      {'status': 'SUCCESS', 'duration_seconds': 1, 'response': 'ok', 'usage': {}}]:
            path.write_text(json.dumps(value))
            with self.subTest(value=value), self.assertRaises(ValueError):
                metrics.summarize([path])

    def test_native_json_metrics(self):
        paths = []
        for i, duration in enumerate([3.5, 1, 9, 4]):
            path = self.root / f'run{i}.json'
            path.write_text(json.dumps({'status': 'SUCCESS', 'duration_seconds': duration,
                                        'response': 'two words', 'usage': {'total_tokens': 200 + i}}))
            paths.append(path)
        report = metrics.summarize(paths)
        self.assertEqual(report['runs'], 4)
        self.assertEqual(report['duration_seconds']['p50'], 4)
        self.assertEqual(report['final_words']['p90'], 2)


if __name__ == '__main__':
    unittest.main()
