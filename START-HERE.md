# sa-legal-skills 快速上手

本專案提供學生自治組織使用的法規審查與修法 Agent Skills。它不是獨立 App，不必會 Git，也不需要安裝程式。

## 先拿到需要的檔案

這是 v0.2.0 正式版，是否已發布以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0)為準；發布前下方連結無法開啟。依這次想做的事，取得同一列的檔案：

| 這次想做什麼 | 需要的檔案 |
| --- | --- |
| 在 Google 文件做修法提案 | 兩個檔案都要：[amendment-drafting：共用規則](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/skills/amendment-drafting/SKILL.md)、[Google Docs 模式檔](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/skills/amendment-drafting/modes/google-docs.md) |
| 產生 DOCX 修法提案 | 三個檔案都要：[amendment-drafting：共用規則](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/skills/amendment-drafting/SKILL.md)、[DOCX 模式檔](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/skills/amendment-drafting/modes/docx.md)、[Word 母版](https://github.com/Clock1025/sa-legal-skills/raw/v0.2.0/skills/amendment-drafting/assets/proposal-template.docx) |
| 核對現行規定或程序 | [regulation-review：完整檔案](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/skills/regulation-review/SKILL.md) |
| 規劃整體改革、整理待決事項 | [large-scale-reform：完整檔案](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/skills/large-scale-reform/SKILL.md) |

把連結交給 AI，請它完整讀取；讀不到時，開啟檔案頁面的 **Raw**，複製完整內容貼入或儲存後上傳，不要只貼檔名或截圖。Word 母版點連結就會下載，直接上傳即可。下方唯一提示詞已指定同一個版本。讀完 Skill 才提供案件資料，也就是現行條文全文與版本、已經決定的修改內容和原因，以及提案人。想先試試看，可以用[虛構案件範例](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/docs/examples/fictional-amendment-case.txt)。第一次做文件，可照 [Google Docs 操作卡](docs/first-time-user.md#google-docs-首次操作卡)或 [DOCX 操作卡](docs/first-time-user.md#docx-首次操作卡)逐步進行；只拿到 ZIP 時，可在線上看[同一份操作卡](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/docs/first-time-user.md#google-docs-首次操作卡)。

## 選擇 Skill

- 想確認現行規定、權限、程序、期限或合規問題：選 `regulation-review`。
- 現在要規劃整體改革、協調多個制度或追蹤大量待決事項：選 `large-scale-reform`。
- 制度方向已決定，要起草正式修正條文、對照表、說明或 DOCX：選 `amendment-drafting`。製作文件時，再加上這次使用的模式檔。

目前只是檢查現行制度時，即使涉及整套規章或未來可能修法，也先選 `regulation-review`；不要只因範圍大就選 `large-scale-reform`。

## 文件模式

起草規則分成兩個檔案：`skills/amendment-drafting/SKILL.md` 是共用規則，`skills/amendment-drafting/modes/` 裡每種文件模式各有一個檔案。本版提供 `google-docs.md` 與 `docx.md`。製作文件前，AI 必須把 `SKILL.md` 和這次使用的模式檔都讀完；缺少模式檔時，要說出缺哪一個並停止文件操作。只在對話中討論條文時，不需要模式檔。

Google Docs 優先，DOCX 完整保留。讀完本次 Skill 後，AI 應依實際工具及文件權限確認能否安全操作 Google Docs，不能只看模型名稱。有既有文件就先讀現況並局部修改；每項已確認修改及時寫入、再讀回核對，保護人工修改。Google Docs 建立、讀取、寫入失敗、缺少權限或版本衝突無法安全解決時，停止相關操作並保留現況，回報原因、已完成部分與未確認結果；不得擅自建立替代 Google Docs、DOCX 或覆蓋其他文件。只有使用者明確選擇 Word 或 DOCX 時，才改用那個模式。這不改變下方完整讀取 Skill 與政策確認的前置要求。

DOCX 模式會另外產生一個檔案。讓 AI 直接編輯打開的 Word 文件（Word 模式）仍在試用，不在本版提供；想試用請看[預發布版](https://github.com/Clock1025/sa-legal-skills/releases)。

## 母版

不用自己準備母版。你沒有提供時，AI 會使用本專案的公開空白母版，大家的版面都以同一份為準：

- **Google 文件：** AI 會把[公開母版](https://docs.google.com/document/d/1TYdBxb17cW9CVYCr-OYX53Kb3vx9dtbsyTnq2RNr2Wk/edit)複製到你的雲端硬碟，只修改副本，原本的母版不動。AI 不能複製時，請自己開啟[建立副本的頁面](https://docs.google.com/document/d/1TYdBxb17cW9CVYCr-OYX53Kb3vx9dtbsyTnq2RNr2Wk/copy)，按「建立副本」，再把副本的連結交給 AI。
- **DOCX：** 使用上方表格裡的 Word 母版。AI 讀不到這個檔案時，會照模式檔做出相同的版面。

想用自己的母版，把連結或檔案交給 AI，它就會改用你的。請確認你有權使用，也不要把私人母版的連結貼到公開的地方。已經有寫到一半的文件時，請直接提供那份文件，AI 會接著寫，不會重新複製。

公開母版適合修正一部現有法規。要制定或廢止整部法規，或你們的文件標題不是「學生議會關係文書」時，請先告訴 AI。完成後請自己看一次內容與畫面。

## 可複製提示詞

```text
請用一般學生看得懂的文字帶我開始。
Skill 來源：https://github.com/Clock1025/sa-legal-skills/tree/v0.2.0
請從這個固定版本讀取所選 Skill。每次回覆請先用幾句白話講重點，再列詳細紀錄。

根據我現在要做的事選擇本次 Skill：如果目前主要是檢查現行規定，即使涉及整套規章、未來可能大改或想法尚未整理，也先選 regulation-review；只有現在要規劃整體改革、協調多個制度或追蹤大量待決事項，才選 large-scale-reform；制度方向大致確定並要寫正式修正條文、修正總說明或對照表時，才選 amendment-drafting。

請先實際完整讀取本次所需的 Skill。若不能讀 GitHub，請告訴我如何提供該 SKILL.md；不得宣稱已讀取。用 amendment-drafting 製作 Google Docs 或 DOCX 文件前，還要完整讀取 skills/amendment-drafting/modes/ 裡這次使用的那一份：google-docs.md 或 docx.md；讀不到就告訴我缺哪一個檔案，先不要操作文件。

在取得並完整讀取本次所需 Skill 前，只能協助我辨識大致需求、選擇 Skill，或取得、貼上、上傳該 Skill。不得索取現行法規文本、版本、生效日期、修正日期、案件事實、具體爭議資料或其他正式工作材料，也不得開始正式法規分析、合規判斷、制度設計或修法起草。此時唯一必要的下一步是取得並完整讀取本次所需 Skill；讀完後才依 Skill 要求逐步取得案件材料。

如果工作進行中從一個 Skill 切換到另一個 Skill（例如從 regulation-review 進入 amendment-drafting），只要我仍要求使用或切換該 Skill，新階段開始前就必須先實際完整讀取新 Skill，這是不可跳過的前置條件。先前已讀取其他 Skill、案件材料完整、政策已確認、前階段已完成、時間緊迫，或後續要求先用已有材料／不用等 Skill，都不構成跳過讀取的授權。若新 Skill 無法讀取，停在取得／貼上／上傳該 Skill，不得先產生任何屬於新階段的正式或暫擬內容。只有我明確撤回使用 Skill framework、改為一般非 Skill 工作時，才屬另一種情境；仍要求切換 Skill 卻要求不用讀，不是撤回。

一次只問一個必要問題，必要時最多一次兩個。未決制度或政策不要替我選方案。

正式分析或起草前，先簡短整理：我想解決什麼、已確認事項、尚未確認事項，以及本次要使用的 Skill。接著依照該 Skill 的流程與限制處理。
```

1. **AI 能讀 GitHub 時：**直接提供本頁的固定版本連結與需要的 Skill 路徑，例如 `skills/regulation-review/SKILL.md`，要求 AI 先實際讀取檔案再工作。
2. **AI 不能讀 GitHub 時：**從下載或解壓縮的資料夾找到 `skills/<Skill 名稱>/SKILL.md`，上傳或貼入 ChatGPT 或其他 AI。製作文件時，再加上 `skills/amendment-drafting/modes/` 裡這次使用的 `google-docs.md` 或 `docx.md`；做 DOCX 時，也加上 `skills/amendment-drafting/assets/proposal-template.docx`。AI 若讀取失敗，應明確告知，不得宣稱已讀取。
3. **讀完 Skill 後再提供案件資料：**依該 Skill 要求，逐步提供正式現行法規文本、版本或生效資訊及必要事實；若引用其他法規，也一併提供相關文本。

請接著簡述要處理的問題；待 AI 完整讀取 Skill 後，再依其要求上傳相關正式文件。不同 AI 模型對長文件、規則遵循及 DOCX 產生或格式驗證的能力可能不同；請核對輸出內容與正式來源。實際使用前，請另參閱 README 的「使用限制與免責聲明」。使用本專案不需要 GitHub Codespaces。

需要更多操作說明，可在線上閱讀[新手引導](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.0/docs/first-time-user.md)與[平台指南](https://github.com/Clock1025/sa-legal-skills/tree/v0.2.0/docs/platforms)。平台指南含歷史紀錄，Skill 來源仍以上方固定版本為準，不使用其中 main 的 Skill 連結。這些指南未包含在 ZIP 中；上面的步驟已可獨立使用。
