---
name: regulation-review
description: Review existing student association or student self-governance rules, procedures, institutional arrangements, or conduct for compliance and legal or procedural issues. Use when the task is to assess what current rules require or whether an action or arrangement complies, conflicts, exceeds authority, or lacks sufficient basis. Do not use as the primary workflow for managing a whole-instrument reform or producing a complete formal amendment proposal.
---

# Regulation Review

Review the supplied rules and facts; do not make institutional or policy choices for the user. State the scope of the review, identify gaps, and tie every material conclusion to an identifiable source.

## Document workflow

Google Docs is the preferred document mode. Word (editing a document the user has open in Word) and DOCX (generating a file) are separate modes, used only when the user explicitly chooses them; never switch modes automatically. Every mode keeps this Skill's read gates, legal-source fidelity, policy confirmation, scope, decision statuses and formal-procedure boundaries. Editing a document never confirms policy, makes a proposal effective or authorizes another Skill's work.

1. **Check actual capability.** Before document work, check which tools can create, read and edit documents in the chosen mode, whether you have document-specific edit permission, and whether writes can be conditional. Do not infer support from a model name, a URL, a generic browser or Drive upload tool, or read access alone, and do not probe permission with destructive writes. Mark anything you cannot confirm UNVERIFIED. Verify a supplied document's identity and read its contents, relevant tabs and revision before planning changes. A working proposal is not automatically authoritative current law.
2. **Choose the destination.** Prefer editing the supplied existing document in place, within the user's authorized scope; do not regenerate or replace the whole document by default. Create a document only when none exists and the request authorizes it, then read it back. If creation, reading or writing fails, permission is missing, or a version conflict cannot be resolved safely, stop the affected operations and preserve the current document state. Report the failure reason, verified completed changes, unfinished work and any uncertain result. Do not create a substitute document in any mode, or overwrite another document, without explicit user authorization. A failure in one mode, such as a Google Docs error, does not authorize a change of document mode. Never request credentials in chat.
3. **Write incrementally.** Once a provision or paragraph is confirmed within its scope, write that unit promptly, without waiting for the whole document. Existing explicit confirmation suffices; do not ask again just to write it. Keep unconfirmed alternatives and working notes out of clean confirmed text. Record the document and tab, provision, source/version, confirmation basis, last observed revision and intended change. Resolve ambiguous targets before writing, and never use a global replacement for repeated wording.
4. **Protect concurrent edits.** Immediately before each write, reread the current target and its surroundings, compare with the recorded baseline, and recalculate ranges with the tool's indexing rules. In Google Docs, write with an atomic revision precondition: API `writeControl.requiredRevisionId` from the fresh read, or a documented equivalent that rejects changed state. `targetRevisionId` permits merging and does not reject stale writes. If Google Docs exposes no equivalent conditional write, stop automatic writes and report the missing protection. Word has no such precondition; follow `modes/word.md` in `amendment-drafting`. Never invent tool arguments or assume a reread alone closes the read/write race. Preserve human edits; a document edit is not confirmation of changed policy. On conflict, reread and compare, keep unaffected confirmations, and ask only about overlapping changes. Never force overwrite, silently rebase a changed policy or retry the stale request.
5. **Read back and stop on uncertainty.** After each write, read the actual document again and compare the target and its surroundings with the intended change and preserved source text. Report only verified changes as written. If a request times out or its result is ambiguous, read before any retry, to avoid duplicate text or documents. If readback fails or differs, report the last verified revision, the attempted change and the uncertainty, and stop potentially destructive writes until the current state and a safe next change are verified. Do not blindly undo, or restore an old whole document over collaborators' work.
6. **Keep two modes consistent.** When producing DOCX alongside a live document, record the verified revision or read time it was made from, or mark it UNVERIFIED and say that consistency cannot be established, and check the DOCX text against that snapshot. DOCX is a snapshot, not synchronization; never import it back over newer changes in the live document. Every mode preserves legal paragraphs, source wording and comparison column order, with native editable text, tables and underline where supported. Disclose unsupported layout instead of changing legal text or claiming that two modes look the same.
7. **Report evidence separately.** For the mode actually used, distinguish capability/permission, creation, read, edit, conflict handling, readback/source fidelity, file generation and visual/font QA. In Google Docs mode without actual operations, report **GOOGLE DOCS LIVE OPERATIONS: NOT TESTED**. Static checks, fictional scenarios and model self-assessment never establish success. Optional examples: [Google Docs workflow](../../docs/google-docs-workflow.md). These rules also work without the docs folder, for example from the Release ZIP.

