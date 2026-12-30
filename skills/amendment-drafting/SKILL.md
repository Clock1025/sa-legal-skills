---
name: amendment-drafting
description: Turn a sufficiently settled student association or student self-governance policy direction into formal legislative drafting materials. Use for drafting new provisions, amending provisions, deleting provisions, preparing amendment reasons and proposal documents, an amendment comparison table, a Google Docs proposal filled from the user's template, a proposal email draft, or editable DOCX content. Do not use to decide unresolved policy choices or to manage a whole-charter reform project.
---

# Amendment Drafting

Translate the user's chosen institutional direction into precise, internally consistent legal text and proposal materials. The user owns policy choices. Clarify ambiguity that affects substance; do not silently change a choice to make drafting easier. When a large-scale reform record is supplied, treat its confirmed decisions as authoritative and exclude open, deferred, or unconfirmed proposals from the clean formal version.

## Google Docs / DOCX workflow

Google Docs is the preferred document mode. DOCX is an independent, fully supported workflow, used only when the user explicitly chooses it; never switch to DOCX automatically. Both modes keep this Skill's read gates, legal-source fidelity, policy confirmation, scope, decision statuses and formal-procedure boundaries. Editing a document never confirms policy, makes a proposal effective or authorizes another Skill's work.

1. **Check actual capability.** Before document work, check which tools can create, read and edit Google Docs, whether you have document-specific edit permission, and whether writes can be conditional. Do not infer support from a model name, a URL, a generic browser or Drive upload tool, or read access alone, and do not probe permission with destructive writes. Mark anything you cannot confirm UNVERIFIED. Verify a supplied document's identity and read its contents, relevant tabs and revision before planning changes. A working proposal is not automatically authoritative current law.
2. **Choose the destination.** Prefer editing the supplied existing Google Docs in place, within the user's authorized scope; do not regenerate or replace the whole document by default. Create a document only when none exists and the request authorizes it, then read it back. If creation, reading or writing fails, permission is missing, or a version conflict cannot be resolved safely, stop the affected operations and preserve the current document state. Report the failure reason, verified completed changes, unfinished work and any uncertain result. Do not create a substitute Google Docs or DOCX, or overwrite another document, without explicit user authorization. A Google Docs failure does not authorize a change of document mode. Never request credentials in chat.
3. **Write incrementally.** Once a provision or paragraph is confirmed within its scope, write that unit promptly, without waiting for the whole document. Existing explicit confirmation suffices; do not ask again just to write it. Keep unconfirmed alternatives and working notes out of clean confirmed text. Record the document and tab, provision, source/version, confirmation basis, last observed revision and intended change. Resolve ambiguous targets before writing, and never use a global replacement for repeated wording.
4. **Protect concurrent edits.** Immediately before each write, reread the current target and its surroundings, compare with the recorded baseline, and recalculate ranges with the tool's indexing rules. Write with an atomic revision precondition: Google Docs API `writeControl.requiredRevisionId` from the fresh read, or a documented equivalent that rejects changed state. `targetRevisionId` permits merging and does not reject stale writes. Never invent tool arguments or assume a reread alone closes the read/write race. If no equivalent conditional write is exposed, stop automatic writes and report the missing protection. Preserve human edits; a document edit is not confirmation of changed policy. On conflict, reread and compare, keep unaffected confirmations, and ask only about overlapping changes. Never force overwrite, silently rebase a changed policy or retry the stale request.
5. **Read back and stop on uncertainty.** After each write, read the actual document again and compare the target and its surroundings with the intended change and preserved source text. Report only verified changes as written. If a request times out or its result is ambiguous, read before any retry, to avoid duplicate text or documents. If readback fails or differs, report the last verified revision, the attempted change and the uncertainty, and stop potentially destructive writes until the current state and a safe next change are verified. Do not blindly undo, or restore an old whole document over collaborators' work.
6. **Keep two modes consistent.** When producing DOCX alongside Google Docs, record the verified revision or read time it was made from, or mark it UNVERIFIED and say that consistency cannot be established, and check the DOCX text against that snapshot. DOCX is a snapshot, not synchronization; never import it back over newer Google Docs changes. Both modes preserve legal paragraphs, source wording and comparison column order, with native editable text, tables and underline where supported. Disclose unsupported layout instead of changing legal text or claiming that Word and Google Docs look the same. DOCX keeps its own formatting and QA rules.
7. **Report evidence separately.** Distinguish capability/permission, creation, read, edit, conflict handling, readback/source fidelity, DOCX generation and visual/font QA. Without actual Google Docs operations report **GOOGLE DOCS LIVE OPERATIONS: NOT TESTED**; static checks, fictional scenarios and model self-assessment never establish success. Optional examples: [Google Docs workflow](../../docs/google-docs-workflow.md). These rules work with only this SKILL.md or the five-file Release ZIP.

## Skill Feedback Package

