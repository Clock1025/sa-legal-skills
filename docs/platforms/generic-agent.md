# 在其他 AI Agent 使用

開啟平常使用的 AI，建立一個新對話，再打開[網站](https://clock1025.github.io/sa-legal-skills/)，在想做的事按「下載檔案」，把檔案傳到對話，輸入「開始」。若是讀取 workspace 的 Agent，請它先讀 `FOR-AI.md`，再提供規則檔的路徑。各平台介面、網路讀取、附件與檔案產生能力不同，且可能更新。

## 尚未逐一驗證的限制

本頁適用多種不同 Agent，**沒有針對每個平台做獨立真人驗收**，因此不能把 ChatGPT、Claude 或 Gemini 的問題直接當成其他 Agent 的已知缺陷。

使用前請先核實三件事：能否實際讀取指定 `SKILL.md`；切換 Skill 時會否在尚未讀取前起草；有 DOCX 需求時能否真正輸出可編輯文件並檢查版面。無法讀取、無法輸出或沒有證據的項目要如實標示，不能用模型自述代替驗證。

若要看已有逐平台觀察及替代做法，可參閱 [ChatGPT](chatgpt.md)、[Claude](claude.md)、[Gemini](gemini.md)與[模型比較](model-compatibility.md)。

## 取得本次需要的 Skill

- [regulation-review](https://github.com/Clock1025/sa-legal-skills/blob/main/skills/regulation-review/SKILL.md)：現行規定、權限、程序、期限與合規問題。
- [large-scale-reform](https://github.com/Clock1025/sa-legal-skills/blob/main/skills/large-scale-reform/SKILL.md)：整體制度設計及已決／未決事項追蹤。
- [amendment-drafting](https://github.com/Clock1025/sa-legal-skills/blob/main/skills/amendment-drafting/SKILL.md)：已確認制度方向的正式條文、對照表與提案文件。

能讀 GitHub 時，提供 https://github.com/Clock1025/sa-legal-skills 與其中一份 Skill 路徑，要求先實際完整讀取。不能讀時，開啟上面的檔案，完整複製內容貼入訊息框，或下載後以上傳附件提供。若附件不支援 `.md`，改貼全文。要求 Agent 明確說明讀取失敗，不得宣稱成功。

只需先提供本次要用的 Skill；切換工作時再提供對應檔案。三份規則各自以原始 `SKILL.md` 為準，網路讀取、上傳或完整貼入都能提供同一份規則。安裝到 Skills 目錄適合長期使用；若 Agent 支援自動發現，可減少每次指定的操作，但不是必要步驟。

## 提供案件資料與要求文件

在同一對話用附件提供正式 PDF／DOCX，或貼入法規文字，同時交代名稱、版本／生效資訊、必要事實和問題。實際支援格式與解析方式依 Agent 而定；讀不到的部分應要求其告知，而非以模型記憶補完。

制度方向確認後，可要求「請先完整讀取 amendment-drafting，依規則提供可編輯 DOCX，使用原生 Word 表格、真正底線、中文字型與法規縮排；如有正式範本請沿用」。無 DOCX 產生能力時，要求完整結構化文件內容並明確標示限制。若可渲染，還需檢查換頁與表格；不能只憑文字宣稱版面已驗證。