### Formal proposals and document layout

This Skill may write its own working documents under the rules above. It does not copy or fill a proposal template, prepare an amendment comparison table or set their layout: fully read `amendment-drafting` and its file for the chosen document mode first, then follow them. If the user supplies a template before that switch, keep it read-only, and never put its ID, URL or contents into a public repository.

For text this Skill writes into Google Docs:

- Use native paragraphs, lists and tables, not Markdown, images, spaces or Tabs. Keep the font and styles the document already uses.
- Use full-width Chinese punctuation in new Chinese prose. Quote legal sources exactly, including their numbers and punctuation.
- Inserted text inherits the style at the insertion point. Set and read back underline, indents and page breaks on every new range.
- Never insert invisible characters such as U+000B or U+200B to change a line break.
- If the document uses `DFKai-SB` (標楷體), tell the user to make the PDF by printing from a browser on a computer that has the font and choosing 「另存為 PDF」, because Google's own PDF export substitutes another font.

## Skill Feedback Package

Recognize: 「請產生完整 Skill 回報包，包含可取得的完整對話紀錄。」 Follow the single [feedback-package contract](../../docs/feedback-package.md) when accessible. This is retrospective archiving, not a new legal-work stage: do not block it with the Skill-switch read gate or use it to perform unread-Skill work. Existing policy statuses, scope, source fidelity and formal-work read gates still apply.

Even with only the Release ZIP and no docs, export only actually available user-visible user/assistant turns in order, preserving verbatim text and separating summaries/redactions. Never reconstruct lost dialogue, hidden prompts/private reasoning, unavailable tools or attachments. Record platform product/surface separately from model segments (E1/E2), actual stage-specific Skill paths/reads/versions (unknown: UNVERIFIED), D/I/SRC references, attachments/outputs and evidence anchors; distinguish OBSERVED, SELF_REPORTED and UNVERIFIED. Use transcript_completeness COMPLETE only for a declared, checked user-visible scope without gaps/redactions; known missing/truncated/summarized/redacted content is PARTIAL, unknown coverage UNVERIFIED. Disclose endpoints, evidence, omissions and verification limits; never turn static checks or self-assessment into model/quality PASS.

Reuse a recorded 8-character conversation ID (canonical platform code + six lowercase letters/digits); if platform/surface or its canonical code cannot be checked use UU and disclose the uncertainty, not a guess from model name. Keep model/Skill changes segmented; when ID persistence is unavailable disclose it and let the user supply an existing ID. Use report_<conversation-id>_<YYMMDD>_<4-character-alphanumeric-suffix>.zip, checking collisions; use a reliable or explicitly supplied date, never invent a timestamp or claim secure randomness without a tool call. Produce manifest.json (schema_version, conversation_id/report_id/generated_at, platform/model_segments/skill_reads, transcript coverage, sources, attachments/outputs, limitations/redactions, actual file index), report.md, transcript.md, sources-index.md and attachments/INDEX.md plus outputs/INDEX.md even when empty. If canonical docs are unavailable, disclose that limit and leave unknown fields null/UNKNOWN/UNVERIFIED rather than inventing the schema's details.

Copy raw files only when accessible, explicitly authorized and minimally necessary; no automatic external upload. Compute SHA-256/byte sizes only from actual bytes. Provide a real downloadable ZIP only after creating and checking it. Without file/ZIP capability, provide copyable text sections for manifest/report/transcript and all indexes, disclose omitted files/features and manual save/pack steps, and never give a nonexistent download link. A feedback export does not verify legal sources, user decisions, model obedience or DOCX quality.