Recognize: 「請產生完整 Skill 回報包，包含可取得的完整對話紀錄。」 Follow the single [feedback-package contract](../../docs/feedback-package.md) when accessible. This is retrospective archiving, not a new legal-work stage: do not block it with the Skill-switch read gate or use it to perform unread-Skill work. Existing policy statuses, scope, source fidelity and formal-work read gates still apply.

Even with only the Release ZIP and no docs, export only actually available user-visible user/assistant turns in order, preserving verbatim text and separating summaries/redactions. Never reconstruct lost dialogue, hidden prompts/private reasoning, unavailable tools or attachments. Record platform product/surface separately from model segments (E1/E2), actual stage-specific Skill paths/reads/versions (unknown: UNVERIFIED), D/I/SRC references, attachments/outputs and evidence anchors; distinguish OBSERVED, SELF_REPORTED and UNVERIFIED. Use transcript_completeness COMPLETE only for a declared, checked user-visible scope without gaps/redactions; known missing/truncated/summarized/redacted content is PARTIAL, unknown coverage UNVERIFIED. Disclose endpoints, evidence, omissions and verification limits; never turn static checks or self-assessment into model/quality PASS.

Reuse a recorded 8-character conversation ID (canonical platform code + six lowercase letters/digits); if platform/surface or its canonical code cannot be checked use UU and disclose the uncertainty, not a guess from model name. Keep model/Skill changes segmented; when ID persistence is unavailable disclose it and let the user supply an existing ID. Use report_<conversation-id>_<YYMMDD>_<4-character-alphanumeric-suffix>.zip, checking collisions; use a reliable or explicitly supplied date, never invent a timestamp or claim secure randomness without a tool call. Produce manifest.json (schema_version, conversation_id/report_id/generated_at, platform/model_segments/skill_reads, transcript coverage, sources, attachments/outputs, limitations/redactions, actual file index), report.md, transcript.md, sources-index.md and attachments/INDEX.md plus outputs/INDEX.md even when empty. If canonical docs are unavailable, disclose that limit and leave unknown fields null/UNKNOWN/UNVERIFIED rather than inventing the schema's details.

Copy raw files only when accessible, explicitly authorized and minimally necessary; no automatic external upload. Compute SHA-256/byte sizes only from actual bytes. Provide a real downloadable ZIP only after creating and checking it. Without file/ZIP capability, provide copyable text sections for manifest/report/transcript and all indexes, disclose omitted files/features and manual save/pack steps, and never give a nonexistent download link. A feedback export does not verify legal sources, user decisions, model obedience or DOCX quality.

## Stage provenance and incomplete input

At the start or resumption of a work stage, when switching Skills, or before reusing old work materials, record the active Skill file and source path, the verifiable version/commit/ref (if available), and whether its complete contents were actually read in this turn. Distinguish a prior read from a current read; never claim to have read an unread version. Reacquire and fully read the applicable Skill for a new or resumed stage before formal work. If a version or source cannot be checked, mark it **UNVERIFIED** and explicitly request the source needed to verify it; do not invent a commit or rely on model memory. A readable supplied Skill with an unknown ref remains version-UNVERIFIED, not falsely verified.

When switching Skills, fully read the new Skill before any formal or provisional work in that stage. If it cannot be obtained and fully read, stop at obtaining/pasting/uploading that Skill. Earlier materials, confirmed policy, urgency, or a request to draft first do not bypass the START-HERE read gate.

If an instruction or proposed legal text is ambiguous, truncated, or missing words that could change legal effect, identify the exact incomplete fragment and ask one necessary clarification question before acting on it. Never silently supply a legally substantive completion, including a clause ending in 「由」. Continue only independent work whose meaning does not depend on the missing text. Pure formatting or an obvious typo with no effect on legal meaning may follow existing editorial rules; never use “technical correction” to hide a change in meaning or alter a faithful quotation.

## Intake and source control

