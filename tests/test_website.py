"""The website carries the released rules word for word. Static checks; no AI reads these pages here."""
import html
import importlib.util
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_site', ROOT / 'scripts/build_site.py')
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)
validation = site.validation


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


class WebsiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='sa-site-test-')
        cls.addClassCleanup(cls.temp.cleanup)
        cls.out = Path(cls.temp.name) / 'site'
        site.build(ROOT, cls.out)
        cls.home = (cls.out / 'index.html').read_text(encoding='utf-8')
        cls.pages = {job['page']: (cls.out / job['page'] / 'index.html').read_text(encoding='utf-8') for job in site.JOBS}
        cls.files = {job['page']: (cls.out / f'{job["page"]}.txt').read_text(encoding='utf-8') for job in site.JOBS}

    def test_only_the_expected_files_are_published(self):
        found = {path.relative_to(self.out).as_posix() for path in self.out.rglob('*') if path.is_file()}
        self.assertEqual(found, {'.nojekyll', 'README.md', 'index.html', 'practice-case.txt', 'proposal-template.docx',
                                 *(f'{page}/index.html' for page in self.pages), *(f'{page}.txt' for page in self.files)})
        self.assertEqual((self.out / 'proposal-template.docx').read_bytes(), (ROOT / validation.WORD_TEMPLATE).read_bytes())
        self.assertEqual((self.out / 'practice-case.txt').read_bytes(), (ROOT / site.CASE).read_bytes())

    def test_each_page_and_file_carries_its_rules_word_for_word(self):
        accepted = [f'{validation.MODES}/{name}.md' for name, status in validation.mode_statuses(ROOT).items() if status == 'accepted']
        self.assertEqual({job['skill'] for job in site.JOBS}, set(validation.SKILLS))
        for job in site.JOBS:
            expected = ['FOR-AI.md', f'skills/{job["skill"]}/SKILL.md', *(accepted if job['page'] == 'proposal' else [])]
            rules = [read(name) for name in expected]
            with self.subTest(page=job['page']):
                blocks = re.findall(r'<pre>(.*?)</pre>', self.pages[job['page']], re.S)
                self.assertEqual([html.unescape(block) for block in blocks], rules)
                positions = [self.files[job['page']].find(text.rstrip('\n')) for text in rules]
                self.assertNotIn(-1, positions)
                self.assertEqual(positions, sorted(positions))
                # Modes still on trial stay out, like in the stable ZIP.
                self.assertNotIn(validation.READ_TO_END.search(read(f'{validation.MODES}/word.md')).group(1), self.files[job['page']])

    def test_the_first_reply_is_fixed_and_asks_one_question(self):
        for job in site.JOBS:
            for text in (html.unescape(self.pages[job['page']]), self.files[job['page']]):
                with self.subTest(page=job['page']):
                    start = text[:text.index('# 給 AI：開始說明')]
                    # Describe what the page is for. AI tools distrust a page that tells them what its reader wants.
                    self.assertIn(f'收錄「{job["title"]}」需要的全部規則', start)
                    self.assertIn('從頭讀到最後一行，只拿到摘要不算讀完', start)
                    self.assertIn('先不附紀錄', start)
                    self.assertIn(f'「規則讀完了，確認碼是○○。我會一步一步帶你做，一次只問一件事。{job["first"]}」', start)
                    # The choice between the three jobs belongs to the home page only; here it would compete.
                    self.assertNotIn('哪一件事？\n', text.replace('你想弄清楚哪一件事？', ''))

    def test_incomplete_reading_has_its_own_reply(self):
        # One AI got only a summary, filled in "none" as the code and still said that it had read everything.
        for job in site.JOBS:
            page, text = html.unescape(self.pages[job['page']]), self.files[job['page']]
            with self.subTest(page=job['page']):
                for start in (page, text):
                    self.assertIn('看不到確認碼，或只拿到摘要時，不要說讀完了，改回這句：', start[:start.index('# 給 AI：開始說明')])
                    # The file may be uploaded or read from a link, so its reply names the download too.
                    self.assertIn(f'請到 {site.SITE} ，在『{job["title"]}』按『下載檔案』，把檔案傳給我，再輸入『開始』。', start)

    def test_every_job_has_one_main_button_for_all_ai_tools(self):
        self.assertEqual(self.home.count('<a class="action"'), len(site.JOBS))
        self.assertEqual(self.home.count('<button class="short"'), len(site.JOBS))
        for job in site.JOBS:
            # This exact sentence let ChatGPT read to the last line; the website address did not.
            sentence = html.escape(f'請照這個檔案的說明，幫我{job["purpose"]}：\n{site.FILES}{job["page"]}.txt')
            with self.subTest(page=job['page']):
                self.assertIn(f'href="{job["page"]}.txt" download="{job["title"]}.txt"', self.home)
                self.assertEqual(self.home.count(f'<blockquote>{sentence}</blockquote>'), 1)
                for panel in ('file', 'copy'):
                    self.assertIn(f'data-next="{job["page"]}-{panel}"', self.home)
                    self.assertIn(f'id="{job["page"]}-{panel}"', self.home)

    def test_home_page_and_github_page_tell_the_ai_the_same(self):
        readme = read('README.md')
        block = readme[readme.index('## 給 AI'):readme.index('## 版本與功能')]
        home = html.unescape(re.sub(r'<[^>]+>', '', self.home[self.home.index('<h2>給 AI</h2>'):]))
        for number, job in enumerate(site.JOBS, 1):
            address = f'{site.SITE}{job["page"]}/'
            # ChatGPT read GitHub but not the website, so this page points to the files on GitHub first.
            self.assertIn(f'{number}. {job["choice"]}：<{site.FILES}{job["page"]}.txt>', block)
            self.assertIn(f'<{address}>', block)
            self.assertIn(f'{job["choice"]}：{address}', home)
            self.assertIn(f'<{address}>', read('FOR-AI.md'))
        for sentence in ('可以直接問想做哪一件；選好後，請把對應的', '從頭讀到最後一行，再照裡面的說明開始', '按那件事的「下載檔案」，把檔案傳給你', '還沒讀到規則前，請不要憑印象開始'):
            self.assertIn(sentence, block)
            self.assertIn(sentence, home)

    def test_pages_need_nothing_from_other_sites(self):
        allowed = (site.SITE, 'https://github.com/Clock1025/sa-legal-skills', *(url for _, url in site.APPS))
        for name, page in {'index': self.home, **self.pages}.items():
            own = re.sub(r'<pre>.*?</pre>', '', page, flags=re.S)
            with self.subTest(page=name):
                self.assertNotRegex(own, r'<(?:script|img|iframe)[^>]+src=|@import|<link[^>]+stylesheet')
                self.assertEqual([url for url in re.findall(r'href="(https?://[^"]+)"', own) if not url.startswith(allowed)], [])
                self.assertNotRegex(own, r'\{\{|localStorage|cookie')

    def test_version_and_test_label(self):
        self.assertIn(f'<footer>{site.version(ROOT)}　', self.home)
        everything = [self.home, *self.pages.values()]
        self.assertFalse(any('測試中' in page for page in everything))
        with tempfile.TemporaryDirectory(prefix='sa-site-draft-') as directory:
            target = Path(directory) / 'site'
            command = [sys.executable, str(ROOT / 'scripts/build_site.py'), '--output', str(target), '--draft']
            self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertTrue(all('測試中，還沒正式發布。' in page.read_text(encoding='utf-8') for page in target.rglob('*.html')))
            # An existing folder is never overwritten.
            self.assertEqual(subprocess.run(command, capture_output=True).returncode, 1)


if __name__ == '__main__':
    unittest.main()
