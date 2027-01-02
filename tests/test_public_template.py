"""The public blank template: one Google document link and one Word file. Static checks, not AI or Word runs."""
import importlib.util
from pathlib import Path
import re
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validation', ROOT / 'scripts/validate.py')
validation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validation)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
LINK = r'https://docs\.google\.com/document/d/([A-Za-z0-9_-]{25,})/'


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def public_text_files():
    folders = ('.github', 'docs', 'scripts', 'skills', 'tests', 'website')
    paths = [*ROOT.glob('*.md'), *(path for folder in folders for path in (ROOT / folder).rglob('*'))]
    return [path for path in paths if path.suffix in {'.md', '.txt', '.json', '.py', '.sh', '.yml', '.html', '.js', '.css'}]


def table(text, header):
    lines = text.split(header + '\n', 1)[1].splitlines()[1:]
    rows = lines[:next(i for i, line in enumerate([*lines, '']) if not line.startswith('|'))]
    return {cells[0]: cells[1:] for cells in ([cell.strip() for cell in row.strip('|').split('|')] for row in rows)}


class GoogleTemplateLinkTests(unittest.TestCase):
    def setUp(self):
        links = set(re.findall(LINK, read(f'{validation.MODES}/google-docs.md')))
        self.assertEqual(len(links), 1)
        self.template = links.pop()

    def test_rules_and_entry_pages_give_the_same_template(self):
        for name in (f'{validation.MODES}/google-docs.md', 'docs/choose-files.md', 'docs/first-time-user.md'):
            text = read(name)
            for page in ('edit', 'copy'):
                with self.subTest(file=name, page=page):
                    self.assertIn(f'https://docs.google.com/document/d/{self.template}/{page}', text)

    def test_no_other_google_file_is_published(self):
        # Private templates and test copies must never reach this repository, as a link or as a bare ID.
        for path in public_text_files():
            text = path.read_text(encoding='utf-8')
            links = re.findall(r'https?://(?:docs|drive)\.google\.com/[^\s)）\]`\'"]+', text) if path != Path(__file__) else []
            identifiers = re.findall(r'(?<![\w-])1[\w-]{43}(?![\w-])', text, re.ASCII)
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                self.assertEqual([link for link in links if f'/document/d/{self.template}/' not in link], [])
                self.assertEqual(set(identifiers) - {self.template}, set())