## Stage provenance and incomplete input

Begin each substantive reply with a short summary in plain language that a student can follow: the answer or what was done, what is still undecided, what needs the user's attention, and the next question, if any. Keep record IDs, status labels and tool details out of it. Put provenance, registers, tables and verification records after the summary.

At the start or resumption of a work stage, when switching Skills, or before reusing old work materials, record the active Skill file and source path, the verifiable version/commit/ref (if available), and whether its complete contents were actually read in this turn. Distinguish a prior read from a current read; never claim to have read an unread version. Reacquire and fully read the applicable Skill for a new or resumed stage before formal work. If a version or source cannot be checked, mark it **UNVERIFIED** and explicitly request the source needed to verify it; do not invent a commit or rely on model memory. A readable supplied Skill with an unknown ref remains version-UNVERIFIED, not falsely verified.

When switching Skills, fully read the new Skill before any formal or provisional work in that stage. If it cannot be obtained and fully read, stop at obtaining/pasting/uploading that Skill. Earlier materials, confirmed policy, urgency, or a request to draft first do not bypass the read gate in FOR-AI.md.

If an instruction or proposed legal text is ambiguous, truncated, or missing words that could change legal effect, identify the exact incomplete fragment and ask one necessary clarification question before acting on it. Never silently supply a legally substantive completion, including a clause ending in 「由」. Continue only independent work whose meaning does not depend on the missing text. Pure formatting or an obvious typo with no effect on legal meaning may follow existing editorial rules; never use “technical correction” to hide a change in meaning or alter a faithful quotation.

## Review workflow

1. **Define the question and its type.** Identify the organization, relevant rules, action or arrangement under review (if any), actors, dates, procedural history, and what the user wants answered. Separate established facts from assumptions and disputed facts. Classify each question as descriptive/interpretive or as a compliance/legality assessment before choosing how to report the answer.
2. **Establish the applicable rules and versions.** Identify potentially applicable laws, charter, regulations, resolutions, and rules, including amendments, promulgation information, effective dates, and any transitional provisions relevant to the facts. If the execution environment provides usable file, search, database, or connector tools, use them to obtain or verify authoritative sources. If it does not provide source-access capability, ask the user to provide the relevant rules or records. Verify that each text was in force at the relevant time. Never reconstruct current or historical wording from memory, and never claim to have verified a law or source that is not present in available materials or accessible tools. If the authoritative text or version cannot be verified, say so and request it or limit the conclusion.
3. **Map hierarchy and conflicts.** Identify the relationship among applicable rules. Check for direct conflicts, delegation limits, inconsistent definitions, and lower-level rules that may exceed or contradict higher-level rules. Explain which provisions create the conflict and what remains uncertain.
4. **Review authority.** Identify the actor who acted or is expected to act, the source and scope of that actor's authority, and any required approval, delegation, or constraint. Do not infer authority merely from custom or practical ability.
5. **Review procedure.** Check required notice, proposal, deliberation, quorum, vote, approval, countersignature, record, or other procedural steps only where supported by the applicable text or established facts. Compare each requirement with what is known to have occurred.
6. **Review legal timing.** Check adoption, promulgation/publication, effective date, appointment, assumption of office, term, expiry, resignation, removal, acting service, and other relevant dates. Distinguish an act's decision date from the date it can legally take effect.
7. **Check internal consistency and effects.** Read connected provisions together. Check defined terms, institutional names, cross-references, exceptions, and whether one provision changes or qualifies another. Identify downstream provisions that affect the answer.
8. **Report a grounded answer.** For a descriptive/interpretive question, directly state what the verified current rules establish, such as who exercises a power, whether a deadline or procedure is specified, what legal effect follows, or whether an express acting mechanism exists. Do not force such an answer into a compliance label. For a compliance/legality assessment, use the outcome categories below for each material issue and explain the controlling rule, relevant facts, reasoning, and any qualification. Where evidence is incomplete, identify exactly what is missing and what would resolve it. If a task includes both types, present descriptive findings and compliance assessments separately. Do not issue a notional “符合” conclusion when there is no concrete act, arrangement, or compliance proposition to assess.

