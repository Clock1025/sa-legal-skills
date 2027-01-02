# 自動驗證與 Beta Pre-release

本流程只驗證來源與封裝契約，不判斷法律正確性、真人模型行為或 DOCX 視覺品質。

## v0.2 獨立開發線

v0.2.0-alpha.1 的 feature／後續 PR 僅指向專用 v0.2 整合分支，不指向 main 或 v0.1.x develop。既有 `develop` 與原擬 `develop/0.2` 因 Git ref 名稱衝突不能並存，因此已確認並建立 **`develop-0.2`**；v0.2 的 feature PR 以 `develop-0.2` 為 base，PR 與 push 均納入 CI。實際分支確認與驗證見 [開發紀錄](development/v0.2.0-alpha.1.md)。以下 main／develop 規則描述 v0.1.x，不適用於 v0.2 功能 PR。

本批不建立 Tag／Release，也不修改既有 v0.1.x 發布契約。v0.2 的 Alpha、Beta 與 RC 使用 [v0.2 預發布流程](#v02-預發布流程alphabetarc)，不使用檢查 origin/develop 的 v0.1 Beta 發布器。正式版使用 [v0.2 正式版流程](#v02-正式版流程)。

## 分支策略與固定版本

- `main` 保持 GitHub 預設分支與穩定主線，供一般使用者讀取；正式發布準備的合併仍需真人測試與人工審查。
- `develop` 是下一版本開發與 Beta 整合主線；一般功能分支 `feature/*` 或 `feat/*` 從最新 develop 建立，PR base 必須選 develop。
- 一般開發 PR 不得指 main；只有維護者審查後的正式發布準備才送 develop → main。CI 同時驗證兩者，不以粗略分支名稱 guard 阻擋合法發布。

main 可有已核准的 CI／文件等非 Skill 工程內容，與 Latest 正式 Release 的快照不完全相同。
若要固定正式版本，請使用 [v0.1.3 Release](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.1.3)
附件或明確指定 [v0.1.3 Skill 路徑](https://github.com/Clock1025/sa-legal-skills/blob/v0.1.3/skills/regulation-review/SKILL.md)，
不要把可移動的 main 或 Latest 連結當成固定版本識別。

一般開發的操作範例（工作樹有修改時先妥善保存，不重設或丟棄）：

```bash
git fetch origin refs/heads/develop:refs/remotes/origin/develop
git switch -c feat/my-change origin/develop
# 修改並執行下列測試，commit 後：
git push -u origin feat/my-change
gh pr create --base develop
```

本 Issue 的 migration PR 先由使用者獨立審查，再人工合併至 develop。
Issue #5 / PR #6 已改 base develop，無需取消或重作；待這次 CI 調整合併後，
在 develop 基準上重新確認 PR #6 的差異與新 Actions run，不能沿用先前 main 的 PASS。
本 Issue 不合併 PR #6、不將其改回 main。

## PR CI 與本機開發

PR 指向 `main` 或 `develop`（包含 fork PR）以及 push 到這兩個分支會執行 `.github/workflows/ci.yml`。
CI 僅有 `contents: read`，不使用 `pull_request_target` 或 secrets，不發布任何 Release。
全新 checkout 僅需 Bash、Git、Python 3 標準庫，從 repository 根目錄執行：

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

驗證必要檔案、Skill name/description/heading、入口引用與唯一 canonical prompt 標題；
實際執行既有打包腳本，核對 ZIP 只有預期的檔案（五個基本檔案、Word 母版，加上可發布的[文件模式](development/document-modes.md#狀態與發布包)）、來源位元組、CRC 及解壓內容。
刪除前次 ZIP 後各自打包兩次，核對 SHA-256 一致。測試涵蓋缺 Skill、名稱或入口錯誤、
錯誤 ZIP 內容／檔案清單／格式、故障打包腳本、非法 tag、未合併 commit 及錯誤 checkout。
任何失敗皆 non-zero exit。ZIP 位於既有 ignored `sa-legal-skills.zip`；測試使用自動清理的暫存目錄。
Git 測試的 synthetic tags 只存在於暫存 Git fixture，不建立或推送專案版本 tag。

## Beta 前人工驗收

[驗收操作與矩陣](acceptance/model-regression.md)、[證據紀錄範本](acceptance/record-guide.md)及
[Beta 前清單](acceptance/beta-checklist.md)供維護者獨立驗收。離線檔案完整性／CI PASS 不等於真人模型或 DOCX 視覺 PASS。
這些是建議與證據管理，不新增自動發布閘門或授權；原有 workflow 不讀這些紀錄自動放行。
測試scope與限制接受、最終 Tag／Release 授權仍由使用者明確決定。

## Beta 發布閘門

本節只適用於 v0.1.x。v0.2 的 Beta 見 [v0.2 預發布流程](#v02-預發布流程alphabetarc)。

經獨立審查合併到 develop、確認想測試的版本與人工驗收範圍後，維護者才另外授權建立 Beta tag。
Beta 必須取自包含本次新版 workflow 的 develop commit；main 上的舊 CI/CD 不由這個 PR 覆寫。
不必先將功能合併到 main。本次分支策略遷移不建立 tag、不發布 Beta、不修改正式 `v0.1.3`。
只接受 `v<major>.<minor>.<patch>-beta.<n>`，各數字不接受多餘前導零，例如 `v0.1.4-beta.1`。
不支援 `workflow_dispatch`，不自動生成 tag，不接受 rc 或 stable。

`v0.1.*-beta.*` tag push 觸發 `.github/workflows/beta-release.yml`。GitHub 的 tag glob 只是初步篩選；
read-only validation job 再以完整正規式拒絕非法名稱，確認 checkout HEAD 等於 tag commit、
且 commit 已在 `origin/develop` 可核對歷史，然後在該 commit 重跑上述兩個指令的全部檢查。
任何失敗都不進入 publish job。develop 歷史需完整，checkout 使用 `fetch-depth: 0` 取得完整歷史與遠端分支 refs。
缺少或無效的 `origin/develop` ref、shallow checkout 都明確 FAIL；不退回 main 或跳過 gate。

只有 publish job 使用 `contents: write`。它下載本次驗證產物，重驗 SHA-256，
使用既存 tag 建立明確 `--prerelease --latest=false` 的 Release。
Actions 使用內建 `GITHUB_TOKEN`，不需要另外提供個人 token。
同 tag 工作流以 concurrency 序列化；若 Release 已存在，明確 FAIL 並拒絕覆寫。
若 API 檢查失敗也停止，不把查詢錯誤誤認為 Release 不存在。
若建立 Release 或上傳附件中途失敗，需人工檢查及清理該 Beta Release 後再重跑；
不得刪改 stable Release。這是保守的失敗策略，不能把重跑拒絕當成成功。

建立 Beta tag 的步驟只供維護者在未來另行授權後操作，本次不執行：先 fetch 最新 develop，
選定已整合且包含新版 workflow 的 commit，人工確認版本名稱與測試範圍；建立
`vM.m.p-beta.n` tag 指向該 commit，再只推送該 tag。不要使用未整合 feature commit，
不要移動、刪除或覆寫既存版本 tag。tag push 才執行發布 workflow，分支 PR 不會發布。

## 人工正式發布與建議保護

真人模型測試、必要 DOCX 驗收及人工審查完成後，維護者才將 develop 中已核准內容
送 PR 合併到 main，另經人工授權建立正式版本 tag／Release。本流程不實作自動 stable release。
保留預設分支 main；現有 v0.1.3 tag、Release 與附件不動。

本 PR **未設定或驗證啟用** GitHub Rulesets、Branch Protection 或 Tag Protection。
上述 PR base 約定是流程約束，不是實質 GitHub 權限保護。
建議維護者另行檢閱設定：main/develop 要求 PR 審查與必要 CI、限制繞過與 force push，
main 限制未經審查的合併；版本 tag 限授權維護者建立並禁止移動／刪除。
設定 required checks 前確認 develop 新版 CI 已會執行，以免要求不存在的 check。
這些是手動設定建議，本次不要求 admin 權限或修改 security settings。

## 附件與失敗重跑

在 Actions 的 run/jobs 查看全部 validation 通過後，到 Releases 確認版本顯示 **Pre-release**，
沒有標為 Latest，附件包含 `sa-legal-skills.zip` 與 `SHA256SUMS.txt`。下載兩份到同一目錄後執行：

```bash
sha256sum --check SHA256SUMS.txt
```

預期 ZIP 內容固定為 START-HERE.md、LICENSE 與三份 `skills/<name>/SKILL.md`。
失敗時先閱讀該 job log，修正可重現問題。PR 修改後 push 會觸發新 CI；暫時性 runner 問題可在
Actions run 選 **Re-run failed jobs**。Beta 如需程式修正，先送 PR 至 develop 並經人工合併，再由維護者另行授權新 Beta tag；
不要移動既存 tag。驗證產物保存 7 天，逾期需重新執行完整 workflow。

Release Notes 明列 `AUTOMATED CHECKS: PASS` 與具體檢查，以及
`REAL-MODEL BEHAVIOR: NOT TESTED / UNVERIFIED`。
歷史 v0.1.3 的 5/5、17/17、31/31 不屬於這次 executable tests，也沒有被 Actions 重跑。
靜態或封裝 PASS 不代表模型、法律內容、DOCX 或字型／視覺品質 PASS。
穩定版仍需另外人工核准與發布，不由這套 workflow 建立。

實際 GitHub Release 建立、附件上傳、Latest 狀態及重跑拒絕行為在本次交付為
**NOT LIVE-TESTED**；未建立任何專案 Beta tag 或 Release。

## v0.2 正式版流程

正式版由 `.github/workflows/stable-release-v0.2.yml` 發布，只能在 `main` 手動執行，推送 commit 或 Tag 都不會觸發。目前設定的版本是 `v0.2.1`。

1. 準備 PR 同時更新流程裡的版本與 Release 標題、`docs/releases/` 的版本說明與 `titles.json`，以及 `FOR-AI.md`、START-HERE、[新手操作卡](first-time-user.md)和[進階使用](choose-files.md)的版本。
2. 完成必要的真人驗收，寫進該版的驗收紀錄，例如 [v0.2.1](acceptance/v0.2.1-stable.md)。新模式要放進正式版時，把模式檔的 `status` 改為 `accepted`。
3. 讀回 Google 文件的[公開母版](development/document-modes.md#公開母版)，確認內容沒有改變，而且其他人只能檢視和複製。
4. `develop-0.2` 以 PR 合併到 `main`，確認 `main` 的 CI 通過。
5. 由維護者或經維護者授權的協作者，在 GitHub 的 Actions 頁面選「Stable Release v0.2.1」，按「Run workflow」，分支選 `main`，並輸入 `v0.2.1` 確認。
6. 檢查發布頁、附件與 Latest，再更新[網站](#網站)。

流程只接受 `main` 最新的 commit，會重跑全部測試，並以 `python3 scripts/validate.py --channel stable` 打包：只放 `accepted` 的模式。發布前若已有同名 Tag 或 Release（包含草稿）就停止。通過後，對該 commit 建立 Tag 與草稿、下載附件逐位元組比對，最後才公開並設為 Latest。中途失敗時保留現況，由維護者判斷，不自動刪除 Tag 或 Release。

固定版本的連結使用正式版 Tag，發布前無法開啟，所以合併到 `main` 後要盡快發布。`tests/test_stable_release.py` 會檢查流程、版本說明、入口連結與打包內容是否一致。

## 網站

[網站](https://clock1025.github.io/sa-legal-skills/)是一般使用者的入口。`scripts/build_site.py` 把 `FOR-AI.md`、三份 Skill 和 `accepted` 的模式檔合成三頁規則與三個規則檔。能讀完整個網頁的 AI 用網頁，其他 AI 用檔案，見[實測結果](acceptance/v0.2.1-stable.md)；`website/` 是版面與文字的來源。成品放在 `website` 分支，由 GitHub Pages 發布：Settings → Pages 的 Source 是 Deploy from a branch，Branch 是 `website`，資料夾是 `/ (root)`。只有維護者能改這項設定。

- **更新時機：** 正式版發布後才更新，網站只放最新的正式版。
- **更新方式：** 在該版 Tag 執行 `python3 scripts/build_site.py --output <新資料夾>`，把成品提交到 `website` 分支。不直接修改這個分支，也不 force push。
- **測試版：** 加上 `--draft`，每一頁都會標示測試中。
- **不放進 Actions：** 用內建的 `GITHUB_TOKEN` 推送時，GitHub 不會重新產生網站，所以由協作者推送。
- **重新測試：** 有些 AI 會讀到快取的舊頁面。更新後再測時，在網址後面加上 `?v=2` 之類的參數。

`tests/test_website.py` 會檢查每一頁的規則是否和原始檔逐字相同、沒有放進試用中的模式、沒有載入外部資源，以及首頁和 GitHub 首頁給 AI 的說明是否一致。

## v0.2 預發布流程（Alpha、Beta、RC）

同一套流程用於 v0.2 的 Alpha、Beta 與 RC，檔名沿用 alpha。目前設定的版本是 `v0.2.0-beta.1`，是否已發布以[發布頁](https://github.com/Clock1025/sa-legal-skills/releases/tag/v0.2.0-beta.1)為準。`v0.2.0-alpha.2` 於 2026-10-19、`v0.2.0-alpha.3` 至 `v0.2.0-alpha.5` 於 2026-12-30、`v0.2.0-alpha.6`、`v0.2.0-alpha.8` 與 `v0.2.0-beta.1` 於 2026-12-31 依同一流程發布，prepare 與 publish 都成功，Latest 維持 v0.1.4。`v0.2.0-alpha.7` 沒有發布，內容併入 alpha.8。

### 準備下一個預發布版

每一版都要另開準備 PR，並同時更新：

1. `scripts/prepare_alpha.py` 的 `TAG`。
2. `.github/workflows/alpha-v02.yml` 的觸發 Tag、發布條件、附件名稱與 Release 標題。
3. `docs/releases/` 的版本說明與 `titles.json`。
4. START-HERE 與新手操作卡的固定版本連結，包含起草時要一併讀取的模式檔；另更新 README 與文件導覽的試用說明。

`tests/test_alpha_release.py` 會檢查前三項，`tests/test_stable_release.py` 會檢查兩份入口文件使用同一個已設定的版本，遺漏時測試失敗。入口文件用 Tag 連到 Skill，發布前連結無法開啟，所以準備 PR 合併後應盡快完成發布。

### 流程與安全條件

`.github/workflows/alpha-v02.yml` 在此準備 PR 更新時只驗證並保存候選附件，來源固定為 PR 當次的 develop-0.2 base SHA；不發布 feature-only 內容、不建立 Tag。真正發布僅接受日後經使用者另行明確授權推送的精確 `v0.2.0-beta.1` Tag，來源為 Tag commit，且必須在 origin/develop-0.2 歷史中。v0.1 的 Beta workflow 只接受 `v0.1.*-beta.*` Tag，不會被 v0.2 的 Tag 觸發；v0.1 的 Stable workflow 保持原樣。v0.2 的預發布版不使用 v0.1 Beta 的 origin/develop 閘門。

選用 Tag 觸發是因為本專案預設分支為 main，而 workflow_dispatch 的手動入口有預設分支可用性限制；不為啟用此流程而更動 main。此 PR 一律只走讀取權限的 prepare job；publish job 必須為本 repo 的精確預發布 Tag push 且 prepare 成功，才有 contents:write。

腳本要求完整歷史、checkout HEAD 精確等於完整 40 字來源 SHA、來源乾淨且已整合 develop-0.2。PR 的 workflow／notes 來自該 PR 的 merge checkout，ZIP 則來自已整合的 base；這是可審查的舊 base 候選，不是 PR 已合併。準備 PR 另行審查並獲授權合併後，須重新核對 develop-0.2 HEAD、以最終整合 commit 重建附件／hash，確認後再另外授權建立 Tag，不能在本輪做。

Actions artifact 保存 7 天，包含 sa-legal-skills.zip、SHA256SUMS.txt、SOURCE_COMMIT.txt、RELEASE-NOTES.md；前兩檔才是 Release 附件。本地可對獨立、乾淨的已整合 checkout 執行：

```bash
python3 scripts/prepare_alpha.py --source /path/to/integrated-checkout --commit FULL_SHA --output /tmp/fresh-alpha-candidate
```

來源未整合即拒絕，不得改正式 ref 來通過驗證。`scripts/validate.py` 核對固定的封裝檔案，並保留 v0.1 Beta 契約，v0.2 不呼叫 --beta-tag。

未來授權的 Tag push 經 prepare 後，publish job 重驗 checksum／來源 SHA、拒絕已存在 Release（包括 Draft，查詢非 404 也拒絕），核對已存在 Tag 的 peeled commit，建立 `--draft --prerelease --latest=false`，下載並逐位元組核對兩份附件後才公開 Pre-release，仍為 `--latest=false`，再確認既有 Latest 沒有替換。不建立／移動 Tag、不使用 stable --latest、不覆寫既有正式版本。

若上傳／發布中途失敗，停止並保留狀態；不盲目重跑、不自動刪除 Tag／Release，由維護者判斷殘留。每一版是否發布成功，以該次 Actions 與 Release 頁面為準；來源 gate／YAML／prepare CI 通過不代表已建立 Tag、上傳附件或公開發布。
