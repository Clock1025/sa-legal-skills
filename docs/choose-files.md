# 進階使用：自己挑檔案

一般使用者不需要看這一頁，打開[網站](https://clock1025.github.io/sa-legal-skills/)照著做就好。這一頁給想自己選擇規則、固定版本，或把規則安裝到 AI 工具裡的人。

規則全文在三份 `SKILL.md` 和文件模式檔。[FOR-AI.md](../FOR-AI.md) 是給 AI 的開始說明，包含讀取門檻、說話方式和要問的資料。網站的每一頁都由這些檔案自動合成，內容相同。

## 檔案清單

| 這次想做什麼 | 需要的檔案 |
| --- | --- |
| 在 Google 文件做修法提案 | 兩個檔案都要：[amendment-drafting：共用規則](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.1/skills/amendment-drafting/SKILL.md)、[Google Docs 模式檔](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.1/skills/amendment-drafting/modes/google-docs.md) |
| 產生 DOCX 修法提案 | 三個檔案都要：[amendment-drafting：共用規則](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.1/skills/amendment-drafting/SKILL.md)、[DOCX 模式檔](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.1/skills/amendment-drafting/modes/docx.md)、[Word 母版](https://github.com/Clock1025/sa-legal-skills/raw/v0.2.1/skills/amendment-drafting/assets/proposal-template.docx) |
| 核對現行規定或程序 | [regulation-review：完整檔案](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.1/skills/regulation-review/SKILL.md) |
| 規劃整體改革、整理待決事項 | [large-scale-reform：完整檔案](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.1/skills/large-scale-reform/SKILL.md) |

- **AI 能開網址：** 把 [FOR-AI.md](https://github.com/Clock1025/sa-legal-skills/blob/v0.2.1/FOR-AI.md) 和需要的檔案連結交給 AI，請它完整讀取。每份規則的最後一行有確認碼，AI 說得出來才算讀完。
- **AI 不能開網址：** 下載檔案後上傳，或開啟檔案頁面的 **Raw**，複製完整內容貼入。不要只貼檔名或截圖。
- **使用 ZIP：** 從[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/latest)下載 `sa-legal-skills.zip`，解壓縮後是相同的檔案。

讀完規則才提供案件資料。中途從一份規則換到另一份時，要先完整讀取新的那一份。

## 選擇 Skill

- 想確認現行規定、權限、程序、期限或合規問題：選 `regulation-review`。
- 現在要規劃整體改革、協調多個制度或追蹤大量待決事項：選 `large-scale-reform`。
- 制度方向已決定，要起草正式修正條文、對照表、說明或 DOCX：選 `amendment-drafting`。製作文件時，再加上這次使用的模式檔。

目前只是檢查現行制度時，即使涉及整套規章或未來可能修法，也先選 `regulation-review`；不要只因範圍大就選 `large-scale-reform`。

## 文件模式

起草規則分成兩個檔案：`skills/amendment-drafting/SKILL.md` 是共用規則，`skills/amendment-drafting/modes/` 裡每種文件模式各有一個檔案。本版提供 `google-docs.md` 與 `docx.md`。製作文件前，AI 必須把 `SKILL.md` 和這次使用的模式檔都讀完；缺少模式檔時，要說出缺哪一個並停止文件操作。只在對話中討論條文時，不需要模式檔。

Google Docs 優先，DOCX 完整保留。讀完本次 Skill 後，AI 應依實際工具及文件權限確認能否安全操作 Google Docs，不能只看模型名稱。有既有文件就先讀現況並局部修改；每項已確認修改及時寫入、再讀回核對，保護人工修改。Google Docs 建立、讀取、寫入失敗、缺少權限或版本衝突無法安全解決時，停止相關操作並保留現況，回報原因、已完成部分與未確認結果；不得擅自建立替代 Google Docs、DOCX 或覆蓋其他文件。只有使用者明確選擇 Word 或 DOCX 時，才改用那個模式。這不改變完整讀取規則與政策確認的前置要求。

DOCX 模式會另外產生一個檔案。讓 AI 直接編輯打開的 Word 文件（Word 模式）仍在試用，不在本版提供；想試用請看[預發布版](https://github.com/Clock1025/sa-legal-skills/releases)。

## 母版

不用自己準備母版。你沒有提供時，AI 會使用本專案的公開空白母版，大家的版面都以同一份為準：

- **Google 文件：** AI 會把[公開母版](https://docs.google.com/document/d/1TYdBxb17cW9CVYCr-OYX53Kb3vx9dtbsyTnq2RNr2Wk/edit)複製到你的雲端硬碟，只修改副本，原本的母版不動。AI 不能複製時，請自己開啟[建立副本的頁面](https://docs.google.com/document/d/1TYdBxb17cW9CVYCr-OYX53Kb3vx9dtbsyTnq2RNr2Wk/copy)，按「建立副本」，再把副本的連結交給 AI。
- **DOCX：** 使用上方檔案清單裡的 Word 母版。AI 讀不到這個檔案時，會照模式檔做出相同的版面。

想用自己的母版，把連結或檔案交給 AI，它就會改用你的。請確認你有權使用，也不要把私人母版的連結貼到公開的地方。已經有寫到一半的文件時，請直接提供那份文件，AI 會接著寫，不會重新複製。

公開母版適合修正一部現有法規。要制定或廢止整部法規，或你們的文件標題不是「學生議會關係文書」時，請先告訴 AI。完成後請自己看一次內容與畫面。