class WordTemplateTests(unittest.TestCase):
    def setUp(self):
        with ZipFile(ROOT / validation.WORD_TEMPLATE) as archive:
            self.parts = {name: archive.read(name) for name in archive.namelist()}
        self.body = ET.fromstring(self.parts['word/document.xml']).find(W + 'body')
        styles = ET.fromstring(self.parts['word/styles.xml'])
        self.defaults = styles.find(W + 'docDefaults')
        self.styles = {style.find(W + 'name').get(W + 'val'): style for style in styles.iter(W + 'style')}
        self.names = {style.get(W + 'styleId'): name for name, style in self.styles.items()}
        self.rules = read(f'{validation.MODES}/docx.md')

    def size(self, name):
        return int(self.styles[name].find(f'{W}rPr/{W}sz').get(W + 'val')) / 2

    def text(self, element):
        return ''.join(node.text or '' for node in element.iter(W + 't'))

    def test_styles_match_the_indent_table(self):
        indents = table(self.rules, '| 段落 | 母版樣式 | 左縮排 | 首行 |')
        self.assertEqual(len(indents), 8)
        characters = {'0': 0, 'C': 1, '2C': 2, '3C': 3, '4C': 4}
        for name, left, first in indents.values():
            with self.subTest(style=name):
                kind, _, count = first.rpartition(' ')
                line = characters[count] * {'': 0, '凸排': -1, '首行縮排': 1}[kind]
                indent = {key.removeprefix(W): int(value) for key, value in self.styles[name].find(f'{W}pPr/{W}ind').attrib.items()}
                unit = self.size(name) * 20
                self.assertEqual(indent['left'], characters[left] * unit)
                self.assertEqual(indent.get('firstLine', 0) - indent.get('hanging', 0), line * unit)

    def test_page_type_and_table_match_the_layout_table(self):
        layout = {key: value[0] for key, value in table(self.rules, '| 項目 | 設定 |').items()}
        page = self.body.find(W + 'sectPr')
        size, margin = page.find(W + 'pgSz').attrib, page.find(W + 'pgMar').attrib
        self.assertEqual((size[W + 'w'], size[W + 'h'], size.get(W + 'orient', 'portrait')), ('11906', '16838', 'portrait'))
        top, side = (int(value) * 20 for value in re.fullmatch(r'A4 直式；上下邊界 (\d+) pt，左右邊界 (\d+) pt', layout['紙張']).groups())
        self.assertEqual([int(margin[W + edge]) for edge in ('top', 'bottom', 'left', 'right')], [top, top, side, side])

        self.assertEqual(layout['全文'], '標楷體；行距 1.3 倍，段前與段後 0 pt')
        fonts = self.defaults.find(f'{W}rPrDefault/{W}rPr/{W}rFonts').attrib
        self.assertEqual({fonts[W + key] for key in ('ascii', 'hAnsi', 'eastAsia', 'cs')}, {'標楷體'})
        self.assertFalse([name for name, style in self.styles.items() if style.find(f'{W}rPr/{W}rFonts') is not None])
        spacing = self.defaults.find(f'{W}pPrDefault/{W}pPr/{W}spacing').attrib
        self.assertEqual([spacing[W + key] for key in ('before', 'after', 'line', 'lineRule')], ['0', '0', str(int(1.3 * 240)), 'auto'])

        for label, names in (('首頁標題「學生議會關係文書」', ('關係文書標題',)), ('案由、說明、提案人', ('案由', '提案內文', '提案說明分點')),
                             ('對照表標題「〔法規名稱〕修正草案對照表」', ('對照表標題',)),
                             ('對照表', ('對照表表頭', '條文第一項', '條文後續項', '條文款', '條文目', '對照表說明', '對照表說明分點'))):
            for name in names:
                with self.subTest(style=name):
                    self.assertEqual(self.size(name), int(re.match(r'(\d+) pt', layout[label]).group(1)))
        self.assertIsNotNone(self.styles['關係文書標題'].find(f'{W}rPr/{W}b'))
        self.assertIsNotNone(self.styles['對照表標題'].find(f'{W}pPr/{W}pageBreakBefore'))

        width = float(re.search(r'三欄等寬，各 ([\d.]+) pt', layout['對照表']).group(1))
        self.assertIn(f'three equal fixed columns of {width} pt each', read(f'{validation.MODES}/google-docs.md'))
        grid = self.body.find(f'{W}tbl')
        self.assertEqual([int(column.get(W + 'w')) for column in grid.iter(W + 'gridCol')], [width * 20] * 3)
        borders = grid.find(f'{W}tblPr/{W}tblBorders')
        self.assertEqual({(edge.get(W + 'val'), edge.get(W + 'sz'), edge.get(W + 'color')) for edge in borders}, {('single', '8', '000000')})
        rows = grid.findall(W + 'tr')
        self.assertEqual([row.find(f'{W}trPr/{W}tblHeader') is not None for row in rows], [True, False, False])
        self.assertIsNone(grid.find(f'.//{W}cantSplit'))
        self.assertEqual([self.text(cell) for cell in rows[0]if cell.tag == W + 'tc'], ['修正條文', '現行條文', '說明'])

    def test_template_holds_only_placeholders(self):
        fixed = {'', '學生議會關係文書', '說明：', '修正條文', '現行條文', '說明'}
        for paragraph in self.body.iter(W + 'p'):
            text = self.text(paragraph)
            with self.subTest(text=text):
                self.assertTrue(text in fixed or re.fullmatch(r'(案由：|提案人：|[一二三]、)?〔[^〕]+〕(修正草案對照表)?', text))
                self.assertIn(paragraph.find(f'{W}pPr/{W}pStyle').get(W + 'val'), self.names)

    def test_personal_data_and_outside_links_are_rejected(self):
        core, rels, document = 'docProps/core.xml', 'word/_rels/document.xml.rels', 'word/document.xml'
        for defect, part, old, new in (
            ('stores personal data', core, b'</cp:coreProperties>', b'<dc:creator>Someone</dc:creator></cp:coreProperties>'),
            ('stores personal data', core, b'</cp:coreProperties>', b'<cp:lastModifiedBy>Someone</cp:lastModifiedBy></cp:coreProperties>'),
            ('links outside', rels, b'</Relationships>', b'<Relationship Id="x" Target="https://example.invalid" TargetMode="External"/></Relationships>'),
            ('revision marks', document, b'<w:body>', b'<w:body><w:ins/>'),
            ('unexpected parts', 'word/vbaProject.bin', b'', b'macro')):
            with self.subTest(defect=defect, part=part), tempfile.TemporaryDirectory(prefix='sa-template-test-') as directory:
                target = Path(directory) / validation.WORD_TEMPLATE
                target.parent.mkdir(parents=True)
                shutil.copyfile(ROOT / validation.WORD_TEMPLATE, target)
                validation.validate_word_template(Path(directory))
                parts = {**self.parts, part: self.parts.get(part, b'').replace(old, new, 1)}
                with ZipFile(target, 'w', ZIP_DEFLATED) as archive:
                    for name, data in parts.items():
                        archive.writestr(name, data)
                with self.assertRaisesRegex(ValueError, defect):
                    validation.validate_word_template(Path(directory))
        with tempfile.TemporaryDirectory() as directory, self.assertRaisesRegex(ValueError, 'missing required file'):
            validation.validate_word_template(Path(directory))


if __name__ == '__main__':
    unittest.main()
