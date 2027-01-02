---
mode: google-docs
status: accepted
---

# Google Docs mode

Use this file with [`amendment-drafting`](../SKILL.md); read that file first. Its legal rules, shared layout, template and underline rules all apply here. This file adds only what Google Docs needs.

Every write, including row and style changes, follows the Document workflow in `SKILL.md`: a fresh read, a conditional write with `writeControl.requiredRevisionId`, then readback.

## Copy the template

- **Which template.** Use the template the user supplies. If there is none, use this project's public blank template, which anyone can view and copy but only its owner can edit: <https://docs.google.com/document/d/1TYdBxb17cW9CVYCr-OYX53Kb3vx9dtbsyTnq2RNr2Wk/edit>
- **Authorization.** A request for a new proposal document in Google Docs authorizes one private copy in the user's own Drive. Name the copy after the instrument, so that nobody mistakes it for the template, and leave its sharing settings alone.
- Before copying, confirm that the tools can read, edit locally and write conditionally. If any of these is unsupported or denied, stop and report.
- **If only copying fails**, ask the user to open the template's address with `/copy` at the end instead of `/edit`, press 「建立副本」 and send you the link of the new copy. For the public template, that page is <https://docs.google.com/document/d/1TYdBxb17cW9CVYCr-OYX53Kb3vx9dtbsyTnq2RNr2Wk/copy>. Continue in that copy; do not switch modes or build a substitute.
- Copy only the chosen template and keep the template read-only. Record the copy's document ID, tab IDs and current revision, and verify that the editable destination differs from the template before any write. Do not assume tab IDs, indices or permissions survive copying.
- If the copy result is ambiguous, reconcile the returned resource or an authorized listing before retrying; if identity stays unclear, stop rather than create duplicates. Resume the verified working copy on later turns instead of copying again.

## Write rows and text

- **Add rows.** Insert native rows when there are more than two provisions, and read them back before calculating cell ranges.
- **Write in batches.** Provisions confirmed together may share one atomic batch, ordered from the last cell to the first so that earlier indices stay valid, followed by one readback. Google Docs API indices are UTF-16 code units; recalculate them from the latest read after any text or row change, never from string-length guesses or cached values.
- **Set styles on new ranges.** Inserted paragraphs and rows inherit the style at the insertion point (underline, indents, `pageBreakBefore`); set and read back these on every new range. After creating a document by HTML import, set A4, font, line spacing, hanging indents and page breaks natively, because a tested Drive import produced US Letter pages and lost the rest.
- **Checkpoint.** Record the document, tab and revision with each verified step, so that an interrupted session can resume from the last readback.

## Underline changed text