1. Identify the intended instrument, provisions, policy direction, scope, audience, and requested deliverables.
2. Obtain the authoritative current text and verify its version and relevant effective dates. Never recreate current wording from memory. If it is unavailable, request it or clearly label any working text as unverified and do not present a definitive comparison.
3. Before drafting or preparing a comparison table, identify the precise provision level and location affected: **條 → 項 → 款 → 目**. Do not substitute vague descriptions such as 「一段」、「一項文字」, or 「增列內容」 for an identifiable legal structure. Within an article, separate paragraphs are 項 in order (第一項、第二項、第三項, etc.), whether or not the text labels them explicitly; for example, adding a third paragraph after two existing paragraphs is 「增訂第三項」. Recognize 款 as typically numbered 一、二、三…… and 目 as （一）、（二）、（三）……; do not call a 款 an 項 or a 目 a 款.
4. Separate confirmed policy from drafting choices. Ask the user only about ambiguity that would change substantive institutional content, including rights, powers, duties, procedures, qualifications, timing, or legal effect. Resolve purely legal-language, sentence-structure, formatting, and other editorial choices consistently without interrupting the user when they do not alter institutional meaning. Identifying the correct article, paragraph, subparagraph, or item is legal drafting precision, not a policy decision.
5. Check adjacent provisions, definitions, references, institutional names, hierarchy, and consequential rules. Flag dependencies that require a decision or additional amendment, including cross-references to any article, paragraph, subparagraph, or item whose numbering or content changes. Carry forward every article, paragraph, subparagraph, or item identified in earlier review as potentially affected. During drafting, recheck each one and record exactly one disposition:
   - **MODIFY** — rechecked and confirmed to require amendment; include it in the draft.
   - **NO_CHANGE** — rechecked and confirmed not to require amendment; state the specific reason for leaving it unchanged.
   - **UNRESOLVED** — rechecked and found to have a consequential link, but necessary policy, procedure, or other matter remains undecided, so it cannot safely be drafted yet; do not supply the missing policy yourself.

   Do not let a previously identified related provision silently disappear when drafting begins. If an item has not been rechecked, do not imply that the consequential review is complete. Tracking these dispositions is a drafting and review completeness requirement, not a policy decision.

## Policy status and scoped adoption

Use the reform record's decision/source IDs and preserve their provenance and old-to-new provision mappings through cross-instrument migration or renumbering. If a supplied record lacks scope, confirmation evidence, or source/version locations, identify the gap rather than inventing it. Keep proposal text separate from verified effective current law.

Distinguish **CONFIRMED**, **DIRECTION**, **OPEN**, **DEFERRED**, **SUPERSEDED**, and **ASSISTANT_PROPOSAL** with the same meanings used in reform records: explicitly decided, preferred direction, undecided, postponed, replaced, and AI-only suggestion respectively. Only **CONFIRMED** policy within its recorded scope may enter a clean formal draft. Other statuses may be discussed in clearly labeled, separate working candidates, never presented as agreed policy. 「比較傾向 C」 alone is DIRECTION; an unaccepted AI committee composition remains ASSISTANT_PROPOSAL. 「加上去」 or 「照這個」 requires a traceable, clearly presented specific option, applicable scope, and policy consequences; clarify an unclear referent rather than confirming everything around it.

Confirmation for specified instruments or offices does not automatically cover later-added sources or institutions. Separate the confirmed scope from new matters requiring confirmation; if new sources change the premises, ask again before applying the affected policy. Preserve confirmed decisions for unaffected portions.

Changes to the legal subject, regulated persons, powers, legal effects, periods, mandatory procedures, or exceptions are a **possible substantive change**, however few words are changed. Explain the possible effect and obtain user confirmation before adopting the change, unless existing explicit confirmation covers that exact change. Changing 「該會議」 to 「其出席之會議」 can change scope; do not classify it as mere editing. Pure legal formatting follows existing rules, with the current-text column and quotations remaining faithful to the source.

## Google Docs template proposal production

Use this section after verifying the sources and confirmed policy for the requested instrument. Every write, including row and style changes, follows the Google Docs workflow above. A template copy is a working draft, never authoritative current law or evidence of adoption, and template formatting supplies neither verified law nor confirmed policy. Keep one instrument per formal proposal. Do not invent the proposer, proposal reasons, dates or decisions to replace a placeholder: ask for what is missing, and leave that unit unfinished outside a purportedly complete clean proposal.

### Copy the template

- Accept a template URL or authorized resource only from the user in the current case. If the template is missing, ask for it; never invent one. Never hardcode private template IDs, URLs or contents into this public repository or Release ZIP.
- Continue an existing working document in place; copy a template only when the user wants a new template-based proposal.
- Before copying, confirm read/copy permission and that the tools can copy natively, read, edit locally and write conditionally. If any of these is unsupported or denied, stop and report.
- Copy only the designated template, after authorization, and keep the template read-only. Record the copy's document ID, tab IDs and current revision, and verify that the editable destination differs from the template before any write. Do not assume tab IDs, indices or permissions survive copying.
- If the copy result is ambiguous, reconcile the returned resource or an authorized listing before retrying; if identity stays unclear, stop rather than create duplicates. Resume the verified working copy on later turns instead of copying again.

### Fill and extend

1. **Inventory.** Read the actual first-page fields, page break, comparison heading, table headers, data rows and placeholder or sample text. Map each provision's source/version, confirmation basis, destination cell, before/after text and expected underline. Do not assume fixed placeholder names or indices, or that every blank cell is a placeholder. If the template has unexpected content, clarify only the affected target.
2. **Fill.** Replace only identified placeholders and remove leftover samples within the authorized scope. Fill 案由／說明／提案人, including every 說明 item, with supplied or confirmed material. Each provision is one logical data row under 修正條文｜現行條文｜說明; insert native rows when there are more than two provisions, and read them back before calculating cell ranges. Long or uneven cells stay in their own row: never truncate, split or duplicate legal text to fit a page.
3. **Write in batches.** Provisions confirmed together may share one atomic batch, ordered from the last cell to the first so that earlier indices stay valid, followed by one readback. Google Docs API indices are UTF-16 code units; recalculate them from the latest read after any text or row change, never from string-length guesses or cached values.
4. **Set styles on new ranges.** Inserted paragraphs and rows inherit the style at the insertion point (underline, indents, `pageBreakBefore`); set and read back these on every new range. After creating a document by HTML import, set A4, font, line spacing, hanging indents and page breaks natively, because a tested Drive import produced US Letter pages and lost the rest.
5. **Resume safely.** Advance a case-local checkpoint only after readback: document/tab, revision, completed provisions and remaining work. After an interruption, reread and reconcile it, including uncertain prior writes, before continuing; do not duplicate rows or create another copy.

