import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location('config', ROOT / 'kin-studio/config.py')
config = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(config)


class ConfigTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.project = self.root / 'project'
        self.project.mkdir()
        self.global_path = self.root / 'global/config.json'

    def test_defaults_do_not_write_files(self):
        value, source = config.resolve(self.project, self.global_path)
        self.assertEqual(value['mode'], 'budget')
        self.assertEqual(value['models']['work'], 'gemini-4-neon-medium')
        self.assertEqual(source, 'default (no config file)')
        self.assertFalse(self.global_path.exists())
        self.assertFalse((self.project / '.agents').exists())

    def test_global_persistence_and_complete_project_precedence(self):
        config.save(self.global_path, config.selection('heavy'))
        value, source = config.resolve(self.project, self.global_path)
        self.assertEqual(value['models']['review'], 'gemini-4-carbon-high')
        self.assertEqual(source, str(self.global_path))
        local = self.project / '.agents/kin-studio-config.json'
        config.save(local, config.selection('cheap'))
        value, source = config.resolve(self.project, self.global_path)
        self.assertEqual(value, config.selection('cheap'))
        self.assertEqual(source, str(local))
        local.unlink()
        self.assertEqual(config.resolve(self.project, self.global_path)[0]['mode'], 'heavy')

    def test_budget_alternative_persists_without_changing_other_roles(self):
        value = config.selection('budget', True)
        config.save(self.global_path, value)
        self.assertEqual(config.read(self.global_path)['models']['work'], 'gemini-4-hydrogen-high')
        self.assertEqual(value['models']['review'], 'gemini-4-neon-high')
        self.assertEqual(value['models']['grade'], 'gemini-4-hydrogen-high')
        with self.assertRaises(ValueError):
            config.selection('heavy', True)

    def test_invalid_project_cannot_silently_fall_back(self):
        config.save(self.global_path, config.selection())
        local = self.project / '.agents/kin-studio-config.json'
        local.parent.mkdir()
        local.write_text('{broken')
        with self.assertRaises(ValueError):
            config.resolve(self.project, self.global_path)
        with self.assertRaises(ValueError):
            config.save(local, config.selection('heavy'))
        self.assertEqual(local.read_text(), '{broken')

    def test_invalid_or_mismatched_mapping_is_rejected(self):
        for value in [None, [], {}, {'version': True, 'mode': 'cheap'},
                      {'version': 1, 'mode': [], 'models': {}},
                      {'version': 1, 'mode': 'cheap', 'models': config.selection('heavy')['models']}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                config.validate(value)

    def test_symlink_is_preserved_and_atomic_save_has_no_leftovers(self):
        config.save(self.global_path, config.selection('cheap'))
        link = self.root / 'link.json'
        link.symlink_to(self.global_path)
        with self.assertRaises(ValueError):
            config.save(link, config.selection('heavy'))
        self.assertTrue(link.is_symlink())
        self.assertEqual(config.read(self.global_path)['mode'], 'cheap')
        self.assertEqual(list(self.global_path.parent.iterdir()), [self.global_path])

    def test_cli_reads_saved_roles_from_new_processes(self):
        prefix = [sys.executable, '-B', str(ROOT / 'kin-studio/config.py')]
        context = ['--project-root', str(self.project), '--global-config', str(self.global_path)]
        for mode, roles in config.MODES.items():
            saved = subprocess.run(prefix + ['set', mode] + context, capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(saved.stdout)['saved_to'], str(self.global_path))
            for role, expected in roles.items():
                resolved = subprocess.run(prefix + ['resolve', role] + context,
                                          capture_output=True, text=True, check=True)
                self.assertEqual(resolved.stdout.strip(), expected)
            expected = 'gemini-4-carbon-high' if mode == 'heavy' else 'gemini-4-neon-high'
            result = subprocess.run(prefix + ['resolve', 'escalate'] + context,
                                    capture_output=True, text=True, check=True)
            self.assertEqual(result.stdout.strip(), expected)

    def test_global_write_reports_shadowing_project_selection(self):
        local = self.project / '.agents/kin-studio-config.json'
        config.save(local, config.selection('cheap'))
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'kin-studio/config.py'),
                                 'set', 'heavy', '--project-root', str(self.project),
                                 '--global-config', str(self.global_path)],
                                capture_output=True, text=True, check=True)
        value = json.loads(result.stdout)
        self.assertEqual(value['saved_to'], str(self.global_path))
        self.assertEqual(value['source'], str(local))
        self.assertEqual(value['mode'], 'cheap')

    def test_subdirectory_resolves_git_root(self):
        subprocess.run(['git', 'init', '-q', str(self.project)], check=True)
        child = self.project / 'src/nested'
        child.mkdir(parents=True)
        local = self.project / '.agents/kin-studio-config.json'
        config.save(local, config.selection('cheap'))
        self.assertEqual(config.resolve(child, self.global_path)[1], str(local.resolve()))


if __name__ == '__main__':
    unittest.main()
