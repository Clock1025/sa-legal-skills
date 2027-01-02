# 文件導覽：正式版使用者

本頁整理使用與驗收文件。使用說明可能記錄較新的實測觀察，但不代表已發布的版本有變動。要固定 Skill 內容，請使用正式 Release 的附件或指定版本 Tag。

依使用目的整理既有文件，不在本頁複製規則。第一次使用只需要[網站](https://clock1025.github.io/sa-legal-skills/)，不用安裝程式、執行驗收工具或了解 GitHub 分支。

## v0.2.1

打開[網站](https://clock1025.github.io/sa-legal-skills/)就能開始。想逐步核對成品，可照 [Google Docs 操作卡](first-time-user.md#google-docs-首次操作卡)或 [DOCX 操作卡](first-time-user.md#docx-首次操作卡)進行。Word 模式仍在試用，見 [Word 操作卡](first-time-user.md#word-首次試用操作卡)。想自己挑檔案或固定版本，可看[進階使用](choose-files.md)。

進一步的規則與紀錄：[文件模式](development/document-modes.md)、[Google Docs 工作流程](google-docs-workflow.md)、[字型與排版實測](development/google-docs-typography.md)、[母版驗收案例](acceptance/google-docs-template.md)。開發歷程見 [alpha.1](development/v0.2.0-alpha.1.md) 與 [alpha.2](development/v0.2.0-alpha.2.md) 紀錄。

## 第一次使用

| 想做的事 | 文件 |
| --- | --- |
| 想開始對話，不確定要選哪一件事 | [網站](https://clock1025.github.io/sa-legal-skills/)・[要選哪一件事？](first-time-user.md#要選哪一件事) |
| 看三種常見提問情境，了解何時提供法規資料 | [新手引導](first-time-user.md) |
| 沒有案件，想先用虛構資料試試看 | [虛構案件範例](examples/fictional-amendment-case.txt) |
| 在 ChatGPT 使用，了解已知限制 | [ChatGPT 指南](platforms/chatgpt.md) |
| 在 Claude 使用，了解已知限制 | [Claude 指南](platforms/claude.md) |
| 在 Gemini 使用，了解無法讀 GitHub 時如何繼續 | [Gemini 指南](platforms/gemini.md) |
| 在其他 AI Agent 使用 | [其他 Agent 指南](platforms/generic-agent.md) |
| 查看已記錄的模型與平台觀察 | [模型與平台使用建議](platforms/model-compatibility.md) |
| 了解三份 Skill 的用途 | [專案 README](../README.md#skills) |

網站的每一頁都包含一件事需要的全部規則，由三份 Skill 和文件模式檔自動合成。換成另一件事時，AI 要先讀完那一頁。

## 維護者：驗收與品質工具

| 需求 | 入口 |
| --- | --- |
| 產生真人測試操作卡、匯入 TXT、彙整有效測試缺口 | [半自動驗收工具](acceptance/assistant-guide.md) |
| 離線核對實際 AI DOCX 的原文、表格和底線 | [模型 DOCX 品質檢查](acceptance/model-docx-check.md) |
| 進行真人模型回歸、了解原定矩陣 | [真人模型驗收操作](acceptance/model-regression.md) |
| 查看正式版的驗收紀錄 | [v0.2.1](acceptance/v0.2.1-stable.md)・[v0.2.0](acceptance/v0.2.0-stable.md) |
| 更新網站 | [網站的產生與更新](ci-cd.md#網站) |
| 保存證據並決定測試狀態 | [驗收紀錄指南](acceptance/record-guide.md)・[Beta 前清單](acceptance/beta-checklist.md) |
| 選擇虛構案例、區分規則與實際風險 | [實務案例](acceptance/practical-cases.md)・[風險審查](acceptance/risk-review.md) |
| 匯出可取得的對話與附件記錄 | [Skill 完整回報包](feedback-package.md) |
| 維護分支、CI、預發布與正式發布 | [CI/CD 與發布流程](ci-cd.md) |

這些離線工具不是新的法律 Skill，也不是一般使用者的必要安裝項目。程式不自動呼叫模型或替模型評分；CI／參考文件／DOCX 結構檢查不能取代真人模型、法律內容或實際 Word 視覺驗收。

## 版本與驗證說明

- **歷史正式版：** [v0.1.3 Release](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.1.3)。既有 Tag 與 Release ZIP 不會因本頁更新而改變。
- **Beta 實測紀錄：** [v0.1.4-beta.1 Release Notes](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.1.4-beta.1)，記錄當時尚未完成 RC／正式版驗收的首輪觀察。使用這些記錄時，請區分首輪模型觀察、文件檢查與程式 CI。
- **歷史回歸：** [v0.1.3 紀錄](regression/v0.1.3.md)，包含模型行為、格式與證據限制。
- **開發與回歸文件：** [v0.1.4 P0 案例](regression/v0.1.4-p0-cases.md)・[DOCX 品質回歸](regression/v0.1.4-docx-quality.md)。參考及模擬驗證紀錄不能當成整體真人測試通過；離線驗收工具及操作說明見上方維護者導覽，**不是正式版附件的一部分**。

- [v0.1.1](regression/v0.1.1.md)・[v0.1.2](regression/v0.1.2.md)：其他歷史觀察與限制。
- [GitHub Releases](https://github.com/Clock1025/sa-legal-skills/releases)：已發布版本與附件。要固定版本，使用 Tag 或完整 Commit，不以會移動的 `main`／`develop` 代替。

### 哪些內容在 Release ZIP？

v0.1 正式版 ZIP 固定只有 `START-HERE.md`、`LICENSE` 及三份 `skills/*/SKILL.md`。v0.2.0 起，正式版另外包含 [Word 母版](development/document-modes.md#公開母版)，以及通過驗收的[文件模式](development/document-modes.md)檔案：`google-docs.md` 與 `docx.md`；v0.2.1 起再加上 `FOR-AI.md`。預發布版還會包含試用中的模式。這些網頁指南與開發者工具不在 ZIP 內。

[返回專案首頁](../README.md)
