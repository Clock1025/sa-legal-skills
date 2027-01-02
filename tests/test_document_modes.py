"""Document modes: status, packaging and shared numbers. Static checks, not model or Word tests."""
import importlib.util
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validation', ROOT / 'scripts/validate.py')
validation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validation)
MODES = ROOT / validation.MODES


def mode(name):
    return (MODES / f'{name}.md').read_text(encoding='utf-8')


def shared():
    return (ROOT / 'skills/amendment-drafting/SKILL.md').read_text(encoding='utf-8')


def rows(text, header):
    """Rows of the Markdown table that starts with this header line, as {first cell: other cells}."""
    lines = text.split(header + '\n', 1)[1].splitlines()[1:]
    table = {}
    for line in lines:
        if not line.startswith('|'):
            break
        cells = [cell.strip() for cell in line.strip('|').split('|')]
        table[cells[0]] = cells[1:]
    return table


def points(value):
    return float(value.replace('pt', '').replace('−', '-').strip())


class DocumentModeTests(unittest.TestCase):
    def test_each_mode_has_a_status_and_starts_from_the_shared_rules(self):
        self.assertEqual(set(validation.mode_statuses(ROOT)), {'google-docs', 'word', 'docx'})
        validation.validate_modes(ROOT)
        for name in validation.mode_statuses(ROOT):
            with self.subTest(mode=name):
                self.assertIn('Use this file with [`amendment-drafting`](../SKILL.md); read that file first.', mode(name))
        for clause in ('For a document, choose one mode and read its file completely before any document work',
                       'If the mode file is missing or unreadable, name it', 'stop document work',
                       'Use another mode only when the user asks for it'):
            with self.subTest(clause=clause):
                self.assertIn(clause, shared())

    def test_tool_settings_stay_in_their_own_mode_file(self):
        only = {'google-docs': ('pinTableHeaderRows', 'indentFirstLine', '`DFKai-SB`', 'UTF-16'),
                'word': ('header row count', 'Track Changes', '「檢查文件」'),
                'docx': ('w:tblHeader', 'w:cantSplit', 'w:eastAsia', 'python-docx')}
        for owner, names in only.items():
            for name in names:
                with self.subTest(owner=owner, name=name):
                    self.assertIn(name, mode(owner))
                    self.assertNotIn(name, shared())
                    for other in set(only) - {owner}:
                        self.assertNotIn(name, mode(other))

    def test_every_mode_uses_the_shared_indents(self):
        shared_rows = rows(shared(), '| 段落 | 首行／續行 |')
        unit = {name: tuple(int(x) for x in cells[0].split('／')) for name, cells in shared_rows.items()}
        self.assertEqual(unit, {
            '條號＋第一項': (0, 1), '第二項及後續無編號項': (2, 1), '款（一、二、…）': (1, 2), '目（（一）、（二）、…）': (2, 3),
            '提案「說明」的各點（一、二、…）': (0, 1), '對照表說明欄的分點（一、二、…）': (0, 1), '沒有分點的說明欄': (0, 0)})
        first, later, k, m, proposal, reason, plain = unit.values()

        google = rows(mode('google-docs'), '| Paragraph | First line / continuation (pt) |')
        for label, value, size in (('條號＋第一項', first, 12), ('第二項及後續無編號項', later, 12), ('款', k, 12), ('目', m, 12),
                                   ('說明欄分點（一、二、…）', reason, 12), ('沒有分點的說明欄', plain, 12), ('提案「說明」各點（14 pt）', proposal, 14)):
            with self.subTest(mode='google-docs', paragraph=label):
                self.assertEqual(tuple(points(x) for x in google[label][0].split('/')), tuple(x * size for x in value))

        word = rows(mode('word'), '| Paragraph | Characters (first / continuation) | Left indent | First line |')
        for label, value, size in (('條號＋第一項（12 pt）', first, 12), ('第二項及後續無編號項（12 pt）', later, 12), ('款（12 pt）', k, 12),
                                   ('目（12 pt）', m, 12), ('說明欄分點（12 pt）', reason, 12), ('沒有分點的說明欄', plain, 12),
                                   ('提案「說明」各點（14 pt）', proposal, 14)):
            with self.subTest(mode='word', paragraph=label):
                characters, left, line = word[label]
                self.assertEqual(tuple(int(x) for x in characters.split('/')), value)
                self.assertEqual(points(left.replace('base +', '')), value[1] * size)
                self.assertEqual(points(line), (value[0] - value[1]) * size)

        # The 說明 items start three characters in, level with the continuation lines of 案由.
        docx = rows(mode('docx'), '| 段落 | 母版樣式 | 左縮排 | 首行 |')
        size = {'0': 0, 'C': 1, '2C': 2, '3C': 3, '4C': 4}
        for label, value, base in (('條號＋第一項', first, 0), ('第二項及後續無編號項', later, 0), ('款', k, 0), ('目', m, 0),
                                   ('提案「說明」的各點', proposal, 3), ('對照表說明欄的分點', reason, 0),
                                   ('沒有分點的說明欄、「（本條新增）」、「（刪除）」', plain, 0)):
            with self.subTest(mode='docx', paragraph=label):
                _, left, line = docx[label]
                self.assertEqual(size[left], base + value[1])
                self.assertEqual({'0': 0, '凸排 C': -1, '首行縮排 C': 1}[line], value[0] - value[1])

    def test_underline_check_is_shared_and_its_examples_hold(self):
        self.assertIn('What is left must be identical, character for character, apart from the marker 「（刪除）」', shared())
        self.assertIn('逐段和上方的縮排表比對', mode('docx'))
        for old, new in (('第【一】條', '第【五】條'), ('第十條', '第十【一】條'), ('十日', '十【五】日')):
            with self.subTest(old=old, new=new):
                self.assertEqual(*(re.sub('【.*?】', '', text) for text in (old, new)))
        # A missed renumbering, as found in one real file, breaks the rule.
        self.assertNotEqual(*(re.sub('【.*?】', '', text) for text in ('（三）審查', '（【四】）審查')))

    def test_article_numbers_are_kept_by_default(self):
        # 中央法規標準法第十條 lets a partial amendment keep the numbers; it is not mandatory.
        rules = shared().split('### Article numbers', 1)[1].split('### ', 1)[0]
        for clause in ('If the organization has its own drafting rules on numbering, follow them',
                       'keep the number of every existing article by default', '「第○條之一」', '「第○條　（刪除）」',
                       'permits it but does not require it', 'Renumber articles only when the user or a confirmed decision says so',
                       'Say in your reply which method you used', 'a new article changes what a nearby 「前條」 or 「次條」 refers to'):
            with self.subTest(clause=clause):
                self.assertIn(clause, rules)
        self.assertIn('條次保留時填「第○條　（刪除）」', shared())
        amended, current = '第九條　（刪除）', '第九條　【舊規定。】'
        self.assertEqual(amended.replace('（刪除）', ''), re.sub('【.*?】', '', current))
        # The practice case leaves numbering to this default.
        case = (ROOT / 'docs/examples/fictional-amendment-case.txt').read_text(encoding='utf-8')
        self.assertNotIn('條次依序調整', case)
        self.assertNotIn('不保留條次', case)

    def test_word_rules_follow_the_recorded_trials(self):
        # Findings: https://github.com/Clock1025/sa-legal-skills/issues/41. Wording only, not a Word run.
        for clause in ('This mode is a trial version', 'The open document must be a working copy',
                       'apply them, and add no direct indents, fonts or sizes on top',
                       'read the target paragraph again', 'Change only the characters that need to change',
                       'never rebuild a table or replace a range that contains text you did not write',
                       'two people changing the same sentence at the same moment cannot be blocked',
                       'black borders turned green after rows were added', 'Word joins two tables that touch',
                       'report them as not checked', '**VISUAL QA: NOT TESTED**',
                       '「檔案」→「另存新檔」→「PDF」', "Word stores the last editor's name"):
            with self.subTest(clause=clause):
                self.assertIn(clause, mode('word'))

    def test_long_title_uses_the_page_width_not_the_table_width(self):
        # In the third Word trial the table width put a 19th character on the first line.
        self.assertIn('版面可用寬度是紙張寬度減去左右邊界，不是表格寬度', shared())
        self.assertIn('Do not use the table width', mode('word'))
        page, margin, table, size, planned = 595.28, 80, 418.5, 20, 18
        usable = page - 2 * margin
        self.assertIn(f'{margin} pt side margins, so its usable width is {usable:.1f} pt', mode('word'))

        def first_line(width_used):
            indent = (width_used - planned * size - 10) / 2
            return int((usable - 2 * indent) // size)
        self.assertIn('取整數，必須等於第一行字數', shared())
        # Usable width, indent on each side, type size and planned characters, from real files.
        for width, indent, points_, count, good in ((435.28, 32.64, 20, 18, True), (487.6, 38.8, 16, 25, True),
                                                    (435.28, 24.25, 20, 18, False), (481.9, 81.95, 14, 25, False)):
            with self.subTest(indent=indent):
                self.assertEqual(int((width - 2 * indent) // points_) == count, good)
        self.assertEqual(first_line(usable), planned)
        self.assertEqual(first_line(table), planned + 1)

    def test_every_line_of_a_long_title_is_checked(self):
        # One real file planned three lines but got 「…修正草案對」 and 「照表」, because later lines fill up as well.
        self.assertIn('標題的每一行都要檢查，不能只看第一行', shared())
        self.assertIn('第一行至少要有整個標題一半的字數', shared())

        def lines(total, first):
            return [min(first, total - start) for start in range(0, total, first)]
        self.assertIn('30 個字的標題以 14 個字為第一行', shared())
        self.assertEqual(lines(30, 14), [14, 14, 2])
        self.assertIn('改以 16 個字為第一行，就剛好兩行', shared())
        self.assertEqual(lines(30, 16), [16, 14])
        title = '虛構科技大學學生聯合會學生議會委員會組織及議事辦法修正草案對照表'
        cut = lambda first: [title[i:i + first] for i in range(0, len(title), first)]
        self.assertEqual(cut(15)[1:], ['委員會組織及議事辦法修正草案對', '照表'])
        self.assertEqual(cut(18), ['虛構科技大學學生聯合會學生議會委員會', '組織及議事辦法修正草案對照表'])


class ModePackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='sa-mode-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / 'skills', self.root / 'skills')
        for name in ('START-HERE.md', 'FOR-AI.md', 'LICENSE', 'README.md', 'scripts/package-release.sh'):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, self.root / name)

    def set_status(self, name, status, table=True):
        path = self.root / validation.MODES / f'{name}.md'
        path.write_text(re.sub(r'status: \w+', f'status: {status}', path.read_text(), count=1))
        if table:
            skill = self.root / 'skills/amendment-drafting/SKILL.md'
            skill.write_text(re.sub(rf'(\(modes/{name}\.md\) \| )\w+', rf'\g<1>{status}', skill.read_text()))

    def build(self, *channel):
        result = subprocess.run(['bash', 'scripts/package-release.sh', *channel], cwd=self.root, capture_output=True, text=True)
        if result.returncode:
            return result.stderr
        with ZipFile(self.root / 'sa-legal-skills.zip') as archive:
            return {Path(name).stem for name in archive.namelist() if '/modes/' in name}

    def test_status_decides_which_package_carries_a_mode(self):
        for name, status in (('google-docs', 'accepted'), ('docx', 'prerelease'), ('word', 'testing')):
            self.set_status(name, status)
        self.assertEqual(self.build(), {'google-docs', 'docx'})
        validation.validate_zip(self.root, self.root / 'sa-legal-skills.zip')
        self.assertEqual(self.build('stable'), {'google-docs'})
        validation.validate_zip(self.root, self.root / 'sa-legal-skills.zip', 'stable')
        with self.assertRaisesRegex(ValueError, 'members mismatch'):
            validation.validate_zip(self.root, self.root / 'sa-legal-skills.zip')

    def test_stable_package_needs_an_accepted_mode(self):
        for name in ('google-docs', 'docx', 'word'):
            self.set_status(name, 'prerelease')
        self.assertIn('no document mode may be packaged', self.build('stable'))
        self.assertIn('unknown package channel', self.build('latest'))

    def test_inconsistent_mode_records_are_rejected(self):
        self.set_status('word', 'accepted', table=False)
        with self.assertRaisesRegex(ValueError, 'status differs'):
            validation.validate_modes(self.root)
        self.set_status('word', 'finished', table=False)
        with self.assertRaisesRegex(ValueError, 'invalid document mode header'):
            validation.validate_modes(self.root)
        self.assertIn('invalid document mode header', self.build())
        (self.root / validation.MODES / 'word.md').unlink()
        with self.assertRaisesRegex(ValueError, 'unknown document modes'):
            validation.validate_modes(self.root)


if __name__ == '__main__':
    unittest.main()
