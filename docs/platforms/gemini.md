# 在 Gemini 使用

以下為使用者回報的 **2026-10-02** 實測紀錄：**Gemini 3.1 Pro** 直接讀取 GitHub repository 失敗，模型有明確告知無法讀取；手動提供完整 `SKILL.md` 後可使用，且 `large-scale-reform` 已進行實際案件測試。這是當次人工實測回報，不是本輪自動化測試；本輪未重新執行。平台、模型與工具能力可能更新，不代表 Gemini 永久不支援 GitHub。

**2026-12-31 更新：** 協作者用 Gemini Helium 開新對話，上傳兩份規則與虛構案件後，Gemini 直接產生了 DOCX，條文、底線與縮排都正確。第一次沒有發現一項連帶影響，調整規則後重測已改正；使用時仍要核對修正總說明的條數與說明欄用語。這次沒有測試能否直接讀取 GitHub。詳見[實測結果](model-compatibility.md#v020-alpha7gemini-的第一次交付2026-12-31)。

## 已知問題與限制（依既有實測）

- **曾無法直接讀取 GitHub repo：** 2026-10-02 使用者測試的 Gemini 3.1 Pro／一般聊天無法直接取得 GitHub repository；後續 2026-10-04 收錄的 Extended Thinking 測試中，`github.com` 與 `raw.githubusercontent.com` 直接讀取均為 UNAVAILABLE。模型有誠實說明，手動貼入／上傳完整 Skill 是當次可用的替代方式。
- **該次環境不能生成 DOCX：** Gemini 3.1 Pro／Extended Thinking 的 best-effort 測試結果為 DOCX generation `UNSUPPORTED`，只提供文字／Markdown；OOXML、Word 原生表格與視覺品質皆 `NOT VERIFIED`。模型對草案品質自評 PASS，不等於獨立驗收通過。
- **Flash-Lite 規則遵循受提示詞影響（extended thinking OFF）：** v0.1.3 紀錄的短提示詞測試曾出現未讀 Skill 就開始分析等 FAIL；使用完整 canonical START-HERE 的當次測試 PASS，但不能推論之後都一定遵守。

**請注意：這是特定日期、模型與工具設定的觀察，不代表 Gemini 永久不能連 GitHub 或產生 DOCX。** 先嘗試正常讀取；不能讀時採用下方「完整複製貼入」或上傳方式，不必等待平台支援。Flash-Lite 的紀錄亦見 [v0.1.3 回歸](../regression/v0.1.3.md)；跨平台總覽見[模型與平台使用建議](model-compatibility.md)。

## 先開新對話

開啟 [Gemini](https://gemini.google.com)，登入後選擇目前介面的「新對話／New chat」。把提示詞貼到平常輸入訊息的文字框。第一次使用可先貼[START-HERE 的唯一可複製提示詞](../../START-HERE.md#可複製提示詞)，讓 AI 判斷要用哪份 Skill；無法讀 GitHub 時，依下面方式提供檔案。

## 方法 A：開啟 → 全選 → 複製 → 貼入

1. 從下方入口選擇本次需要的 Skill。Raw 是只有文字的頁面，較方便完整複製；電腦可用全選快捷鍵，手機依瀏覽器方式全選。
2. 複製整份內容，從開頭 `---` 到最後一段，不只複製標題或描述。
3. 貼入 Gemini 文字框，附上「請先完整閱讀以上 SKILL.md，再依其中規則處理；若文字被截斷請告知，不要依記憶補完」。送出後再提供案件資料。

| 本次需求 | GitHub 檔案頁 | Raw 純文字 |
| --- | --- | --- |
| 查現行規定、權限、程序或合規問題 | [regulation-review](https://github.com/Clock1025/sa-legal-skills/blob/main/skills/regulation-review/SKILL.md) | [開啟全文](https://raw.githubusercontent.com/Clock1025/sa-legal-skills/main/skills/regulation-review/SKILL.md) |
| 制度設計與未決事項追蹤 | [large-scale-reform](https://github.com/Clock1025/sa-legal-skills/blob/main/skills/large-scale-reform/SKILL.md) | [開啟全文](https://raw.githubusercontent.com/Clock1025/sa-legal-skills/main/skills/large-scale-reform/SKILL.md) |
| 制度已定，要起草正式文件 | [amendment-drafting](https://github.com/Clock1025/sa-legal-skills/blob/main/skills/amendment-drafting/SKILL.md) | [開啟全文](https://raw.githubusercontent.com/Clock1025/sa-legal-skills/main/skills/amendment-drafting/SKILL.md) |

只需貼本次使用的 Skill，不必每次貼三份。這些入口指向原始檔案，不另維護一份 Gemini 版 Skill。

## 方法 B：上傳檔案

取得本次需要的 `SKILL.md`（也可從 Release ZIP 解壓取得），使用文字框附近的「新增檔案／Add files」及上傳功能提供。若當前介面或帳號不接受 `.md`，改用方法 A。按鈕名稱與支援格式依當前版本為準。

接著同樣上傳正式 PDF／DOCX，或直接貼入法規文字，並提供版本／生效資訊、必要事實及想解決的問題。解析能力依環境而定；要求 Gemini 明確告知讀取限制，不把「已讀完」視為 PDF 每頁完整性驗證。

## 要正式 Word 文件時

制度方向確認後，再完整提供 `amendment-drafting`，要求可編輯 DOCX、Word 原生表格、真正底線、中文字型與法規段落縮排。若 Gemini 當前環境不能直接產生 DOCX，請其明確告知並提供完整結構化內容；不要把文字回覆或其他格式文件稱為已完成的 DOCX。

操作參考：[Google 官方檔案上傳說明](https://support.google.com/gemini/answer/14903178?hl=zh-Hant)。官方文件描述的 GitHub 匯入等功能是否可用，仍須在你的帳號確認；本指南優先提供本次已成功實測的貼入路徑。
