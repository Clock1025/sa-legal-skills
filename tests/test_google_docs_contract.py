"""Static prompt/ZIP contract only; no Google Docs API or model execution."""
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile
import subprocess
import shutil

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ('amendment-drafting', 'regulation-review', 'large-scale-reform')


def workflow(text):
    return text.split('## Google Docs / DOCX workflow\n', 1)[1].split('## Skill Feedback Package', 1)[0]


def safe_editing(text):
    """The numbered safety rules, without the layout subsections that follow them."""
    return workflow(text).split('\n### ', 1)[0].strip()


def drafting():
    return (ROOT / 'skills/amendment-drafting/SKILL.md').read_text()


def template_rules():
    return drafting().split('## Google Docs template proposal production\n', 1)[1].split('## Drafting deliverables', 1)[0]


def markup_rules():
    return drafting().split('## Comparison table markup\n', 1)[1].split('## Reasons and language', 1)[0]


class GoogleDocsContractTests(unittest.TestCase):
    def test_same_self_contained_safety_contract_in_all_three_skills(self):
        blocks = [safe_editing((ROOT / 'skills' / skill / 'SKILL.md').read_text()) for skill in SKILLS]
        self.assertEqual(blocks, [blocks[0]] * 3)
        # Deliberate contract assertions, not a simulation of integration success.
        for requirement in (
            'read gates, legal-source fidelity, policy confirmation',
            'only when the user explicitly chooses it',
            'never switch to DOCX automatically',
            'stop the affected operations and preserve the current document state',
            'failure reason, verified completed changes, unfinished work',
            'Do not create a substitute Google Docs or DOCX',
            'A Google Docs failure does not authorize a change of document mode',
            'document-specific edit permission', 'Do not infer support from a model name',
            'editing the supplied existing Google Docs in place',
            'do not regenerate or replace the whole document by default',
            'write that unit promptly', 'Existing explicit confirmation suffices',
            'Immediately before each write, reread', 'writeControl.requiredRevisionId',
            'targetRevisionId', 'reread alone closes the read/write race',
            'If no equivalent conditional write is exposed, stop automatic writes',
            'Never force overwrite', 'After each write, read the actual document again',
            'read before any retry', 'DOCX is a snapshot',
            'GOOGLE DOCS LIVE OPERATIONS: NOT TESTED',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, blocks[0])

        for removed_rule in ('continue with the existing DOCX workflow',
                             'offer DOCX or a patch',
                             'the fallback when safe Google Docs editing is unavailable'):
            for skill in SKILLS:
                with self.subTest(skill=skill, removed_rule=removed_rule):
                    self.assertNotIn(removed_rule, (ROOT / f'skills/{skill}/SKILL.md').read_text())

    def test_only_the_drafting_skill_carries_template_and_layout_rules(self):
        # Review and reform must hand formal proposals over instead of carrying unused rules.
        layouts = []
        for skill in ('regulation-review', 'large-scale-reform'):
            block = workflow((ROOT / f'skills/{skill}/SKILL.md').read_text())
            layouts.append(block.split('\n### ', 1)[1])
            for requirement in (
                'fully read `amendment-drafting` first', 'keep it read-only',
                'never put its ID, URL or contents into a public repository',
                'Quote legal sources exactly', 'Never insert invisible characters',
                'choosing 「另存為 PDF」',
            ):
                with self.subTest(skill=skill, requirement=requirement):
                    self.assertIn(requirement, block)
            for drafting_only in ('139.5 pt', '`indentFirstLine`', 'pinTableHeaderRows', '「學生議會關係文書」'):
                with self.subTest(skill=skill, drafting_only=drafting_only):
                    self.assertNotIn(drafting_only, block)
        self.assertEqual(layouts[0], layouts[1])
        description = drafting().split('---\n', 2)[1]
        self.assertIn('Google Docs', description)

    def test_template_minimum_contract_is_available_without_guides(self):
        # Core equality is checked above; these are static requirements, not API calls.
        section = template_rules()
        for requirement in (
            'Never hardcode private template IDs, URLs or contents',
            'If the template is missing, ask for it', 'keep the template read-only',
            'destination differs from the template before any write',
            'Resume the verified working copy',
            'Every write, including row and style changes, follows the Google Docs workflow above',
            'insert native rows when there are more than two provisions',
            'may share one atomic batch, ordered from the last cell to the first',
            'inherit the style at the insertion point', 'including every 說明 item',
            'never with Markdown, images, spaces, U+3000 or Tabs',
            'never truncate, split or duplicate legal text to fit a page',
            '| Page | A4 portrait |', '| Font | `DFKai-SB` (標楷體) on all text',
            '| First-page title 「學生議會關係文書」 | 24 pt |',
            '| 案由／說明／提案人 | 14 pt; long text flows across pages without shrinking |',
            '20 pt, with a native page break after all proposal text (not necessarily page two)',
            'header and body 12 pt; three equal fixed columns of 139.5 pt each',
            'Set native `indentFirstLine` and `indentStart`',
            '| 提案「說明」各點（14 pt） | 0 / 1 | 0 / 14 |',
            '| 第一項（條號所在段落） | 0 / 1 | 0 / 12 |',
            '| 第二項及後續無編號項 | 2 / 1 | 24 / 12 |',
            '| 款 | 1 / 2 | 12 / 24 |', '| 目 | 2 / 3 | 24 / 36 |',
            '| 說明欄分點（一、二、…） | 0 / 1 | 0 / 12 |',
            'Add that base to both values', 'items stored as 42 / 70 pt become 42 / 56 pt',
            'The other rows apply to 12 pt table cells',
            'A physical line wrap does not create a new 項', '款 and 目 are separate paragraphs but not 項',
            '`pinTableHeaderRows` (`pinnedHeaderRowsCount: 1`)',
            'Let every row, short or long, continue onto the next page', 'leave `preventOverflow` off',
            '`keepLinesTogether=true`', 'only where it leaves no large blank area',
            'Never fix pagination by truncating text',
            'Earlier acceptance of the template does not verify a new copy, model or platform',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, section)
        # Keeping rows whole left large blank areas in the reviewed output.
        self.assertNotIn('preventOverflow: true', drafting())
        # Stated once, so two copies of a value cannot drift apart.
        for value in ('139.5 pt', '42 / 56 pt', 'pinTableHeaderRows', '「七」→「五」', 'UTF-16'):
            with self.subTest(stated_once=value):
                self.assertEqual(drafting().count(value), 1)
        self.assertIn('虛構測試文件的展示編號使用全形數字，例如「測試０１」', drafting())
        self.assertIn('現行條文欄及直接引文應忠實保留原文', drafting())

    def test_typography_rules_follow_measured_google_docs_behavior(self):
        # Wording contract only; measurements are in docs/development/google-docs-typography.md.
        section = template_rules()
        for requirement in (
            'Google Docs does not supply 標楷體',
            'substitutes MS-PGothic and halves the width of 「（）」', 'choose 「另存為 PDF」 as the destination',
            'Do not deliver, or judge layout from, a Google PDF export',
            "switch only with the user's agreement", 'A font-name readback does not prove rendering',
            'Google Docs does not end a line with 「（」', 'Never insert U+000B, U+200B',
            'lets 「，」, 「；」 and 「：」 start a line', 'native `indentEnd` to one character width',
            'read-only `/preview` page', 'rendering, user visual acceptance and cross-platform fonts separately',
            'break before 「修正草案對照表」',
            '(page width − side margins − first-line characters × 20 pt − 10 pt) ÷ 2',
            'Do not abbreviate the name, shrink the font or insert a line-break character',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, section)

        guide = (ROOT / 'docs/google-docs-workflow.md').read_text()
        self.assertIn('每側為 32.64 pt', guide)
        self.assertAlmostEqual((595.28 - 2 * 80 - 18 * 20 - 10) / 2, 32.64)

        for skill in SKILLS:
            text = (ROOT / f'skills/{skill}/SKILL.md').read_text()
            with self.subTest(skill=skill):
                # The superseded first-line indent must not survive beside the hanging indent.
                self.assertNotIn('indentStart + 28 pt', text)
                self.assertNotIn('two characters farther right', text)
                self.assertNotIn('\u200b', text)
                self.assertNotIn('\x0b', text)

    def test_template_drafting_requires_precise_styles_and_safe_resume(self):
        section = template_rules()
        for requirement in (
            'one instrument per formal proposal', 'Do not invent the proposer', 'one logical data row',
            'must not also underline 「日前」', 'clear that newline in the same batch',
            "do not call the first attempt PASS or clear collaborators' formatting",
            'UTF-16 code units', 'checkpoint only after readback',
            'do not duplicate rows or create another copy',
            'placeholder/sample residue', 'actual copy',
            'GOOGLE DOCS LIVE OPERATIONS: NOT TESTED', 'VISUAL QA: NOT TESTED',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, section)
        # Google Docs and DOCX share one set of underline rules.
        self.assertIn('[Comparison table markup](#comparison-table-markup)', section)
        for requirement in (
            'These rules apply to both Google Docs and DOCX', '「（本條新增）」', '「（刪除）」', 'U+3000',
            'Unchanged wording: do not underline it', 'underline only the numeral characters that changed',
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, markup_rules())
        # Public prompts and guides must not embed a runtime private template link/ID.
        import re
        paths = [ROOT / f'skills/{skill}/SKILL.md' for skill in SKILLS]
        paths += [ROOT / 'docs/google-docs-workflow.md',
                  ROOT / 'docs/acceptance/google-docs-template.md']
        for path in paths:
            self.assertIsNone(re.search(r'https?://(?:docs|drive)\.google\.com/[^\s)]+', path.read_text()), path)

    def test_ci_targets_integration_branches_without_feature_hardcoding(self):
        # No YAML dependency: check the two existing event branch filters.
        ci = (ROOT / '.github/workflows/ci.yml').read_text()
        self.assertEqual(ci.count('branches: [main, develop, develop-0.2]'), 2)
        self.assertNotIn('feature/', ci)

    def test_five_file_zip_carries_the_contract_without_docs(self):
        # Work on a minimal copy so this test cannot overwrite a user's ZIP.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('START-HERE.md', 'LICENSE', 'scripts/package-release.sh',
                         *(f'skills/{s}/SKILL.md' for s in SKILLS)):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, target)
            subprocess.run(['bash', 'scripts/package-release.sh'], cwd=root, check=True, capture_output=True)
            with ZipFile(root / 'sa-legal-skills.zip') as archive:
                self.assertEqual(len(archive.namelist()), 5)
                for skill in SKILLS:
                    self.assertEqual(archive.read(f'skills/{skill}/SKILL.md'),
                                     (ROOT / f'skills/{skill}/SKILL.md').read_bytes())
                self.assertIn('Google Docs', archive.read('START-HERE.md').decode())


if __name__ == '__main__':
    unittest.main()
