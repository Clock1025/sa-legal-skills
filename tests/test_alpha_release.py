"""Source gate tests using local Git fixtures; no GitHub writes or release tags."""
from fnmatch import fnmatchcase
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PRERELEASE = r'v0\.2\.0-(?:alpha|beta|rc)\.\d+'
spec = importlib.util.spec_from_file_location('prepare_alpha', ROOT / 'scripts/prepare_alpha.py')
alpha = importlib.util.module_from_spec(spec)
spec.loader.exec_module(alpha)


class AlphaSourceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.git('init', '-b', 'integrated')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.git('commit', '--allow-empty', '-m', 'integrated')
        self.commit = self.git('rev-parse', 'HEAD')
        self.git('update-ref', alpha.INTEGRATION_REF, self.commit)

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.root), *args], text=True,
                                       stderr=subprocess.DEVNULL).strip()

    def test_integrated_exact_commit_accepted_without_v01_develop(self):
        alpha.validate_source(self.root, self.commit)

    def test_feature_only_commit_rejected(self):
        self.git('commit', '--allow-empty', '-m', 'feature only')
        with self.assertRaisesRegex(ValueError, 'not integrated'):
            alpha.validate_source(self.root, self.git('rev-parse', 'HEAD'))

    def test_wrong_checkout_or_abbreviated_sha_rejected(self):
        with self.assertRaisesRegex(ValueError, '40-character'):
            alpha.validate_source(self.root, self.commit[:7])
        self.git('commit', '--allow-empty', '-m', 'later')
        with self.assertRaisesRegex(ValueError, 'HEAD does not match'):
            alpha.validate_source(self.root, self.commit)

    def test_missing_integration_ref_rejected(self):
        self.git('update-ref', '-d', alpha.INTEGRATION_REF)
        with self.assertRaises(subprocess.CalledProcessError):
            alpha.validate_source(self.root, self.commit)

    def test_workflow_only_publishes_explicit_alpha_tag_as_non_latest(self):
        workflow = (ROOT / '.github/workflows/alpha-v02.yml').read_text()
        self.assertIn('branches: [develop-0.2]', workflow)
        self.assertIn(f"tags: ['{alpha.TAG}']", workflow)
        # One explicit version everywhere: a leftover older tag must fail here.
        self.assertEqual(set(re.findall(PRERELEASE, workflow)), {alpha.TAG})
        self.assertIn(f'RELEASE_TAG: {alpha.TAG}', workflow)
        self.assertIn("if: github.event_name == 'push'", workflow)
        self.assertIn(f"github.ref == 'refs/tags/{alpha.TAG}'", workflow)
        self.assertIn('--draft --prerelease --latest=false', workflow)
        self.assertIn('--draft=false --prerelease --latest=false', workflow)
        self.assertNotIn('--method POST', workflow)  # Workflow never creates tags.
        self.assertNotIn('--clobber', workflow)

    def test_v01_beta_workflow_ignores_v02_tags(self):
        # The v0.1 Beta workflow requires origin/develop, so a v0.2 tag must not start it.
        workflow = (ROOT / '.github/workflows/beta-release.yml').read_text()
        patterns = re.findall(r"'([^']+)'", re.search(r'tags: \[([^\]]+)\]', workflow).group(1))
        self.assertTrue(any(fnmatchcase('v0.1.5-beta.1', pattern) for pattern in patterns))
        for tag in (alpha.TAG, 'v0.2.0-beta.1', 'v0.2.0-rc.1', 'v0.2.0'):
            with self.subTest(tag=tag):
                self.assertFalse(any(fnmatchcase(tag, pattern) for pattern in patterns))

    def test_current_alpha_has_notes_title_and_matching_entry_pages(self):
        notes = ROOT / 'docs/releases'
        title = json.loads((notes / 'titles.json').read_text())[alpha.TAG]
        self.assertTrue((notes / f'{alpha.TAG}.md').is_file())
        self.assertIn(f"--title '{title}'", (ROOT / '.github/workflows/alpha-v02.yml').read_text())
        entry = (ROOT / 'START-HERE.md').read_text()
        for skill in ('amendment-drafting', 'regulation-review', 'large-scale-reform'):
            self.assertIn(f'/blob/{alpha.TAG}/skills/{skill}/SKILL.md', entry)
        # Testers need the mode files that ship with this version, and only those.
        for path in (ROOT / 'skills/amendment-drafting/modes').glob('*.md'):
            testing = '\nstatus: testing\n' in path.read_text()
            link = f'/blob/{alpha.TAG}/skills/amendment-drafting/modes/{path.name}'
            with self.subTest(mode=path.stem):
                self.assertEqual(link in entry, not testing)
        self.assertIn(f'/tree/{alpha.TAG}\n', entry)  # Source line of the canonical prompt.
        for page in ('START-HERE.md', 'docs/first-time-user.md'):
            text = (ROOT / page).read_text()
            with self.subTest(page=page):
                self.assertEqual(set(re.findall(PRERELEASE, text)), {alpha.TAG})
                self.assertNotRegex(text, r'/(?:blob|tree)/(?:[0-9a-f]{7,40}|feature|develop|main)\b')

    def test_modified_source_rejected(self):
        (self.root / 'unreviewed.txt').write_text('unreviewed')
        with self.assertRaisesRegex(ValueError, 'changes'):
            alpha.validate_source(self.root, self.commit)


if __name__ == '__main__':
    unittest.main()
