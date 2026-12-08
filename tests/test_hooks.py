"""Tests for the Cofounder hooks. Run with: python3 -m unittest discover -s tests -v

Each test copies the template into a disposable Git repository and runs the hook the
way Claude Code and Codex do: JSON on stdin, project as the working directory.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

TEMPLATE = Path(__file__).resolve().parents[1] / 'template'


class HookTestCase(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name).resolve() / 'project'
        shutil.copytree(TEMPLATE, self.repo, symlinks=True)
        self.git('init', '-b', 'main')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'user.name', 'Test')
        self.git('add', '.')
        self.git('commit', '-m', 'Template')

    def git(self, *args):
        return subprocess.run(['git', '-C', str(self.repo), *args], check=True,
                              capture_output=True, text=True)

    def run_hook(self, name, payload=None, cwd=None):
        return subprocess.run(['sh', str(self.repo / '.agents/hooks' / name)],
                              cwd=cwd or self.repo,
                              input=json.dumps(payload or {'hook_event_name': 'Stop'}),
                              capture_output=True, text=True, timeout=60)

    def write_check(self, body):
        scripts = self.repo / 'scripts'
        scripts.mkdir(exist_ok=True)
        check = scripts / 'check'
        check.write_text('#!/bin/sh\n' + body + '\n')
        check.chmod(0o755)
        return check


class SessionStartTests(HookTestCase):
    def test_uninitialized_project_points_to_kickoff(self):
        result = self.run_hook('session-start.sh', {'source': 'startup'})
        self.assertEqual(result.returncode, 0)
        self.assertIn('kickoff', result.stdout)
        self.assertIn('Resume this project', result.stdout)

    def test_initialized_project_shows_resume_and_branch(self):
        agents = self.repo / 'AGENTS.md'
        agents.write_text(agents.read_text().split('\n', 1)[1])
        result = self.run_hook('session-start.sh', {'source': 'resume'})
        self.assertEqual(result.returncode, 0)
        self.assertNotIn('not been set up', result.stdout)
        self.assertIn('Git branch: main', result.stdout)
        self.assertIn('AGENTS.md', result.stdout)  # listed as uncommitted

    def test_runs_from_a_subdirectory(self):
        result = self.run_hook('session-start.sh', cwd=self.repo / 'docs')
        self.assertEqual(result.returncode, 0)
        self.assertIn('Resume this project', result.stdout)

    def test_outside_git_does_not_fail(self):
        shutil.rmtree(self.repo / '.git')
        result = self.run_hook('session-start.sh')
        self.assertEqual(result.returncode, 0)


class StopCheckTests(HookTestCase):
    def test_no_check_script_allows_stop(self):
        result = self.run_hook('stop-check.sh')
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {})

    def test_passing_check_allows_stop_with_valid_json(self):
        self.write_check('exit 0')
        result = self.run_hook('stop-check.sh')
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {})

    def test_failing_check_blocks_with_reason_on_stderr(self):
        self.write_check('echo "2 tests failed: checkout total"; exit 1')
        result = self.run_hook('stop-check.sh')
        self.assertEqual(result.returncode, 2)
        self.assertIn('scripts/check failed', result.stderr)
        self.assertIn('checkout total', result.stderr)

    def test_does_not_loop_when_already_continuing(self):
        self.write_check('exit 1')
        result = self.run_hook('stop-check.sh', {'stop_hook_active': True})
        self.assertEqual(result.returncode, 0)

    def test_skips_rerun_when_nothing_changed(self):
        counter = self.repo / 'runs'
        self.write_check(f'echo run >> "{counter}"; exit 0')
        self.git('add', 'scripts')
        self.git('commit', '-m', 'Add check')
        counter_rel = 'runs'
        (self.repo / '.git/info/exclude').write_text(counter_rel + '\n')
        self.run_hook('stop-check.sh')
        self.run_hook('stop-check.sh')
        self.assertEqual(counter.read_text().count('run'), 1)
        (self.repo / 'docs/BACKLOG.md').write_text('changed\n')
        self.run_hook('stop-check.sh')
        self.assertEqual(counter.read_text().count('run'), 2)

    def test_failure_is_not_remembered_as_a_pass(self):
        self.write_check('exit 1')
        self.assertEqual(self.run_hook('stop-check.sh').returncode, 2)
        self.assertEqual(self.run_hook('stop-check.sh').returncode, 2)

    def test_non_executable_check_is_ignored(self):
        self.write_check('exit 1').chmod(0o644)
        self.assertEqual(self.run_hook('stop-check.sh').returncode, 0)

    def test_outside_git_allows_stop(self):
        shutil.rmtree(self.repo / '.git')
        self.write_check('exit 1')
        result = self.run_hook('stop-check.sh')
        self.assertEqual(result.returncode, 0)


if __name__ == '__main__':
    unittest.main()
