---
mode: word
status: prerelease
---

# Word mode

Use this file with [`amendment-drafting`](../SKILL.md); read that file first. Its legal rules, shared layout, template and underline rules all apply here. This file adds only what Word needs.

This mode edits the document the user has open in Word, through an assistant that works inside Word, such as Claude for Word. It does not generate a separate file; for that the user has to choose DOCX mode.

**This mode is a trial version.** So far it has been tested only with Claude for Word in Word on the web, with the pages checked in desktop Word. Tell the user so, and report only what you actually did and checked.

## Before writing

- Confirm that you can read and edit the open document, and that it is the document the user means. If you can only chat, say so and give the text instead.
- The open document must be a working copy. If it could be the user's original template, ask before the first write, unless the user has already said that it is a copy.
- If the user has no template, offer this project's public blank Word template, [`assets/proposal-template.docx`](../assets/proposal-template.docx): the user saves a copy, opens it in Word and asks you again there.
- Keep the document's current Track Changes setting; do not turn it on or off without being asked. Word shows tracked insertions with an underline, so never treat revision marks as the formal underline, which is always real font formatting.

## Use the template's styles

Styles are the most reliable way to keep the layout stable, for you and for people who edit later.

- List the paragraph styles in the document. If the template has styles for 第一項, 後續項, 款, 目, 說明分點 and the titles, apply them, and add no direct indents, fonts or sizes on top.
- If a style is missing, set native paragraph indents instead and tell the user which paragraphs were set directly. Word uses a left indent and a first-line value, where a negative first-line value is a hanging indent:

| Paragraph | Characters (first / continuation) | Left indent | First line |
| --- | --- | --- | --- |
| 條號＋第一項（12 pt） | 0 / 1 | 12 pt | −12 pt |
| 第二項及後續無編號項（12 pt） | 2 / 1 | 12 pt | 12 pt |
| 款（12 pt） | 1 / 2 | 24 pt | −12 pt |
| 目（12 pt） | 2 / 3 | 36 pt | −12 pt |
| 說明欄分點（12 pt） | 0 / 1 | 12 pt | −12 pt |
| 沒有分點的說明欄 | 0 / 0 | 0 pt | 0 pt |
| 提案「說明」各點（14 pt） | 0 / 1 | base + 14 pt | −14 pt |

- "Base" is the first-line position the template gives the 說明 items. At other font sizes, one character equals the font size of that paragraph.
- New rows and paragraphs copy the formatting around them. Set the right style on each, and clear inherited underline.
- If the document has no template formatting at all, ask whether to move to a copy of a template. If the user wants to keep this document, use 標楷體, black table borders and the shared indents, and say that these are defaults.

## Write without overwriting others

Word has no write that is rejected when someone else has changed the text. Reduce the risk and report it:

- Immediately before each write, read the target paragraph again and confirm that it still holds the expected text.
- Change only the characters that need to change, not the whole paragraph, row or table.
- When others may be editing, never rebuild a table or replace a range that contains text you did not write. Keep their notes and additions, mention them, and let the user decide whether to remove them.
- Ask the others to stay out of the paragraph you are changing. Report that two people changing the same sentence at the same moment cannot be blocked.

## Table and page

- Repeat the header row by setting the table's header row count to 1. Let every row break across pages.
- After adding rows, check the border color. In both tests that added rows in Word on the web, black borders turned green after rows were added. Set the borders back to black (`#000000`); in one test that had no effect. Rebuild the table only if nothing else works, nobody else is editing, and you have just read its full content. Word joins two tables that touch, so keep a paragraph between the old and the new table until the old one is deleted, then check that only one table is left.
- Start the comparison title on a new page with paragraph formatting, not with blank lines.
- Word on the web may not let you read the paper size and margins, and page settings found in the document's OOXML there may be defaults instead of the real ones. Do not guess: report them as not checked and ask the user to check them in desktop Word.
- **Long title.** The usable width in the shared rule is the page width minus the side margins. Do not use the table width, which can be smaller: in a test, that put one character too many on the first line and split a word. The public template (A4, comparison table 418.5 pt wide) has 80 pt side margins, so its usable width is 435.3 pt. For any other template whose margins you cannot read, ask the user for the left and right margins (「版面配置」→「邊界」). After setting the indents, tell the user where the title should break and ask them to look. If the first line holds one character too many, add half a character width to each side (10 pt for a 20 pt title); if one too few, subtract it.

## Verify and deliver

1. Read the document again and compare text, styles, underline, header row, borders, leftover placeholders and revision marks with the intended result.
2. You usually cannot see the page itself. Report **VISUAL QA: NOT TESTED** and ask the user to open the document in desktop Word on a computer that has 標楷體, then check that the paper is A4, the title breaks where you planned, and every page repeats the header row.
3. For a PDF, desktop Word can save it directly: 「檔案」→「另存新檔」→「PDF」. Ask the user to check that the text is still 標楷體. The browser printing needed for Google Docs is not needed here.
4. Before the user sends the file as a formal document, remind them that Word stores the last editor's name and information about the assistant's add-in. In desktop Word, 「檔案」→「資訊」→「檢查問題」→「檢查文件」 can remove it.
5. Report separately: text, formatting readback, page view, and editing by several people.

---

這份規則到此結束。確認碼：獼猴
