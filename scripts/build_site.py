#!/usr/bin/env python3
"""Build the small website. Each job has one text file to send to an AI, and the same rules as a page.

ChatGPT and Gemini open the page but get only a part of it, so people download the file and send it instead.
ChatGPT does read the whole file on GitHub, so the sentence to copy points there.
The Skill files stay the only source: nothing here is edited by hand.
"""
import argparse
import html
import importlib.util
from pathlib import Path
import re
import shutil
import sys

spec = importlib.util.spec_from_file_location('validation', Path(__file__).resolve().parent / 'validate.py')
validation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validation)

SITE = 'https://clock1025.github.io/sa-legal-skills/'
FILES = 'https://github.com/Clock1025/sa-legal-skills/blob/website/'  # The same text files, for AI tools that read GitHub better.
GUIDE = 'FOR-AI.md'
CASE = 'docs/examples/fictional-amendment-case.txt'
APPS = (('ChatGPT', 'https://chatgpt.com/'), ('Claude', 'https://claude.ai/new'), ('Gemini', 'https://gemini.google.com/app'))
# `first` is the one question that the AI asks after reading, so that a bare address is enough to start.
JOBS = (
    dict(page='check', title='檢查現在的規定', choice='看懂或檢查現在的規定', skill='regulation-review',
         text='想確認某件事合不合規定、誰有權限，或程序該怎麼走。', purpose='檢查學生自治組織現在的規定',
         first='你想弄清楚哪一件事？例如『副會長能不能代理會長』。'),
    dict(page='proposal', title='寫修法提案', choice='已經知道要怎麼改，想寫成正式提案', skill='amendment-drafting',
         text='已經知道要怎麼改，想寫成條文、對照表和提案說明。', purpose='寫學生自治組織的修法提案',
         first='請先給我現行條文的全文，並告訴我是哪一天的版本。貼文字或傳檔案都可以；還沒有案件，也可以說『我想練習』。'),
    dict(page='reform', title='大改整套制度', choice='要大改整套制度，還有很多事沒決定', skill='large-scale-reform',
         text='要改的地方很多，還有很多事沒決定，想先整理清楚。', purpose='規劃學生自治制度的大改革',
         first='你想改哪一套制度？現在最大的問題是什麼？'),
)


def read(root, name):
    return (root / name).read_text(encoding='utf-8')


def version(root):
    return re.search(r'v\d+\.\d+\.\d+', read(root, GUIDE)).group(0)


def sources(root, job):
    """Rule files for one job, in reading order. Document modes still on trial are left out."""
    modes = [mode for mode, status in validation.mode_statuses(root).items() if status in validation.PACKAGED['stable']]
    return [('開始說明', GUIDE), (f'規則：{job["skill"]}/SKILL.md', f'skills/{job["skill"]}/SKILL.md'),
            *((f'文件規則：modes/{mode}.md', f'{validation.MODES}/{mode}.md') for mode in modes if job['page'] == 'proposal')]


def sentence(job):
    return f'請照這個檔案的說明，幫我{job["purpose"]}：\n{FILES}{job["page"]}.txt'


def fill(template, **values):
    for name, value in values.items():
        template = template.replace('{{' + name + '}}', value)
    left = re.findall(r'\{\{[A-Z]+\}\}', template)
    validation.require(not left, f'unfilled website fields: {left}')
    return template


def guide(job, place):
    """How the AI starts. The same steps open the web page and the text file."""
    failed = f'我讀不到完整的規則。請到 {SITE} ，在『{job["title"]}』按『下載檔案』，把檔案傳給我，再輸入『開始』。如果你已經傳過檔案，請換一個 AI。'
    steps = ['從頭讀到最後一行，只拿到摘要不算讀完。這次需要的規則都已經在裡面，不必開其他網址。',
             f'讀完後，第一次回覆只寫這幾句，先不附紀錄，○○換成你讀到的確認碼：「規則讀完了，確認碼是○○。我會一步一步帶你做，一次只問一件事。{job["first"]}」',
             f'看不到確認碼，或只拿到摘要時，不要說讀完了，改回這句：「{failed}」',
             '接下來照「開始說明」和規則做。']
    if job['page'] == 'proposal':  # The address comes last, so that no punctuation is read as part of it.
        steps.append(f'要做 Word 檔而拿不到空白母版時，也能照 modes/docx.md 的說明做。母版網址：{SITE}proposal-template.docx')
    return f'{place}收錄「{job["title"]}」需要的全部規則，用來{job["purpose"]}。使用者請你照著做，或只傳來{place}、沒有說明時，建議這樣開始：', steps