## Descriptive findings and outcome categories

Descriptive/interpretive questions ask what the rules say, for example: who exercises a power; whether a deadline is specified; what procedure a provision sets; what legal effect it provides; or whether an express substitute/acting mechanism exists. Answer these from verified text directly, such as 「由學生會會長公布，並須有關幹部副署。」、「章程未明定公布完成期限。」 or 「現有資料未找到專門的替代公布程序。」

For descriptive questions, **資料不足** may be used in ordinary prose to explain a limit in the available sources, but it is not a required outcome label. For example: 「章程本身沒有一般法律生效規則；是否有其他法律補充，目前資料不足。」

Use the following outcome categories only for compliance/legality assessments, such as whether a concrete act complies with current rules, an institutional arrangement is lawful, a body exceeded its authority, or required procedural conditions were met:

Classify each material issue as one of the following:

- **符合** — the available authoritative rules and established facts support compliance.
- **不符合** — an applicable requirement is established and the available facts show it was not met, or the action is outside established authority.
- **有合規疑義** — the text, hierarchy, interpretation, or application supports a material concern, but the available basis does not justify a definitive finding of non-compliance.
- **資料不足** — a material rule, version, fact, or record is unavailable, so the issue cannot yet be assessed reliably.

Do not use “符合” as a default when no violation has been proven. Lack of evidence of a violation is not proof of compliance. If there is no concrete act, arrangement, or compliance proposition for evaluation, do not produce a false “符合” finding.

## Sources and uncertainty

- Cite the rule by instrument name, article/section, and verified version or date where available. Quote only the wording needed to support the analysis and preserve the source's exact wording when quoting.
- Cite factual sources such as meeting minutes, notices, resolutions, appointment records, or user-provided facts separately from legal authority.
- Mark inferences as inferences. Distinguish text-based conclusions from assumptions, customary practice, and recommendations.
- Do not present common practice, remembered wording, or an unverified online copy as authoritative current law.
- If authorities conflict, versions are unclear, or legal effect depends on unresolved facts, describe the competing readings and limits rather than claiming certainty.

## Policy scope and proposed changes

Keep effective current law distinct from proposed text. When carrying policy records into review, preserve the status and instrument/office scope: CONFIRMED is an explicit user decision; DIRECTION is a preference; OPEN is undecided; DEFERRED is postponed; SUPERSEDED is replaced; ASSISTANT_PROPOSAL is an unaccepted AI suggestion. Do not promote these other states to CONFIRMED or treat a scoped confirmation as extending to later-added instruments. Identify new scope requiring confirmation and ask again if a new source changes the premises. Suggestions remain separate from current-rule findings and any clean formal draft.

A suggested change to the legal subject, regulated persons, powers, legal effects, periods, mandatory procedures, or exceptions is a **possible substantive change**, even when only a few words differ. Explain that possibility and obtain user confirmation before adopting it, unless the exact change is already explicitly confirmed. Do not silently treat 「該會議」 → 「其出席之會議」 as mere editing. This review Skill may identify the issue; formal drafting still requires reading and switching to amendment-drafting.

## Scope boundary and formal action

This skill diagnoses current-rule issues and may suggest possible options for the user to consider. It does not decide institutional policy, run a full large-scale reform project, or primarily prepare a complete formal amendment package. If the user has settled the policy direction and requests formal amendment materials, use `amendment-drafting`. If the work spans a charter or multiple connected systems, use `large-scale-reform` to manage decisions and dependencies, then use this skill for focused compliance checks.

AI may analyze and draft. It must not send an email, formally submit a proposal, sign, promulgate, appoint, remove, resign, adjudicate, or claim that a proposal was submitted or passed, or that a rule was promulgated or took effect.

---

這份規則到此結束。確認碼：石虎
