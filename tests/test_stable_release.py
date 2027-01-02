"""Stable release contract and entry pages. Static checks and local packages; nothing is published."""
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / '.github/workflows/stable-release-v0.2.yml'
VERSION = r'v\d+\.\d+\.\d+(?:-(?:alpha|beta|rc)\.\d+)?'


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validation = load('validation', 'scripts/validate.py')
prerelease = load('prepare_alpha', 'scripts/prepare_alpha.py')


class StableReleaseTests(unittest.TestCase):
    def setUp(self):
        self.workflow = WORKFLOW.read_text(encoding='utf-8')
        self.tag = re.search(r'^  RELEASE_TAG: (\S+)$', self.workflow, re.M).group(1)

    def test_workflow_runs_only_by_hand_on_main_after_confirmation(self):
        triggers = self.workflow.split('\non:\n', 1)[1].split('\npermissions:', 1)[0]
        self.assertEqual(re.findall(r'^  (\w+):', triggers, re.M), ['workflow_dispatch'])
        guard = (f"if: github.repository == 'Clock1025/sa-legal-skills' && github.ref == 'refs/heads/main' "
                 f"&& inputs.confirm == '{self.tag}'")
        self.assertEqual(self.workflow.count(guard), 2)  # Both jobs.
        self.assertEqual(set(re.findall(VERSION, re.sub(r'# v\S+', '', self.workflow))), {self.tag})
        self.assertEqual(self.workflow.count('contents: write'), 1)

    def test_workflow_checks_before_it_writes(self):
        steps = ('git rev-parse refs/remotes/origin/main', 'python3 -m unittest discover', 'validate.py --channel stable',
                 'test "$tags" = 0', 'test -z "$releases"', '--method POST', '--verify-tag --draft --latest=false',
                 'cmp release-package/sa-legal-skills.zip', '--draft=false --prerelease=false --latest')
        found = [self.workflow.find(step) for step in steps]
        self.assertNotIn(-1, found)
        self.assertEqual(found, sorted(found))
        self.assertNotIn('--clobber', self.workflow)
        self.assertNotIn('--method DELETE', self.workflow)

    def test_notes_and_title_exist(self):
        notes = ROOT / 'docs/releases'
        title = json.loads((notes / 'titles.json').read_text(encoding='utf-8'))[self.tag]
        self.assertIn(f"--title '{title}'", self.workflow)
        self.assertTrue((notes / f'{self.tag}.md').is_file())

    def test_stable_package_carries_only_accepted_modes(self):
        statuses = validation.mode_statuses(ROOT)
        accepted = {name for name, status in statuses.items() if status == 'accepted'}
        self.assertEqual(accepted, {'google-docs', 'docx'})
        with tempfile.TemporaryDirectory(prefix='sa-stable-test-') as directory:
            root = Path(directory)
            shutil.copytree(ROOT / 'skills', root / 'skills')
            for name in ('START-HERE.md', 'FOR-AI.md', 'LICENSE', 'README.md', 'scripts/package-release.sh'):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, root / name)
            validation.validate_package(root, 'stable')
            with ZipFile(root / 'sa-legal-skills.zip') as archive:
                names = set(archive.namelist())
        self.assertEqual(names, {*validation.BASE_MEMBERS, validation.WORD_TEMPLATE,
                                 *(f'{validation.MODES}/{name}.md' for name in accepted)})
        # The notes state the number of files that users will find.
        self.assertIn(f'共有 {len(names)} 個檔案', (ROOT / f'docs/releases/{self.tag}.md').read_text(encoding='utf-8'))

    def test_command_line_builds_the_stable_package(self):
        with tempfile.TemporaryDirectory(prefix='sa-stable-cli-') as directory:
            root = Path(directory)
            shutil.copytree(ROOT / 'skills', root / 'skills')
            for name in ('START-HERE.md', 'FOR-AI.md', 'LICENSE', 'README.md', 'scripts/package-release.sh', 'scripts/validate.py'):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, root / name)
            result = subprocess.run(['python3', 'scripts/validate.py', '--channel', 'stable'], cwd=root,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('PASS: stable package', result.stdout)


class EntryPageTests(unittest.TestCase):
    def test_entry_pages_use_one_configured_version_and_its_files(self):
        version = re.search(VERSION, (ROOT / 'FOR-AI.md').read_text(encoding='utf-8')).group(0)
        stable = re.search(r'^  RELEASE_TAG: (\S+)$', WORKFLOW.read_text(encoding='utf-8'), re.M).group(1)
        self.assertIn(version, {prerelease.TAG, stable})
        channel = 'stable' if version == stable else 'prerelease'
        files = (ROOT / 'docs/choose-files.md').read_text(encoding='utf-8')
        self.assertIn(f'/raw/{version}/{validation.WORD_TEMPLATE}', files)
        for skill in validation.SKILLS:
            self.assertIn(f'/blob/{version}/skills/{skill}/SKILL.md', files)
        # Link the mode files that ship with this version, and only those.
        for name, status in validation.mode_statuses(ROOT).items():
            with self.subTest(mode=name):
                self.assertEqual(f'/blob/{version}/{validation.MODES}/{name}.md' in files,
                                 status in validation.PACKAGED[channel])
        for page in ('FOR-AI.md', 'START-HERE.md', 'docs/choose-files.md', 'docs/first-time-user.md'):
            text = (ROOT / page).read_text(encoding='utf-8')
            with self.subTest(page=page):
                self.assertEqual(set(re.findall(VERSION, text)), {version})
                self.assertNotRegex(text, r'/(?:blob|tree|raw)/(?:[0-9a-f]{7,40}|feature|develop|main)\b')
        self.assertIn(f'這個頁面說明的是 {version}；', (ROOT / 'README.md').read_text(encoding='utf-8'))

    def test_people_start_from_the_website(self):
        address = 'https://clock1025.github.io/sa-legal-skills/'
        pages = ('README.md', 'START-HERE.md', 'docs/README.md', 'docs/first-time-user.md', 'docs/choose-files.md',
                 *(f'docs/platforms/{name}.md' for name in ('chatgpt', 'claude', 'gemini', 'generic-agent')))
        for page in pages:
            text = (ROOT / page).read_text(encoding='utf-8')
            with self.subTest(page=page):
                self.assertIn(address, text)
                # The earlier entry asked people to pick files and copy a long prompt.
                self.assertNotRegex(text, r'START-HERE\.md#|唯一可複製提示詞')

    def test_replies_start_with_a_plain_summary(self):
        self.assertIn('每次回覆先用幾句白話講重點，再列詳細紀錄。', (ROOT / 'FOR-AI.md').read_text(encoding='utf-8'))
        for skill in validation.SKILLS:
            text = (ROOT / f'skills/{skill}/SKILL.md').read_text(encoding='utf-8')
            with self.subTest(skill=skill):
                self.assertEqual(text.count('Begin each substantive reply with a short summary in plain language'), 1)


if __name__ == '__main__':
    unittest.main()
