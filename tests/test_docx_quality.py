"""Executable stdlib OOXML reference tests, not Word/PDF or model behavior tests."""
import copy
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

from docx_reference import INDENTS, NS, W, check_docx, expand_row, load_cases, write_docx


class DocxQualityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.fixture = load_cases()
        self.short = self.fixture['cases'][0]

    def mutate(self, case, change):
        path = write_docx(case,self.root/'negative.docx')
        with ZipFile(path) as z:
            contents = {name:z.read(name) for name in z.namelist()}
        root = ET.fromstring(contents['word/document.xml'])
        change(root)
        contents['word/document.xml'] = ET.tostring(root,encoding='utf-8',xml_declaration=True)
        with ZipFile(path,'w',ZIP_DEFLATED) as z:
            for name,data in contents.items():
                z.writestr(name,data)
        return path

    def cell(self,root,col=0):
        return root.findall('w:body/w:tbl/w:tr',NS)[1].findall('w:tc',NS)[col]

    def test_six_real_docx_cases_round_trip_and_exact_sources(self):
        self.assertEqual(len(self.fixture['cases']),6)
        self.assertEqual(self.fixture['kind'],'FICTIONAL_REFERENCE_FIXTURES')
        for case in self.fixture['cases']:
            with self.subTest(case=case['id']):
                path = write_docx(case,self.root/(case['id']+'.docx'))
                with ZipFile(path) as z:
                    self.assertIsNone(z.testzip())
                    self.assertIn('[Content_Types].xml',z.namelist())
                    document = ET.fromstring(z.read('word/document.xml'))
                rows = document.findall('w:body/w:tbl/w:tr',NS)[1:]
                for tr,original in zip(rows,case['rows']):
                    for cell,expected in zip(tr.findall('w:tc',NS),expand_row(original)):
                        self.assertEqual([''.join(p.itertext()) for p in cell.findall('w:p',NS)],
                                         [p['text'] for p in expected])
                self.assertEqual(check_docx(case,path)['visual_qa'],'NOT TESTED')

    def test_short_diff_underlines_only_changed_five_and_seven(self):
        path=write_docx(self.short,self.root/'short.docx')
        with ZipFile(path) as z:
            root=ET.fromstring(z.read('word/document.xml'))
        for col,expected in ((0,'五'),(1,'七'),(2,'')):
            spans=[]
            for run in self.cell(root,col).findall('.//w:r',NS):
                if run.find('w:rPr/w:u',NS).get('{'+W+'}val')=='single':
                    spans.append(''.join(run.itertext()))
            self.assertEqual(''.join(spans),expected)

    def test_long_cases_have_pressure_and_asymmetric_case_preserves_old_text(self):
        for index in (1,2,4,5):
            case=self.fixture['cases'][index]
            length=max(sum(len(p['text']) for row in case['rows'] for p in expand_row(row)[col]) for col in range(3))
            self.assertGreater(length,1500)
        new,old,_=expand_row(self.fixture['cases'][4]['rows'][0])
        self.assertEqual(len(old),1)
        self.assertEqual(old[0]['text'],'第七條\u3000應於會議七日前公告。')
        self.assertGreater(len(new[1]['text']),1500)

    def test_multilevel_paragraphs_and_source_typo_preserved(self):
        hierarchy=expand_row(self.fixture['cases'][3]['rows'][0])[1]
        self.assertEqual([p['level'] for p in hierarchy],['article','paragraph','item','subitem','item'])
        self.assertEqual(hierarchy[2]['text'].count('一、'),1)
        self.assertEqual(hierarchy[3]['text'].count('（一）'),1)
        original=expand_row(self.fixture['cases'][2]['rows'][0])[1][0]['text']
        self.assertIn('应',original) # Intentional source glyph; no normalization of quoted/current text.

    def test_changed_truncated_duplicated_or_swapped_text_rejected(self):
        for defect in ('changed','truncated','duplicated','swap'):
            def change(root):
                cell=self.cell(root,1)
                t=cell.find('.//w:t',NS)
                if defect=='changed':
                    target=next(t for t in cell.findall('.//w:t',NS) if '七' in (t.text or ''))
                    target.text=target.text.replace('七','五')
                elif defect=='truncated': t.text=t.text[:-1]
                elif defect=='duplicated': cell.append(copy.deepcopy(cell.find('w:p',NS)))
                else:
                    row=root.findall('w:body/w:tbl/w:tr',NS)[1]
                    cells=row.findall('w:tc',NS)
                    row.remove(cells[0]); row.insert(2,cells[0])
            with self.subTest(defect=defect),self.assertRaises(ValueError):
                check_docx(self.short,self.mutate(self.short,change))

    def test_repeat_header_split_height_and_keep_chain_negative_controls(self):
        for defect in ('header','cantSplit','height','keepNext','keepLines','pageBreakBefore'):
            def change(root):
                table=root.find('w:body/w:tbl',NS)
                if defect=='header':
                    table.find('w:tr/w:trPr/w:tblHeader',NS).set('{'+W+'}val','0')
                elif defect=='cantSplit':
                    table.findall('w:tr',NS)[1].find('w:trPr/w:cantSplit',NS).set('{'+W+'}val','1')
                elif defect=='height':
                    ET.SubElement(table.findall('w:tr',NS)[1].find('w:trPr',NS),'{'+W+'}trHeight',{'{'+W+'}val':'200','{'+W+'}hRule':'exact'})
                else:
                    self.cell(root).find('w:p/w:pPr/w:'+defect,NS).set('{'+W+'}val','1')
            with self.subTest(defect=defect),self.assertRaises(ValueError):
                check_docx(self.short,self.mutate(self.short,change))

    def test_underlined_whitespace_unchanged_text_bad_indent_font_spacing_border_rejected(self):
        for defect in ('whitespace','unchanged','indent','font','spacing','border','grid','cellwidth','alignment'):
            def change(root):
                p=self.cell(root).find('w:p',NS)
                if defect in ('whitespace','unchanged'):
                    if defect=='whitespace':
                        p.find('w:r/w:rPr/w:u',NS).set('{'+W+'}val','single')
                    if defect=='unchanged':
                        for run in p.findall('w:r',NS):
                            if not any(ch.isspace() for ch in ''.join(run.itertext())):
                                run.find('w:rPr/w:u',NS).set('{'+W+'}val','single')
                elif defect=='indent': p.find('w:pPr/w:ind',NS).set('{'+W+'}firstLine','240')
                elif defect=='font': p.find('w:r/w:rPr/w:rFonts',NS).attrib.pop('{'+W+'}eastAsia')
                elif defect=='spacing': p.find('w:pPr/w:spacing',NS).set('{'+W+'}line','360')
                elif defect=='border': root.find('w:body/w:tbl/w:tblPr/w:tblBorders/w:top',NS).set('{'+W+'}color','808080')
                elif defect=='grid': root.find('w:body/w:tbl/w:tblGrid/w:gridCol',NS).set('{'+W+'}w','1000')
                elif defect=='cellwidth': self.cell(root).find('w:tcPr/w:tcW',NS).set('{'+W+'}w','1000')
                else: self.cell(root).find('w:tcPr/w:vAlign',NS).set('{'+W+'}val','center')
            with self.subTest(defect=defect),self.assertRaises(ValueError):
                check_docx(self.short,self.mutate(self.short,change))

    def test_skill_a4_portrait_default_and_exceptions_static_only(self):
        """Guard the written contract; this is not model or visual validation."""
        text=(Path(__file__).resolve().parents[1]/'skills/amendment-drafting/SKILL.md').read_text()
        for literal in ('正式法規文件及修正條文對照表預設採 **A4 直式（portrait）**',
                        '不得僅因條文過長、三欄內容長度差異或減少頁數而自行改為橫式',
                        '長列應跨頁處理',
                        '使用者明確指定其他方向',
                        '已提供具權威性的正式文件範本另有要求',
                        '以使用者要求或該正式範本為準'):
            with self.subTest(clause=literal):
                self.assertIn(literal,text)

    def test_layout_rules_match_the_google_docs_profile(self):
        # The document modes share these layout rules; units differ (C = one character).
        # tests/test_document_modes.py compares every mode's numbers with the shared table.
        text=(Path(__file__).resolve().parents[1]/'skills/amendment-drafting/modes/docx.md').read_text()
        for literal in ('欄寬要同時設在表格的 `w:tblGrid` 與每個儲存格的 `w:tcW`','| 條號＋第一項 | 條文第一項 | C | 凸排 C |','| 第二項及後續無編號項 | 條文後續項 | C | 首行縮排 C |',
                        '| 款 | 條文款 | 2C | 凸排 C |','| 目 | 條文目 | 3C | 凸排 C |',
                        '| 對照表說明欄的分點 | 對照表說明分點 | C | 凸排 C |',
                        '使用者自己的母版另有規定時，以該母版為準'):
            with self.subTest(clause=literal):
                self.assertIn(literal,text)
        # The rebuildable reference files already use the same 款／目 offsets at 12 pt.
        self.assertEqual(INDENTS['item'],{'left':'480','hanging':'240'})
        self.assertEqual(INDENTS['subitem'],{'left':'720','hanging':'240'})

    def test_skill_pagination_and_validation_limit_clauses_static_only(self):
        text=(Path(__file__).resolve().parents[1]/'skills/amendment-drafting/modes/docx.md').read_text()
        for literal in ('w:tblHeader','w:cantSplit','keepNext','keepLines','exact','VISUAL QA: NOT TESTED',
                        '長短差異造成的空白欄不代表內容遺失','不能拿靜態規則或 CI PASS 冒充版面驗證'):
            self.assertIn(literal,text)


    def test_rules_learned_from_other_ai_results_static_only(self):
        """Findings recorded in docs/platforms/model-compatibility.md; rule presence only, not model behavior."""
        folder=Path(__file__).resolve().parents[1]/'skills/amendment-drafting'
        required={'SKILL.md':('What is left must be identical, character for character','Report how many rows were compared',
                              '新增條文全文加底線，包含完整的條號（「第」與「條」也要）','條次保留時，條號沒有改變，不加底線',
                              'every character except whitespace must be underlined, including the whole article number',
                              'a kept article number is not underlined in either column',
                              'its effect changes too, even if only the cross-reference is edited',
                              'State that effect in 說明 and point it out to the user; do not describe the provision as unchanged',
                              'an inference that the text does not settle goes in your reply, not in 說明',
                              'The four numbers must add up to the number of data rows',
                              'Use exactly these numbers in 修正總說明, counted as 條 and not as table rows','if none is, do not mention that kind',
                              'State only the part that is actually applied','「增訂 2＋刪除 1＋修正 4＋僅變更條次 3＝10 列」',
                              'Keep drafting notes and undecided matters in your reply, not in the document',
                              'or that another change is still being discussed and is not included',
                              'look up whether the content of that article changed; if it did, 說明 must state the effect, not only the new number',
                              '原本沒有編號時不要自行加上'),
                  'modes/docx.md':('specify **標楷體** in the file, even when it is not installed in your environment',
                                   'Use a fallback font only to render a preview, and do not write its name into the file',
                                   'never claim to have seen a font that the environment does not have',
                                   '交付前從完成的檔案讀回每個段落的左縮排與首行設定，包含對照表以外的段落，例如提案說明的各點',
                                   '左縮排應該在 0 到 4 個字之間；超過就是單位換算錯誤',
                                   '都不得為了減少頁數縮小字級；放不下就增加頁數')}
        for name,clauses in required.items():
            text=(folder/name).read_text(encoding='utf-8')
            for literal in clauses:
                with self.subTest(file=name,clause=literal):
                    self.assertEqual(text.count(literal),1)
        # The older rule let an environment without 標楷體 write another font into the file.
        self.assertNotIn('then a fallback font that displays Traditional Chinese correctly, and report any fallback',(folder/'modes/docx.md').read_text(encoding='utf-8'))


if __name__=='__main__':
    unittest.main()
