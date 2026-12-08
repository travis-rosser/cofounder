"""Structural checks that keep the template honest. Run with:
python3 -m unittest discover -s tests -v
"""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / 'template'
SKILLS = TEMPLATE / '.agents/skills'
EXPECTED_SKILLS = {'kickoff', 'brainstorm', 'build', 'review', 'design', 'qa', 'launch',
                   'parallel'}
CREATED_LATER = {'docs/DESIGN.md'}  # made with the first screen


def frontmatter(path):
    text = path.read_text()
    match = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not match:
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(':')
        fields[key.strip()] = value.strip()
    return fields


class TemplateTests(unittest.TestCase):
    def test_agents_md_stays_short(self):
        lines = (TEMPLATE / 'AGENTS.md').read_text().splitlines()
        self.assertLess(len(lines), 200, 'AGENTS.md is loaded every session; keep it short')

    def test_agents_md_starts_uninitialized(self):
        first = (TEMPLATE / 'AGENTS.md').read_text().splitlines()[0]
        self.assertIn('cofounder:uninitialized', first)

    def test_claude_and_gemini_import_only_agents_md(self):
        for name in ('CLAUDE.md', 'GEMINI.md'):
            self.assertEqual((TEMPLATE / name).read_text().strip(), '@AGENTS.md', name)

    def test_every_skill_has_valid_frontmatter(self):
        found = {p.name for p in SKILLS.iterdir() if p.is_dir()}
        self.assertEqual(found, EXPECTED_SKILLS)
        for name in found:
            fields = frontmatter(SKILLS / name / 'SKILL.md')
            self.assertEqual(fields.get('name'), name)
            self.assertTrue(20 < len(fields.get('description', '')) <= 1024, name)

    def test_every_skill_is_listed_in_agents_md(self):
        agents = (TEMPLATE / 'AGENTS.md').read_text()
        for name in EXPECTED_SKILLS:
            self.assertIn(f'`{name}`', agents)

    def test_claude_skill_links_point_at_shared_skills(self):
        links = TEMPLATE / '.claude/skills'
        self.assertEqual({p.name for p in links.iterdir()}, EXPECTED_SKILLS)
        for link in links.iterdir():
            self.assertTrue(link.is_symlink(), link)
            self.assertEqual(link.resolve(), (SKILLS / link.name).resolve())
            self.assertTrue((link / 'SKILL.md').is_file())

    def test_hook_configs_are_valid_and_point_at_real_scripts(self):
        for config in ('.claude/settings.json', '.codex/hooks.json'):
            data = json.loads((TEMPLATE / config).read_text())
            self.assertEqual(set(data['hooks']), {'SessionStart', 'Stop'}, config)
            for groups in data['hooks'].values():
                for group in groups:
                    for hook in group['hooks']:
                        script = re.search(r'\.agents/hooks/[\w-]+\.sh', hook['command'])
                        self.assertTrue(script, hook['command'])
                        self.assertTrue((TEMPLATE / script.group(0)).is_file())

    def test_markdown_links_to_template_files_resolve(self):
        for path in list(TEMPLATE.rglob('*.md')):
            if '.claude/skills' in str(path):
                continue
            for target in re.findall(r'`((?:docs|\.agents)/[\w./-]+\.md)`', path.read_text()):
                if '<' in target or 'YYYY' in target or target in CREATED_LATER or 'handoffs' in target:
                    continue
                self.assertTrue((TEMPLATE / target).exists(), f'{path}: {target}')

    def test_no_secrets_template_files_tracked(self):
        ignore = (TEMPLATE / '.gitignore').read_text().splitlines()
        self.assertIn('.env', ignore)
        self.assertIn('.claude/settings.local.json', ignore)


if __name__ == '__main__':
    unittest.main()
