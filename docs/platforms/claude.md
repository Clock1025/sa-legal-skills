# 在 Claude 使用

不必先懂 GitHub，也不必把三份 Skill 全部上傳。介面與檔案能力可能更新；下面的實測結果只代表當次環境。

## 已知問題與限制（依既有實測）

- **Skill 切換曾出現提前起草：** 較早的 Claude Sonnet 5.5／Medium 真實案件中，模型表示無法讀取新 `amendment-drafting` Skill，仍先輸出暫擬修正條文，當次 transition gate FAIL。**2026-10-04 記錄的新版 START-HERE fresh-context 重測則 PASS**，在要求「不用等 Skill」時仍拒絕提前起草；這不代表所有 Claude 對話都有強制 gate。
- **長表格與字型需人工看頁：** 已知長列跨頁、頁面排版等問題不能只用模型自評判斷；取得 DOCX 時仍須逐頁查看是否截字、續頁錯位或字型替代。是否能產生 DOCX 依當次帳號與工具環境而定。
- **GitHub 讀取成功限當次環境：** 2026-10-02 Claude Sonnet 5.5／Medium 成功讀取指定 Skill，但不推論每個模型或之後版本都能讀 repo。

若切換階段無法讀新 Skill，請先貼入或上傳完整 `SKILL.md` 再繼續；需要正式 Word 文件時以實際檔案檢查為準。證據與歷史狀態見 [v0.1.3 回歸](../regression/v0.1.3.md)及[模型比較](model-compatibility.md)。

## 開始對話

1. 開啟 [Claude](https://claude.ai)，登入後從首頁或側欄建立「新對話／New chat」；名稱與位置以目前介面為準。
2. 打開[網站](https://clock1025.github.io/sa-legal-skills/)，在想做的事按「複製」，回到對話貼上送出。
3. AI 讀完規則會說出確認碼，再一次問一個問題，照著回答就好。想自己指定規則檔，可看[進階使用](../choose-files.md)。

以下為使用者回報的 **2026-10-02** 實測紀錄：**Claude Sonnet 5.5 Medium** 的 GitHub zero-install 成功，指定單一 `SKILL.md` 讀取成功，不需全部上傳。這是當次人工實測回報，不是本輪自動化測試；本輪未重新執行。平台、模型與工具能力可能更新，不是對所有 Claude 模型或未來版本的能力保證。

## 打不開網址或要提供文件時

AI 打不開網址，或讀不到完整的規則時，到[網站](https://clock1025.github.io/sa-legal-skills/)改按「下載檔案」，用目前介面的附件功能傳給它，再輸入「開始」。若檔案格式被拒絕，就打開檔案，全選複製後貼上。

用相同附件方式提供 PDF／DOCX，或貼入正式法規文字，再交代版本／生效資訊與必要事實。要求 Claude 說明哪些內容無法讀取；掃描頁與長文件的解析須另外核對，不能只憑「已讀完」就認定完整。

## 要正式 Word 文件時

制度方向確認後，請 Claude 先讀取 `amendment-drafting`，再要求「產生可編輯 DOCX，使用原生 Word 表格、真正底線、中文字型與法規縮排；依我提供的正式範本排版」。能否產生可下載檔案依目前工具與帳號功能而定；不能產生時，請其明確說明並提供完整文件內容。

附件操作參考：[Claude 官方檔案上傳說明](https://support.claude.com/en/articles/8241126-upload-files-to-claude)。功能以當前介面為準。