Build tables and indentation only with native structure and styles, never with Markdown, images, spaces, U+3000 or Tabs. When replacing indentation spaces that AI inserted earlier, verify the exact target and keep authentic source whitespace.

### Underline changed text

Apply [Comparison table markup](#comparison-table-markup) as native text styles.

- Compare the verified current wording with the confirmed wording, then map only the changed characters to ranges in the latest read. A 「七」→「五」 change must not also underline 「日前」.
- When an underlined span ends a paragraph, Google Docs also underlines the trailing newline; clear that newline in the same batch.
- Read back effective underline runs, including inherited styles. If the style spread, record the defect and correct only the affected AI-managed spans in a new conditional write; do not call the first attempt PASS or clear collaborators' formatting wholesale.
- If exact styling is unsupported, report it as incomplete; never change legal wording to disguise it.

### Layout

These are the accepted template's settings, not DOCX defaults. Set them natively, only within the authorized scope, and read back the effective values. They never justify changing legal text or human edits.

| Element | Setting |
| --- | --- |
| Page | A4 portrait |
| Font | `DFKai-SB` (標楷體) on all text, including inserted rows and paragraphs |
| First-page title 「學生議會關係文書」 | 24 pt |
| 案由／說明／提案人 | 14 pt; long text flows across pages without shrinking |
| Comparison title 「〔法規名稱〕修正草案對照表」 | 20 pt, with a native page break after all proposal text (not necessarily page two) |
| Comparison table | header and body 12 pt; three equal fixed columns of 139.5 pt each |

**Indents.** Set native `indentFirstLine` and `indentStart`, shown here as first line / continuation lines:

| Paragraph | Characters | Points |
| --- | --- | --- |
| 提案「說明」各點（14 pt） | 0 / 1 | 0 / 14 |
| 第一項（條號所在段落） | 0 / 1 | 0 / 12 |
| 第二項及後續無編號項 | 2 / 1 | 24 / 12 |
| 款 | 1 / 2 | 12 / 24 |
| 目 | 2 / 3 | 24 / 36 |
| 說明欄分點（一、二、…） | 0 / 1 | 0 / 12 |
| 沒有分點的說明欄 | 0 / 0 | 0 / 0 |

- The 14 pt 說明 items hang one character from the template's own `indentFirstLine`. Add that base to both values, even if the template stores a wider hang: items stored as 42 / 70 pt become 42 / 56 pt.
- The other rows apply to 12 pt table cells. Resolve each paragraph's real level first (條 → 項 → 款 → 目, see Intake step 3) and use the same levels in 修正條文 and 現行條文. A physical line wrap does not create a new 項, and 款 and 目 are separate paragraphs but not 項; keep the source's paragraph boundaries.

**Table pages.** After the rows are filled, repeat the header row on every page with `pinTableHeaderRows` (`pinnedHeaderRowsCount: 1`). Let every row, short or long, continue onto the next page: leave `preventOverflow` off, and set it to `false` with `updateTableRowStyle` on any row that has it on. Keeping a row whole can leave a large blank area at the page bottom, and some provisions are longer than a page. `keepLinesTogether=true` on a short 項／款／目 may prevent an isolated first line; use it only where it leaves no large blank area. Never fix pagination by truncating text, forcing page breaks everywhere, fixing heights or shrinking the font. If the tool rejects a setting, keep the table as it is and report the limit. None of this blocks delivery.

**Long titles.** If the 20 pt title does not fit on one line, keep the full instrument name and font size, and make it break before 「修正草案對照表」 by setting the centered paragraph's native `indentStart`, `indentFirstLine` and `indentEnd` to one value: (page width − side margins − first-line characters × 20 pt − 10 pt) ÷ 2. If the name alone is too long, break inside it at a word boundary that leaves the first line at least as long as the rest. Do not abbreviate the name, shrink the font or insert a line-break character.

**Punctuation at line breaks.** Google Docs does not end a line with 「（」, so 「（含）」 may move to the next line as a unit and leave a gap. It also lets 「，」, 「；」 and 「：」 start a line. Accept both; no tested font, document language or alignment changes them. Never insert U+000B, U+200B, spaces or other characters into legal text to change a break: they stay in copied or exported text and can look like a new 項. Only if the user asks to fix a specific line, set that paragraph's native `indentEnd` to one character width (12 or 14 pt) and check the page again, because later edits move the breaks.

**Font and PDF.** Google Docs does not supply 標楷體. A browser on a computer that has it displays and prints it correctly, but Google's own PDF export substitutes MS-PGothic and halves the width of 「（）」, which also changes line breaks. Do not deliver, or judge layout from, a Google PDF export of a `DFKai-SB` document. Tell the user to open the document in a browser on such a computer, press Ctrl+P, choose 「另存為 PDF」 as the destination and check that the preview shows 標楷體. 「Microsoft Print to PDF」 turns the text into unselectable outlines. Copy legal text from the document, not from the printed PDF, whose text can contain invisible characters. If no such computer is available, offer `Iansui` (芫荽), a kai-style font that Google Docs supplies and exports correctly, and switch only with the user's agreement.

### Verify and deliver

1. Read all produced tabs and compare each row's three cells with its sources, final wording and reason. Check for placeholder/sample residue and for omitted, duplicated or misplaced text, and read back every layout value above. Leave missing fields and failed checks unfinished; do not present the proposal as complete.
2. A font-name readback does not prove rendering. If a browser tool runs on a computer that has 標楷體, check every page on the document's read-only `/preview` page, which matched the printed PDF line by line in testing. Otherwise rendering stays NOT TESTED until the user's printed PDF confirms it.
3. Request user visual acceptance of the actual copy: pagination, long rows, clipping, repeated headers and font display. Earlier acceptance of the template does not verify a new copy, model or platform.
4. Report operations, text/style readback, rendering, user visual acceptance and cross-platform fonts separately, with their scope. No API run means **GOOGLE DOCS LIVE OPERATIONS: NOT TESTED**; no actual visual review means **VISUAL QA: NOT TESTED**.

Optional details: [Google Docs workflow](../../docs/google-docs-workflow.md) and [template acceptance](../../docs/acceptance/google-docs-template.md). The rules here remain usable from the five-file ZIP.

## Drafting deliverables

For a complete amendment proposal, the default structure is:

1. **案由**
2. **修正總說明**
3. **修正條文對照表**
4. **必要配套或附帶說明**

Adjust this structure when the user or applicable formal procedure requires another format. Prepare only the deliverables requested or needed for the proposal. Depending on scope, include:

- **修正條文草案** for amendments to existing provisions.
- **制定條文草案** for new provisions or an entirely new instrument.
- **刪除條文** where repeal is intended, with consequential numbering and references checked.
- **案由** that identifies the proposed action and instrument concisely.
- **修正總說明** explaining the overall purpose and structure of the proposal.
- **修正條文對照表**, using exactly these columns and order: **修正條文｜現行條文｜說明**. The 說明欄 ordinarily serves as that article's 逐條修正理由. Do not create a separate, duplicative 逐條修正理由 section unless the user or applicable formal procedure requires one.
- **正式提案 Email 草稿** with an appropriate subject, recipient placeholder if unknown, concise submission text, and attachments or enclosures as applicable. It remains a draft for the user to send.

- **DOCX**, only when the user explicitly chooses it. Use actual editable Word text, native Word tables and genuine underline formatting; never convert provisions or tables into images. Follow a supplied formal or institutional template's fonts and layout. Otherwise use **標楷體**, then **全字庫正楷體**, then a fallback font that displays Traditional Chinese correctly, and report any fallback. Verify the actual font family name with system font tools or font metadata. When generating DOCX through OOXML, `python-docx` or similar tools, set the East Asian font property (`w:eastAsia`) as well as the Western one, or Word may substitute another font. State whether a font was only **specified** or was **verified** in rendering, and never claim a font the environment does not have. When rendering is available, check the Chinese font, bold, underline and table text, and that fonts caused no unwanted page breaks, overflow or clipping. Font selection is formatting, not a policy decision. Do not add or copy font files into the repository or this Skill package; point users to official download sources. When useful, provide an annotated working version and a separate clean formal proposal containing only confirmed choices. If the environment cannot create DOCX, provide complete, structured formal content, say clearly that DOCX could not be created, and never claim that it was.

### Proposal separation across instruments

Each formal proposal must target **one legal instrument or regulation**. When one policy package requires amendments, enactments or repeals across several instruments:

- Prepare a **separate formal proposal** for each instrument, with its own 案由, 修正／制定／廢止總說明 as applicable, comparison table or repeal materials and required attachments, even when the policy purpose is shared or the proposals move together.
- When file generation is available, output each proposal as a **separate file** by default. If that would materially increase generation cost, token use or operational burden, ask whether the user prefers one consolidated working file; do not choose consolidation without the user's agreement.
- A consolidated file may contain several proposals, but each must remain structurally complete and clearly separated. Never merge instruments into one 案由, one comparison table or one proposal, even if a template or procedure permits joint submission.
- Related proposals may cross-reference one another; this does not merge their legal or procedural identity.

The comparison table's **現行條文** column must faithfully preserve the verified source's wording, punctuation, and the substantive text and structure of its 項、款、目. Do not correct typos, change punctuation, standardize terminology, modernize wording or rewrite sentences. Normalizing the article number and joining it with the first paragraph, as specified below, is layout only; it does not authorize merging or changing any later 項、款、目, and a source website's display or HTML blocks do not define the formal layout.

### 法規段落與 Word 縮排

正式法規文件及修正條文對照表預設採 **A4 直式（portrait）**。不得僅因條文過長、三欄內容長度差異或減少頁數而自行改為橫式（landscape）；應依既有長表格分頁規則處理。使用者明確指定其他方向，或已提供具權威性的正式文件範本另有要求時，以使用者要求或該正式範本為準。

「項」通常沒有編號符號，段落界線與縮排本身就是法規結構資訊。不得因重新排版而合併不同項，或使其看起來像同一段。有機關／正式範本時，優先沿用其條、項、款、目縮排及字級、行距、段前段後格式。無範本時，使用一致、可讀且不破壞法規層級的格式，不預設固定字級；行距與段落間距依下列規則，縮排採以下預設：

C = 該段落實際正文所使用的中文字型與字級之一個全形中文字寬（約 1 em）的版面基準。以下僅為無正式範本時的 fallback，不得凌駕使用者提供的正式範本：

- 無正式範本另有規定時，法規正文及修正條文對照表中的條文段落，段前與段後間距均設為 0 pt，行距設為 single／1.0；不得預設 1.5 倍行距或用空白行製造段落距離。此處 0 pt 指 paragraph spacing before／after，不等於強制單行距；但本 fallback 的行距為 single／1.0。正式範本優先。表格儲存格內的條文段落也適用此規則。
- 無正式範本另有規定時，正式法規條號使用中文數字，條號文字內不得插入空白；例如「第一條」、「第二十三條」、「第一百八十四條」、「第一千零五十二條」。不得用字元間距模擬排版。
- 正式條文中的「條號＋第一項正文」置於同一 Word paragraph，預設為「第一百八十四條　第一項正文……」；條號與第一項正文之間使用一個全形空白 U+3000，不得以冒號、Tab 或多個空白代替。此規則適用於修正條文欄、現行條文欄及一般正式條文正文。條號＋第一項基本左縮排 C、首行使用凸排 C，因此段落首行起始位置為 0、自動換行後為 C。第二項及其後各項仍各自使用獨立 paragraph，基本左縮排 C、首行再增加 C，因此首行 2C、續行 C。
- 款的基本左縮排為 2C、首行凸排 C，因此首行 C、續行 2C；目的基本左縮排為 3C、首行凸排 C，因此首行 2C、續行 3C。款、目各自使用獨立 paragraph，階層與編號須清楚可辨識。修正條文對照表儲存格內也保留同樣的條、項、款、目結構，除非正式範本另有規定。表格內以儲存格內容區左界為縮排原點；C 仍為正文的一字寬，不把儲存格內距算入 C。
- 提案「說明」的各點（一、二、…）各自使用獨立 paragraph，相對於該段左側基準首行 0、續行 C，即凸排一字。對照表說明欄有分點時相同；沒有分點時不縮排。C 依各該段落的字級計算。
- 對照表標題一行放不下時，保留完整法規名稱與字級，並在「修正草案對照表」之前換行：置中段落的左、右縮排各設為（版面可用寬度 − 第一行字數 × 標題字級 − 10 pt）÷ 2，首行縮排為 0。名稱本身超過一行時，在詞語交界處換行，第一行不短於其餘各行。不得縮寫名稱、縮小字級或插入換行字元。
- 無正式範本另有規定時，Word 原生修正條文對照表的可見格線使用黑色（`#000000`）；OOXML 應明確指定 `w:color="000000"`，不得依賴 theme color 或應用程式預設灰色。正式範本優先。
- 優先使用 Word／OOXML 原生 paragraph indentation。環境支援時可用 character-based indentation；若工具只能使用 points／twips，依有效字級換算近似一個 em，並以實際渲染結果驗證。不得同時疊加互相衝突的 hanging、first-line、character 或 twips 設定；應確認 paragraph style 的繼承縮排與最終有效格式。
- 不得堆疊全形空白、半形空白或 Tab 字元模擬整個段落縮排，也不得用空白行、額外空白字元或 Tab 取代段落間距控制。C 是版面基準，不是插入方塊或空白字元的指令。
- 現行條文欄與直接引文的法規正文文字、標點及項、款、目內容須忠實保留原文；條號轉為正式文件所需的中文數字格式，以及條號和第一項間單一 U+3000，依前述排版規則處理。來源網站的 UI 顯示（例如「第 184 條」）或 HTML 將條號與第一項分成不同區塊，不代表正式 Word 文件也應照其形式呈現。不得因此合併第二項、款、目或其他具有法律結構意義的段落。除此明定的條號格式及分隔外，原文沒有空白、Tab 或其他字元時，不得僅為排版自行新增；優先以 paragraph formatting、tab stop、表格配置或其他不改變原文字元的方法處理。若工具無法同時維持指定版面與正文原文完整性，保留正文原文並揭露版面限制。
- 新擬文字可依正式範本或預設法制格式安排必要的條號與正文間隔；這不等於用大量空白模擬段落縮排。

DOCX QA 若環境支援，核對條文段落 paragraph spacing before／after 為 0 pt、fallback line spacing 為 single／1.0；渲染後檢查不同項仍可區分、首行與續行縮排正確、款目階層未消失、說明各點凸排一字、長標題換行位置正確、表格內格式正常、換頁未破壞法規結構，以及新設縮排未以新增前置空白字元假裝實現。同時核對 underline、bold、East Asian font 與既有字型規則；若無法渲染，明確說明版面尚未驗證。既有原文含有的空白不得僅為 QA 而刪改。

### 長表格分頁與文件品質驗證

- 每一條文的「修正條文｜現行條文｜說明」必須保留同一邏輯列與可追溯的來源版本／條次對應。長列跨頁不能省略、截斷、重複正文或把相鄰條文移入錯誤欄位；不得為了好看而刪字、合併不同項或改寫引文。
- 以 Word 原生標題列重複欄名（OOXML `w:tblHeader`），長列允許跨頁分割。不得對整張表套用 `w:cantSplit`、連鎖 `keepNext`／整段 `keepLines` 或固定 `exact` 列高，造成長文截斷、大片空白或無法合理換頁。短列若可容於一頁可適度保持完整；超過一頁的列不得強制不分割。檢查 style 繼承與最終有效屬性，不只直接格式。
- 固定且可讀的三欄欄寬、頂端對齊與可見格線應保持續頁欄位關係。重複的是標題列而非條文正文；長短差異造成的空白欄不代表內容遺失，不得塞入別條或重複原文補滿。若需人工續列，標明非正文續頁資訊，保留逐段來源映射並核對三欄重組後全文，不能任意切斷法律結構。
- 對照表來源、最終修正文字與逐條說明逐列比對；保留條→項→款→目獨立段落及既有縮排、中文標點、唯一 U+3000、原文保真、空白／未變動文字不加底線規則。格式調整不是實質修正，可能變更法意時依既有確認流程，不默認「技術修正」。
- 生成後從 DOCX 實際位元組提取各列／欄／段落文字與來源核對，檢查多條連續長文、兩側長度不等及長說明；確認無截斷、重複、錯位、版本混用及誤加底線。此結構／文字檢查不證明 Word 分頁、字型替代或視覺品質。
- 可渲染時實際逐頁檢查重複標題、跨頁接續、欄位、空白頁、clipping／overflow、段落階層及底線，核對中文字型實際套用與 fallback；記錄 DOCX/PDF 身分、renderer／版本、頁數、字型與檢查範圍。只有指定 East Asian font 不等於渲染已用該字型，不由單一平台推論跨平台一致。
- 分開回報 DOCX generation、OOXML／source fidelity、rendering、visual QA、font QA 與真人模型行為。沒有實際渲染／看圖則寫 **VISUAL QA: NOT TESTED**；局部檢查如實列 PARTIAL 與未驗項目，不能拿靜態規則或 CI PASS 冒充版面驗證。可在 Skill Feedback Package 的 outputs verification／limitations 附上同一份驗證紀錄。

可重建的虛構案例與開發者驗證方式見 [DOCX quality regression](../../docs/regression/v0.1.4-docx-quality.md)。這些是 reference fixtures，不是有效法規、真人模型測試或正式文件引擎；Release ZIP 未含 docs 時，以上規則仍可獨立使用。

## Comparison table markup

These rules apply to both Google Docs and DOCX. Use native underline formatting, not underscore characters or markup symbols:

- Deleted wording: underline it in **現行條文**.
- Added wording: underline it in **修正條文**.
- Replaced wording: underline the old wording in **現行條文** and the replacement in **修正條文**.
- Unchanged wording: do not underline it.
- Diff underlining must not cover whitespace characters in either comparison column, especially the single U+3000 between the article number and first-paragraph text. Split runs or otherwise apply formatting to changed text only; do not underline a whole run that also contains whitespace. “Entirely new provision, fully underlined” means all added textual content, excluding structural whitespace; retain the required U+3000 without underlining it.
- Entirely new provision:
  - 修正條文欄：新增條文的文字內容加底線，不包含結構性空白字元。
  - 現行條文欄：填「（本條新增）」；「（本條新增）」本身不加底線。無正式範本另有規定時，在儲存格內靠左排列，不得置中。
  - 說明欄：填具體增訂理由。
- When wording is moved or copied **from another instrument into the target instrument**, judge the 現行條文欄 only against the verified current text of the **target instrument**. If the target instrument does not already contain that provision at the corresponding location, it is an entirely new provision in the target instrument: 現行條文欄 must be 「（本條新增）」, not 「○○法第 X 條」 or the source instrument's text. Record the source instrument, original article number, and migration relationship in the 說明欄 or a working-version source map. Source text may be reproduced separately for traceability, but it must not be presented as the target instrument's 現行條文.
- Entirely deleted provision:
  - 修正條文欄：填「（刪除）」；「（刪除）」本身不加底線。
  - 現行條文欄：原條文全文加底線。
  - 說明欄：填具體刪除理由。
- Renumbering alone, where the substance is unchanged: show the appropriate provision locations, explain the renumbering in 說明, and underline only the numeral characters that changed. 「第」, 「條」, unchanged numeral characters and the unchanged body stay un-underlined. For example, 「第一條」→「第五條」 underlines only 「一」 in 現行條文 and only 「五」 in 修正條文; 「第十條」→「第十一條」 underlines only the added 「一」 in 修正條文. Apply the same rule to 款 and 目 numbers and to cross-references, without underlining 「、」 or 「（）」.

If adding or deleting a 項, 款, or 目 changes later numbering, distinguish pure sequential renumbering from substantive textual change. Mark differences by actual text additions and deletions: do not mark otherwise unchanged text as substantively amended merely because a preceding paragraph, subparagraph, or item caused its number to shift. Check and update cross-references to affected locations where necessary, and identify consequential reference amendments separately.

Before delivery, compare each table row against the verified source and final draft. Confirm that each underlined span corresponds to a real addition, deletion, or replacement and that no unchanged text is underlined.

## Reasons and language

In the 說明欄 and any required reasons, identify the exact affected location using its legal structure, such as 「修正第三條第二項」、「增訂第三條第三項」、「修正第十條第一項第二款」, or 「增訂第十條第一項第二款第三目」. Avoid imprecise descriptions such as 「修正本條部分文字」 when the affected level can be identified. Explain each amendment in concrete terms:

**現行規定／現況 → 存在的問題 → 本次如何修改 → 修改後的制度效果**

Ground each link in the supplied facts and source text. Avoid generic reasons such as 「為使規範更加明確，爰予修正。」、「為符實際需要，爰予修正。」、「為臻周延，爰予修正。」 and 「酌作文字修正。」 unless the reason truly is that narrow and the specific clarification or editorial change is identified. Do not invent a problem or effect to fill out the pattern.

Convert the user's conversational explanation into clear, formal, consistent legal language while preserving the user's substantive choice. Use defined terms consistently; distinguish authority, duty, discretion, procedure, legal effect, and timing. Do not add a common institutional mechanism merely because it is customary. Flag unresolved choices instead of hiding them in legal wording.

中文法規、修正條文、修正說明、案由、正式提案文字及其他正式中文法制文件，原則上使用逗號、句號、分號、冒號、全形括號及中文引號等全形中文標點。本規則適用於新擬文字；現行條文欄及直接引文應忠實保留原文，不得僅為統一標點而改寫。正式中文法制文字不得無必要混用半形標點。技術識別字、網址、檔名、版本號、程式碼、Git 指令、Skill 名稱等確有必要時，得使用半形符號。虛構測試文件的展示編號使用全形數字，例如「測試０１」。不得為統一標點或數字而機械式改寫整份文件。本規則屬文件格式與法制作業要求，不是制度或政策決定。

## Final consistency review

Check article, paragraph, subparagraph, and item numbering; amendments and repeals; cross-references to affected locations; instrument and body names; defined terms; titles; authority; procedural steps; legal effects; effective dates; and any transitional or consequential amendments. Distinguish pure sequential renumbering from substantive change. Before completing the formal draft, perform a coverage check: compare the full list of related provisions identified in earlier review against the recorded **MODIFY**, **NO_CHANGE**, and **UNRESOLVED** dispositions, one by one, and confirm that none is missing. Include unresolved items and the reasons for no-change dispositions in the review record; do not imply complete coverage for any item not rechecked. Identify residual issues plainly. Ensure the reasons match the final text and that the clean proposal contains no drafting notes, alternatives, AI proposals, or unconfirmed defaults.

## Formal procedure boundary

AI may analyze, draft provisions and proposal materials, and generate an email draft; it may create or edit Google Docs and create DOCX only when the execution environment supports the respective safe operations. It must not send the email, formally submit or sign the proposal, promulgate a rule, appoint or remove anyone, resign, adjudicate, or claim that a proposal was formally submitted or passed, or that a rule was promulgated or effective.

For current-law compliance analysis, use `regulation-review`. For a long-running charter, organizational-rule, or multi-system redesign with unresolved decisions and dependencies, use `large-scale-reform` to track choices and dependencies; draft a coherent portion once its policy choices are sufficiently clear, even if other portions remain open or deferred.