Apply [Comparison table markup](../SKILL.md#comparison-table-markup) as native text styles.

- Compare the verified current wording with the confirmed wording, then map only the changed characters to ranges in the latest read. A 「七」→「五」 change must not also underline 「日前」.
- When an underlined span ends a paragraph, Google Docs also underlines the trailing newline; clear that newline in the same batch.
- Read back effective underline runs, including inherited styles. If the style spread, record the defect and correct only the affected AI-managed spans in a new conditional write; do not call the first attempt PASS or clear collaborators' formatting wholesale.
- If exact styling is unsupported, report it as incomplete; never change legal wording to disguise it.

## Layout

These are the public template's settings; a template the user supplies keeps its own. Set them natively, only within the authorized scope, and read back the effective values. They never justify changing legal text or human edits.

| Element | Setting |
| --- | --- |
| Page | A4 portrait |
| Font | `DFKai-SB` (標楷體) on all text, including inserted rows and paragraphs |
| First-page title 「學生議會關係文書」 | 24 pt |
| 案由／說明／提案人 | 14 pt; long text flows across pages without shrinking |
| Comparison title 「〔法規名稱〕修正草案對照表」 | 20 pt, with a native page break after all proposal text (not necessarily page two) |
| Comparison table | header and body 12 pt; three equal fixed columns of 139.5 pt each |

**Indents.** The shared layout table in points, set as native `indentFirstLine` / `indentStart`:

| Paragraph | First line / continuation (pt) |
| --- | --- |
| 提案「說明」各點（14 pt） | 0 / 14 |
| 條號＋第一項 | 0 / 12 |
| 第二項及後續無編號項 | 24 / 12 |
| 款 | 12 / 24 |
| 目 | 24 / 36 |
| 說明欄分點（一、二、…） | 0 / 12 |
| 沒有分點的說明欄 | 0 / 0 |

- The 14 pt 說明 items hang one character from the template's own `indentFirstLine`. Add that base to both values, even if the template stores a wider hang: items stored as 42 / 70 pt become 42 / 56 pt.
- The other rows apply to 12 pt table cells. Resolve each paragraph's real level first (條 → 項 → 款 → 目).

**Table pages.** After the rows are filled, repeat the header row on every page with `pinTableHeaderRows` (`pinnedHeaderRowsCount: 1`). Let every row, short or long, continue onto the next page: leave `preventOverflow` off, and set it to `false` with `updateTableRowStyle` on any row that has it on. Keeping a row whole can leave a large blank area at the page bottom, and some provisions are longer than a page. `keepLinesTogether=true` on a short 項／款／目 may prevent an isolated first line; use it only where it leaves no large blank area. If the tool rejects a setting, keep the table as it is and report the limit. None of this blocks delivery.

**Long titles.** Apply the shared long-title rule by setting the centered paragraph's native `indentStart`, `indentFirstLine` and `indentEnd` to the one calculated value. Here the usable width is the page width minus the side margins, and the title size is 20 pt.

**Punctuation at line breaks.** Google Docs does not end a line with 「（」, so 「（含）」 may move to the next line as a unit and leave a gap. It also lets 「，」, 「；」 and 「：」 start a line. Accept both; no tested font, document language or alignment changes them. Never insert U+000B, U+200B, spaces or other characters into legal text to change a break: they stay in copied or exported text and can look like a new 項. Only if the user asks to fix a specific line, set that paragraph's native `indentEnd` to one character width (12 or 14 pt) and check the page again, because later edits move the breaks.

**Font and PDF.** Google Docs does not supply 標楷體. A browser on a computer that has it displays and prints it correctly, but Google's own PDF export substitutes MS-PGothic and halves the width of 「（）」, which also changes line breaks. Do not deliver, or judge layout from, a Google PDF export of a `DFKai-SB` document. Tell the user to open the document in a browser on such a computer, press Ctrl+P, choose 「另存為 PDF」 as the destination and check that the preview shows 標楷體. 「Microsoft Print to PDF」 turns the text into unselectable outlines. Copy legal text from the document, not from the printed PDF, whose text can contain invisible characters. If no such computer is available, offer `Iansui` (芫荽), a kai-style font that Google Docs supplies and exports correctly, and switch only with the user's agreement.

## Verify and deliver

1. Read all produced tabs, run the comparison in `SKILL.md`, and read back every layout value above.
2. A font-name readback does not prove rendering. If a browser tool runs on a computer that has 標楷體, check every page on the document's read-only `/preview` page, which matched the printed PDF line by line in testing. Otherwise rendering stays NOT TESTED until the user's printed PDF confirms it.
3. Request user visual acceptance of the actual copy: pagination, long rows, clipping, repeated headers and font display. Earlier acceptance of the template does not verify a new copy, model or platform.
4. Report operations, text/style readback, rendering, user visual acceptance and cross-platform fonts separately, with their scope. No API run means **GOOGLE DOCS LIVE OPERATIONS: NOT TESTED**; no actual visual review means **VISUAL QA: NOT TESTED**.

Optional details: [Google Docs workflow](../../../docs/google-docs-workflow.md) and [template acceptance](../../../docs/acceptance/google-docs-template.md). These rules also work without those pages, for example from the Release ZIP.

---

這份規則到此結束。確認碼：白鷺
