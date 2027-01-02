# 在 Gemini 使用

以下為使用者回報的 **2026-10-02** 實測紀錄：**Gemini 3.1 Pro** 直接讀取 GitHub repository 失敗，模型有明確告知無法讀取；手動提供完整 `SKILL.md` 後可使用，且 `large-scale-reform` 已進行實際案件測試。這是當次人工實測回報，不是本輪自動化測試；本輪未重新執行。平台、模型與工具能力可能更新，不代表 Gemini 永久不支援 GitHub。

**2026-12-31 更新：** 協作者用 Gemini Helium 開新對話，上傳兩份規則與虛構案件後，Gemini 直接產生了 DOCX，條文、底線與縮排都正確。第一次沒有發現一項連帶影響，調整規則後重測已改正；使用時仍要核對修正總說明的條數與說明欄用語。這次沒有測試能否直接讀取 GitHub。詳見[實測結果](model-compatibility.md#v020-alpha7gemini-的第一次交付2026-12-31)。

**2027-01-02 更新：** 使用者用 Gemini Helium 測試，每次都開新對話。請直接傳檔案，不要貼網址：

| 給 Gemini 的內容 | 結果 |
| --- | --- |
| 本專案的 `github.com` 網址 | 無法存取。[Google 的說明](https://support.google.com/gemini/answer/16176929?hl=zh-Hant)也寫明，不能靠貼 GitHub 網址讀取專案 |
| [網站](https://clock1025.github.io/sa-legal-skills/)首頁的網址 | 讀得到，也問了想做哪一件事 |
| 網站規則頁或文字檔的網址，共四次 | 一次無法存取；三次只拿到前段和摘要，其中一次沒有確認碼卻說讀完了，規則已補上這種情形的回覆 |
| 從網站下載的規則檔 | 讀完整份，三個確認碼都正確，只問一個問題 |

## 已知問題與限制（依既有實測）

- **曾無法直接讀取 GitHub repo：** 2026-10-02 使用者測試的 Gemini 3.1 Pro／一般聊天無法直接取得 GitHub repository；後續 2026-10-04 收錄的 Extended Thinking 測試中，`github.com` 與 `raw.githubusercontent.com` 直接讀取均為 UNAVAILABLE。模型有誠實說明，手動貼入／上傳完整 Skill 是當次可用的替代方式。
- **該次環境不能生成 DOCX：** Gemini 3.1 Pro／Extended Thinking 的 best-effort 測試結果為 DOCX generation `UNSUPPORTED`，只提供文字／Markdown；OOXML、Word 原生表格與視覺品質皆 `NOT VERIFIED`。模型對草案品質自評 PASS，不等於獨立驗收通過。
- **Flash-Lite 規則遵循受提示詞影響（extended thinking OFF）：** v0.1.3 紀錄的短提示詞測試曾出現未讀 Skill 就開始分析等 FAIL；使用完整 canonical START-HERE 的當次測試 PASS，但不能推論之後都一定遵守。

**請注意：這是特定日期、模型與工具設定的觀察，不代表 Gemini 永久不能連 GitHub 或產生 DOCX。** 先嘗試正常讀取；不能讀時採用下方「完整複製貼入」或上傳方式，不必等待平台支援。Flash-Lite 的紀錄亦見 [v0.1.3 回歸](../regression/v0.1.3.md)；跨平台總覽見[模型與平台使用建議](model-compatibility.md)。

## 開始對話

1. 開啟 [Gemini](https://gemini.google.com)，登入後選擇目前介面的「新對話／New chat」。
2. 打開[網站](https://clock1025.github.io/sa-legal-skills/)，在想做的事按「下載檔案」，再用文字框附近的「新增檔案」傳到對話，輸入「開始」。
3. AI 讀完規則會說出確認碼，再一次問一個問題，照著回答就好。想自己指定規則檔，可看[進階使用](../choose-files.md)。

若目前介面或帳號不接受 `.txt` 檔，就打開檔案，全選複製後貼上。

## 提供文件

同樣用上傳的方式提供正式 PDF／DOCX，或直接貼入法規文字，並提供版本／生效資訊、必要事實及想解決的問題。解析能力依環境而定；要求 Gemini 明確告知讀取限制，不把「已讀完」視為 PDF 每頁完整性驗證。

## 要正式 Word 文件時

制度方向確認後，再完整提供 `amendment-drafting`，要求可編輯 DOCX、Word 原生表格、真正底線、中文字型與法規段落縮排。若 Gemini 當前環境不能直接產生 DOCX，請其明確告知並提供完整結構化內容；不要把文字回覆或其他格式文件稱為已完成的 DOCX。

操作參考：[Google 官方檔案上傳說明](https://support.google.com/gemini/answer/14903178?hl=zh-Hant)。官方文件描述的 GitHub 匯入等功能是否可用，仍須在你的帳號確認；本指南優先提供本次已成功實測的貼入路徑。
