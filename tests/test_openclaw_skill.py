"""Checks for the OpenClaw package (openclaw/human-voice), the one published on ClawHub.

Run: python -m unittest discover -s tests
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, 'openclaw', 'human-voice')
SCRIPT = os.path.join(PKG, 'scripts', 'ai_tells.py')
SENTINEL = 'PRIVATE-DRAFT-SENTINEL-7f3a'


def skill_md():
    with open(os.path.join(PKG, 'SKILL.md'), encoding='utf-8') as f:
        return f.read()


class StdinCheck(unittest.TestCase):
    def test_script_reads_stdin_and_writes_no_files(self):
        text = f"It's not a tool, it's a partner. Honestly, this matters. {SENTINEL}\n"
        with tempfile.TemporaryDirectory() as cwd:
            r = subprocess.run([sys.executable, '-X', 'utf8', SCRIPT, '-', '--json'], input=text, cwd=cwd,
                               capture_output=True, text=True, encoding='utf-8', timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr)
            report = json.loads(r.stdout)['-']
            self.assertGreater(report['counts']['H'], 0)
            self.assertEqual(os.listdir(cwd), [], 'the check must not leave files behind')

    def test_skill_tells_the_agent_to_pipe_text_on_stdin(self):
        s = skill_md()
        self.assertIn('scripts/ai_tells.py -`', s)
        self.assertNotRegex(s, r'save the text to a file')
        self.assertNotIn('draft.txt', s)


class DraftOnly(unittest.TestCase):
    def test_description_and_body_agree_that_nothing_is_sent(self):
        s = skill_md()
        desc = re.search(r'^description: (.*)$', s, re.M).group(1)
        self.assertIn('never sends them', desc)
        self.assertNotRegex(s, r'unless (they|the user) explicitly ask')
        self.assertIn("It never sends, posts or replies on the user's behalf", s)

    def test_voice_notes_are_not_saved_by_default(self):
        s = skill_md()
        self.assertNotIn('memory/voice-profile.md', s)
        self.assertIn('only for the current conversation by default', s)


class Version(unittest.TestCase):
    def test_version_matches_changelog_entry(self):
        s = skill_md()
        version = re.search(r'^version: (\S+)$', s, re.M).group(1)
        with open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8') as f:
            self.assertIn(f'## {version}', f.read())


if __name__ == '__main__':
    unittest.main()
