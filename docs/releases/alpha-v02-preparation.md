# v0.2 預發布準備紀錄

## v0.2.0-beta.1（2026-12-31）

> 以下是發布前的準備紀錄。該版已於 2026-12-31 發布，Tag 由維護者推送到 `d83a7bf33af08e9cdf4d5a65bbb7d622c08b412d`；[發布流程](https://github.com/Clock1025/sa-legal-skills/actions/runs/52833164001)成功，附件、Pre-release 標記與 Latest 都已核對，v0.1 的 Beta 流程沒有被觸發。正式版的準備見[驗收紀錄](../acceptance/v0.2.0-stable.md)。

**狀態：** 準備時 Tag 與 Release 都不存在，Latest 為 v0.1.4。發布結果以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-beta.1)為準。

**發布依據：** 維護者於 2026-12-31 表示，協作者本人測試並看過成品、確認沒有問題後，可以發布 Beta 與正式版。

**納入內容：**

- alpha.8 的全部內容。
- [PR #52](https://github.com/Clock1025/sa-legal-skills/pull/52)：依 ChatGPT 的實測，補上縮排、字級、連帶影響與條號底線的規則。
- 本準備 PR：讓 v0.2 的發布流程支援 Beta，並更新版本說明與試用入口。

**與 alpha.8 的差別：** v0.1 的 Beta 流程原本會被所有 Beta Tag 觸發，但它只接受 `develop` 的 commit，因此改為只接受 v0.1 的 Tag。v0.2 的來源檢查、封裝驗證與防止覆寫都沒有改變，ZIP 仍是 8 個檔案。

**發布步驟：**

1. 合併本 PR。
2. 核對 `develop-0.2` 的最新 commit 與 CI。
3. 以該 commit 執行 `prepare_alpha.py`，核對附件與 SHA-256。
4. 由維護者對該 commit 建立並推送 `v0.2.0-beta.1` 輕量 Tag。
5. 檢查 Actions、附件、Pre-release 標記與 Latest。

## v0.2.0-alpha.8（2026-12-31）

> 以下是發布前的準備紀錄。該版已於 2026-12-31 發布，Tag 由維護者推送到 `6b5ab77cfd8486531bee4842bf6c8d9b0a2ad618`；[發布流程](https://github.com/Clock1025/sa-legal-skills/actions/runs/52822883048)成功，附件、Pre-release 標記與 Latest 都已核對。

**狀態：** 準備時 Tag 與 Release 都不存在，Latest 為 v0.1.4。發布結果以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-alpha.8)為準。

**納入內容：**

- alpha.7 準備的全部內容，見下一節。準備本版時，alpha.7 的 Tag 尚未推送，可以直接發布本版。
- [PR #48](https://github.com/Clock1025/sa-legal-skills/pull/48)：DOCX 一律指定標楷體、寫出準用條文的連帶影響、不自行加編號，以及 Gemini 的實測結果。已合併。
- [PR #49](https://github.com/Clock1025/sa-legal-skills/pull/49)：核對修正總說明的條數，工作註記與推論只寫在回覆；補上重測與桌面版 Word 的結果。已合併。
- 本準備 PR：發布流程、版本說明與試用入口。不修改 Skill。

**與 alpha.7 的差別：** 發布流程與檢查步驟沒有改變，ZIP 仍是 8 個檔案。

**發布步驟：**

1. 合併本 PR。
2. 核對 `develop-0.2` 的最新 commit 與 CI。
3. 以該 commit 執行 `prepare_alpha.py`，核對附件與 SHA-256。
4. 由維護者對該 commit 建立並推送 `v0.2.0-alpha.8` 輕量 Tag。
5. 檢查 Actions、附件、Pre-release 標記與 Latest。

## v0.2.0-alpha.7（2026-12-31）

> 以下是準備紀錄。本版沒有發布，內容併入 alpha.8。

**狀態：** 準備時 Tag 與 Release 都不存在，Latest 為 v0.1.4。發布結果以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-alpha.7)為準。

**納入內容：**

- [PR #46](https://github.com/Clock1025/sa-legal-skills/pull/46)：交付前自我檢查、虛構案件範例、案件資料說明，以及 Claude 與 Muse 的比較。已合併。
- 本準備 PR：發布流程、版本說明與試用入口。不修改 Skill。

**與 alpha.6 的差別：** 發布流程與檢查步驟沒有改變，ZIP 仍是 8 個檔案。

**發布步驟：**

1. 合併本 PR。
2. 核對 `develop-0.2` 的最新 commit 與 CI。
3. 以該 commit 執行 `prepare_alpha.py`，核對附件與 SHA-256。
4. 由維護者對該 commit 建立並推送 `v0.2.0-alpha.7` 輕量 Tag。
5. 檢查 Actions、附件、Pre-release 標記與 Latest。

## v0.2.0-alpha.6（2026-12-31）

> 以下是發布前的準備紀錄。該版已於 2026-12-31 發布，Tag 由維護者推送到 `cbf14f7dfd5c124b5c9a4ac99bd0e8babe0866d7`；[發布流程](https://github.com/Clock1025/sa-legal-skills/actions/runs/52794990544)成功，附件、Pre-release 標記與 Latest 都已核對。維護者也審查了 Word 母版，可以發給受邀試用者。

**狀態：** 準備時 Tag 與 Release 都不存在，Latest 為 v0.1.4。發布結果以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-alpha.6)為準。

**納入內容：**

- [PR #44](https://github.com/Clock1025/sa-legal-skills/pull/44)：Word 長標題改用版面寬度計算換行，並已在 Word 重測。已合併。
- 本 PR：Word 模式由 `testing` 改為 `prerelease`，並更新發布流程、版本說明、試用入口與實測紀錄。除了狀態與試用說明，不修改操作規則。

**與 alpha.5 的差別：** 發布流程與檢查步驟沒有改變。ZIP 由 7 個檔案變成 8 個，多了 Word 模式檔。

**發布步驟：**

1. 合併本 PR。
2. 核對 `develop-0.2` 的最新 commit 與 CI。
3. 以該 commit 執行 `prepare_alpha.py`，核對附件與 SHA-256。
4. 由維護者對該 commit 建立並推送 `v0.2.0-alpha.6` 輕量 Tag。
5. 檢查 Actions、附件、Pre-release 標記與 Latest。

## v0.2.0-alpha.5（2026-12-30）

> 以下是發布前的準備紀錄。該版已於 2026-12-30 發布，Tag 由維護者推送到 `9f4491b04efcb38b74dd511b669ad41e91e33a1b`；[發布流程](https://github.com/Clock1025/sa-legal-skills/actions/runs/52782237008)成功，附件、Pre-release 標記與 Latest 都已核對。

**狀態：** 準備時 Tag 與 Release 都不存在，Latest 為 v0.1.4。維護者已同意拆分起草 Skill，並由協作者實測後再合併；發布本版仍要另外取得同意。發布結果以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-alpha.5)為準。

**納入內容：**

- [PR #42](https://github.com/Clock1025/sa-legal-skills/pull/42)：起草 Skill 拆成共用規則與各文件模式，並依狀態決定發布範圍。已合併。
- 本準備 PR：發布流程、版本說明與試用入口。START-HERE 與新手操作卡改為說明製作文件要提供兩個檔案。不修改 Skill。

**與 alpha.4 的差別：** 發布流程與檢查步驟沒有改變。ZIP 由 5 個檔案變成 7 個，多了 Google Docs 與 DOCX 的模式檔。Word 模式仍在測試，不在 ZIP 內。測試新增一項檢查：試用入口必須連到每一份可試用的模式檔，也不能連到測試中的模式。

**發布步驟：**

1. 合併本 PR。
2. 核對 `develop-0.2` 的最新 commit 與 CI。
3. 以該 commit 執行 `prepare_alpha.py`，核對附件與 SHA-256。
4. 由維護者對該 commit 建立並推送 `v0.2.0-alpha.5` 輕量 Tag。
5. 檢查 Actions、附件、Pre-release 標記與 Latest。

## v0.2.0-alpha.4（2026-12-30）

> 以下是發布前的準備紀錄。該版已於 2026-12-30 發布，Tag 由維護者推送到 `398183f97e82a5f3bfa231e4f5e0b7dcff5c4dbb`；[發布流程](https://github.com/Clock1025/sa-legal-skills/actions/runs/52736348590)成功，附件、Pre-release 標記與 Latest 都已核對。

**狀態：** 準備時 Tag 與 Release 都不存在，Latest 為 v0.1.4。維護者已同意先發布本版，再開始開發 Word 模式。發布結果以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-alpha.4)為準。

**納入內容：**

- [PR #38](https://github.com/Clock1025/sa-legal-skills/pull/38)：精簡三份 Skill，母版與排版規則只留在 `amendment-drafting`，並讓對照表各列都可跨頁。已合併。
- [PR #39](https://github.com/Clock1025/sa-legal-skills/pull/39)：DOCX 補上款目縮排、說明凸排與長標題換行，新增文件模式規則對照。已合併。
- 本準備 PR：發布流程、版本說明與試用入口。START-HERE 改為說明填母版一定要讀 `amendment-drafting`。不修改 Skill。

**與 alpha.3 的差別：** 流程與檢查都沒有改變，只更新版本。

**發布步驟：**

1. 合併本 PR。
2. 核對 `develop-0.2` 的最新 commit 與 CI。
3. 以該 commit 執行 `prepare_alpha.py`，核對附件與 SHA-256。
4. 由維護者對該 commit 建立並推送 `v0.2.0-alpha.4` 輕量 Tag。
5. 檢查 Actions、附件、Pre-release 標記與 Latest。

## v0.2.0-alpha.3（2026-12-30）

> 以下是發布前的準備紀錄。該版已於 2026-12-30 發布，Tag 由維護者推送到 `019ea343c0e10f50deeb7ee8bccd7978eb6cbdcf`；[發布流程](https://github.com/Clock1025/sa-legal-skills/actions/runs/52587074285)成功，附件、Pre-release 標記與 Latest 都已核對。

**狀態：** 準備時 Tag 與 Release 都不存在，Latest 為 v0.1.4。維護者收到母版副本的畫面後，同日同意合併與發布，並請協作者評估；協作者確認後執行。維護者沒有逐項做視覺驗收，所以版本說明仍列為尚未完成。發布結果以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-alpha.3)為準。

**納入內容：**

- [PR #35](https://github.com/Clock1025/sa-legal-skills/pull/35)：標楷體列印、凸排、長標題與改號底線。已合併。
- [PR #36](https://github.com/Clock1025/sa-legal-skills/pull/36)：母版副本實測後補上的表頭重複、短列跨頁與說明欄縮排。
- 本準備 PR：發布流程、版本說明、測試與試用入口。不修改 Skill。

**與 alpha.2 的差別：** 流程的來源檢查、封裝驗證與防止覆寫都保留。測試改為從 `prepare_alpha.py` 讀取版本，核對 workflow、版本說明、標題與入口文件是否一致。試用入口由固定 commit 改為固定 Tag。

**發布步驟：**

1. 合併 PR #36，再合併本 PR。
2. 核對 `develop-0.2` 的最新 commit 與 CI。
3. 以該 commit 執行 `prepare_alpha.py`，核對附件與 SHA-256。
4. 對該 commit 建立並推送 `v0.2.0-alpha.3` Tag。沿用 alpha.2 的輕量 Tag，因為這個流程已用它實際發布過。
5. 檢查 Actions、附件、Pre-release 標記與 Latest。

## v0.2.0-alpha.2（2026-10-16）

> 以下是發布前的準備紀錄。該版已於 2026-10-19 發布，附件與 Pre-release 標記由流程自動完成。

2026-10-16 核對：PR #33 已合併；develop-0.2 實際 HEAD 為 b52851e741052c1da009cb23068df73100b146b2，與使用者提供的 merge commit 一致。Alpha.2 Tag／Release 尚不存在；Latest 為 v0.1.4，正式 Tag 指向 6aa5c775d8ea011ea4b2380ef467591a6966070a。

本準備 PR 加入獨立 Alpha workflow、來源 gate／附件產生腳本及測試、繁中 notes 和發布前後皆成立的 START-HERE 發布狀態說明。三份核心 Skill 不變。完整操作與預設不發布行為見 [CI/CD](../ci-cd.md#v02-預發布流程alphabetarc)。

待使用者審查：流程的 PR 僅準備、日後精確 Alpha Tag push 才發布的條件及另行授權；準備 PR 不自行合併。PR 整合後須再次核對 develop-0.2 HEAD，選最終來源 SHA、重建並審查附件／SHA256SUMS.txt，再決定實際發布。現在對 b52851e 產生的候選只證明目前已整合內容可封裝，不是尚未合併的準備 PR 已成為發布來源；入口修正整合後 ZIP hash 會改變。

Google Docs 人工回報依 PR #33 及驗收索引記錄，未在本機重做；真正跨對話恢復、多人競爭、長篇全部頁面／不同裝置字型及跨模型表現尚未完整驗證，限封閉 Alpha。完整 Tag／Release 寫入流程尚未實測。

### 記憶庫待寫回摘要

本環境沒有 Google Drive 讀寫工具，無法讀取或更新「學聯會 AI 專案記憶庫｜三 Repo 共用」。以下是供授權環境寫回的交接摘要，並非宣稱記憶庫已更新：

- Repo：Clock1025/sa-legal-skills；PR #33 已合併到 develop-0.2（b52851e）；v0.2.0-alpha.2 本輪只準備，尚未建立 Tag／Release，未改 main／develop 或既有正式版。
- 新專用流程於 PR 只產生／驗證附件；只接受已整合 develop-0.2 的完整 SHA；Alpha 與 v0.1 Beta 的 origin/develop gate 分開。精確 Alpha Tag push 必須另獲明確授權，不標 Latest、不覆寫既有 Tag／Release。
- Notes、固定五檔 ZIP／SHA256SUMS 與人工驗收範圍一併審查；最終來源與 hash 在準備 PR 整合後重新確認。Google Docs 已知風險仍限封閉 2～3 人試用，沒有寄出邀請。
- 本次 PR 連結、commit、附件 hash 與實際測試／CI 結果以對應 GitHub 準備 PR 紀錄為準；讀取／寫回記憶庫仍待有權限的環境完成。


### 本地驗證結果

- 目前已整合的 b52851e：於獨立乾淨 checkout 透過新腳本成功跑完 Validator 與既有 121 tests，產出五檔 ZIP、SHA256SUMS.txt、SOURCE_COMMIT.txt、候選 notes；sha256sum --check 成功。此來源 ZIP hash 為 `e1681ea77d907d62784a00e7c39350c43eddf6dd577a6e70acbb68f9e60398f5`。
- 發布準備工作樹：Validator、全部 127 tests（原 121 加 6 個發布來源／觸發條件測試）及 diff check 通過；工作流程 YAML、各 shell step 的 bash -n 檢查通過。Alpha 不改既有 Beta／Stable workflow 或核心 Skill。
- 因修正入口發布狀態，準備工作樹 ZIP 預覽 hash 為 `4ef8bc273e535484a3cd1578ca10dd0b1fb40403b664e48ac3eed02410959829`。這是尚待整合／審查的候選內容，不把 feature SHA 當作已整合來源；合併準備 PR 後須再次核對最終來源及附件。
- 新流程 PR CI 會讀取其 develop-0.2 base 生成可下載的候選 artifact；PR 不進 publish job。Tag 發布／上傳等真實寫入未執行，沒有建 Tag 或 Release。後續另獲授權的精確 Alpha Tag push 才是發布觸發。