def ways(job):
    """One way for every AI. ChatGPT and Claude read the file on GitHub, so their users may copy the address instead."""
    page, name = job['page'], f'{job["title"]}.txt'
    links = [f'<a href="{url}">{app}</a>' for app, url in APPS]
    return f'''<a class="action" href="{page}.txt" download="{name}" data-next="{page}-file">下載檔案</a>
<button class="short" type="button" data-next="{page}-copy">用 ChatGPT 或 Claude 可以只複製網址</button>
<div class="next" id="{page}-file" aria-live="polite" hidden>
<ol>
<li>打開你用的 AI，開一個新對話：
<span class="apps">{" ".join(links)}</span></li>
<li>傳剛才下載的「{name}」。</li>
<li>輸入「開始」，送出。</li>
</ol>
<p>找不到檔案時，看看手機或電腦的「下載」。沒有開始下載時，請改用 Safari 或 Chrome 打開這個網頁。</p>
</div>
<div class="next" id="{page}-copy" aria-live="polite" hidden>
<p class="status">已複製。在 AI 開一個新對話，貼上後送出：</p>
<p class="apps">{" ".join(links[:2])}</p>
<blockquote>{html.escape(sentence(job))}</blockquote>
</div>'''


def rules_page(root, job, label):
    intro, steps = guide(job, '這一頁')
    parts = '\n'.join(f'<h2>{html.escape(name)}</h2>\n<pre>{html.escape(read(root, path), quote=False)}</pre>'
                      for name, path in sources(root, job))
    return fill(read(root, 'website/rules.html'), TITLE=job['title'], STYLE=read(root, 'website/style.css'),
                INTRO=intro,
                STEPS='\n'.join(f'<li>{step}</li>' for step in steps), VERSION=label, PARTS=parts)


def rules_file(root, job):
    """The same rules as plain text, for an AI that cannot open links."""
    intro, steps = guide(job, '這個檔案')
    lines = [f'學生自治法規工具 {version(root)}：{job["title"]}', '',
             '【給使用者】這個檔案是給 AI 看的，你不用自己讀。開一個新對話，把檔案傳給 AI，再輸入「開始」就好。', '',
             f'【給 AI】{intro}', '', *(f'{index}. {step}' for index, step in enumerate(steps, 1))]
    for name, path in sources(root, job):
        lines += ['', f'========== {name} ==========', '', read(root, path).rstrip('\n')]
    return '\n'.join([*lines, '', '規則到此全部結束。', ''])


def home_page(root, label):
    jobs = '\n'.join(f'<section class="job">\n<h2>{job["title"]}</h2>\n<div class="job-body">\n<p>{job["text"]}</p>\n'
                     f'{ways(job)}\n</div>\n</section>' for job in JOBS)
    links = '\n'.join(f'<li>{job["choice"]}：<a href="{SITE}{job["page"]}/">{SITE}{job["page"]}/</a></li>' for job in JOBS)
    return fill(read(root, 'website/index.html'), STYLE=read(root, 'website/style.css'), SCRIPT=read(root, 'website/copy.js'),
                JOBS=jobs, LINKS=links, VERSION=label)


def build(root, output, draft=False):
    label = version(root) + ('　測試中，還沒正式發布。' if draft else '')
    output.mkdir(parents=True)
    (output / '.nojekyll').write_text('', encoding='utf-8')  # Serve the files as they are.
    (output / 'README.md').write_text('這個分支只放網站的成品，由主要分支的 `scripts/build_site.py` 產生，請不要直接修改。\n', encoding='utf-8')
    (output / 'index.html').write_text(home_page(root, label), encoding='utf-8')
    for job in JOBS:
        (output / job['page']).mkdir()
        (output / job['page'] / 'index.html').write_text(rules_page(root, job, label), encoding='utf-8')
        (output / f'{job["page"]}.txt').write_text(rules_file(root, job), encoding='utf-8')
    shutil.copyfile(root / CASE, output / 'practice-case.txt')
    shutil.copyfile(root / validation.WORD_TEMPLATE, output / 'proposal-template.docx')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output', type=Path, required=True, help='a new folder')
    parser.add_argument('--draft', action='store_true', help='mark every page as a test version')
    args = parser.parse_args()
    try:
        build(args.root, args.output, args.draft)
    except (ValueError, OSError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    for path in sorted(args.output.rglob('*')):
        if path.is_file():
            print(f'{path.relative_to(args.output)}: {path.stat().st_size} bytes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
