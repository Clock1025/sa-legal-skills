# 文件模式

起草提案有三種文件模式：Google Docs、Word、DOCX。三種模式共用同一套法律規則，但分開撰寫、測試、驗收與發布，不需要相同進度。

## 檔案分工

| 檔案 | 內容 |
| --- | --- |
| [`amendment-drafting/SKILL.md`](../../skills/amendment-drafting/SKILL.md) | 各模式共用：法律規則、縮排字數、填母版的原則、底線與理由寫法 |
| [`modes/google-docs.md`](../../skills/amendment-drafting/modes/google-docs.md) | 複製母版、條件寫入、原生設定、用瀏覽器列印 PDF |
| [`modes/word.md`](../../skills/amendment-drafting/modes/word.md) | 直接編輯開著的 Word 文件：套用樣式、保護他人修改、交付前檢查 |
| [`modes/docx.md`](../../skills/amendment-drafting/modes/docx.md) | 產生獨立 DOCX 檔：字型、母版版面與樣式、檔案檢查 |
| [`assets/proposal-template.docx`](../../skills/amendment-drafting/assets/proposal-template.docx) | 公開的空白 Word 母版，DOCX 與 Word 模式共用 |

製作正式文件時，AI 要讀兩份：`SKILL.md` 和這次使用的模式檔；做 DOCX 時再加上 Word 母版。只在對話中討論或寫條文時，讀 `SKILL.md` 就夠了。審查與改革兩個 Skill 遇到正式提案時，會先要求讀這兩份。

## 狀態與發布包

每個模式檔開頭的 `status` 決定它會不會進發布包。目前狀態以各檔案為準。

| status | 意思 | Alpha／Beta／RC | 正式版 |
| --- | --- | --- | --- |
| `testing` | 還在實測 | 不放 | 不放 |
| `prerelease` | 可以試用 | 放 | 不放 |
| `accepted` | 維護者驗收通過 | 放 | 放 |

變更狀態的步驟：

1. 完成該模式的驗收並留下紀錄。改為 `accepted` 必須由維護者確認。
2. 修改模式檔開頭的 `status`，以及 `SKILL.md` 模式表的同一列。
3. 執行 `python3 scripts/validate.py` 與全部測試。兩處不一致時會失敗。

`bash scripts/package-release.sh` 預設產生預發布包，加上 `stable` 則只放 `accepted` 的模式。沒有任何模式達到 `accepted` 時，正式版打包會停止。發布步驟見 [v0.2 正式版流程](../ci-cd.md#v02-正式版流程)。

## 公開母版

使用者沒有提供母版時，AI 一律使用本專案的公開空白母版。維護者於 2026-12-31 同意公開，先前測試用的母版仍然不公開。

| 用途 | 位置 | 誰可以修改 |
| --- | --- | --- |
| Google 文件 | [學生議會關係文書母版](https://docs.google.com/document/d/1TYdBxb17cW9CVYCr-OYX53Kb3vx9dtbsyTnq2RNr2Wk/edit) | 只有擁有者，由協作者保管；其他人只能檢視和複製 |
| DOCX 與 Word | [`assets/proposal-template.docx`](../../skills/amendment-drafting/assets/proposal-template.docx) | 以 PR 修改 |

- **兩份要一致。** 修改版面時，Google 文件、Word 母版和模式檔的數值要一起改。`tests/test_public_template.py` 會核對 Word 母版、模式檔與連結；Google 文件的內容無法自動檢查，發布前要讀回比對。
- **已發布的母版不要改。** 舊版本會一直連到同一份 Google 文件。需要新設計時另建一份，在下一版更換連結，舊的那份保留。
- **只能是空白的。** 不放案件、姓名或其他私人資料。用 Word 另存母版會寫入姓名，`scripts/validate.py` 會拒絕這種檔案。
- **其他母版與副本不公開。** 使用者自己的母版、測試副本的連結與文件 ID，都不寫進本 repo。

## 修改規則時

- 各模式都適用的規則只寫在 `SKILL.md`，不在模式檔重複。
- 縮排字數以 `SKILL.md` 的縮排表為準。修改時同步更新三個模式檔的換算值與 Word 母版的樣式，測試會核對各處是否一致。
- 工具專用的名稱、數值與限制只寫在該模式檔。

## 三種模式的差別

條、項、款、目、說明分點與長標題的版面規則完全相同，下表只列出不同的部分。

| 項目 | Google Docs | Word | DOCX |
| --- | --- | --- | --- |
| 縮排怎麼設定 | 換算成 pt | 優先套用母版的段落樣式，沒有樣式才設定縮排 | 和 Word 相同；沒有樣式時換算成一個字寬 C |
| 表頭重複 | `pinTableHeaderRows` | 表格的標題列數 | `w:tblHeader` |
| 字型 | 標楷體 | 依母版樣式 | 標楷體；AI 的環境沒有安裝時也照樣指定 |
| 字級與行距 | 依母版 | 依母版 | 依母版 |
| 紙張與邊界 | 可以讀回 | 網頁版外掛讀不到，要請使用者確認 | 由產生的檔案設定 |
| PDF | 用瀏覽器列印 | 桌面版 Word 直接另存 | 依執行環境 |
| 避免覆蓋他人修改 | 版本不符就拒絕寫入 | 無法拒絕，只能寫入前重讀、只改必要的字 | 不適用，另外產生檔案 |
| 逗號、分號、冒號在行首 | 可能出現 | 桌面版 Word 實測沒有出現 | 依開啟檔案的軟體 |

## 實測紀錄

- **Google Docs：** [母版人工驗收案例](../acceptance/google-docs-template.md)與[排版實測](google-docs-typography.md)。拆分後的檔案已在新對話[實測通過](../acceptance/google-docs-template.md#新對話實測2026-12-30拆分後的-skill)，AI 會自行讀取模式檔。
- **Word：** [Issue #41](https://github.com/Clock1025/sa-legal-skills/issues/41)。前兩次實測使用拆分前的共用規則，模式檔依實測結果寫成。第三次用模式檔重做一份新案件：文字、引用、底線、樣式與跨頁都正確，但長標題的第一行多擠進一個字。原因是模式檔叫 AI 用表格寬度推算版面寬度。改正規則後，AI 在同一份文件重算縮排，標題換行正確，其他內容完全沒有改變。v0.2.0-alpha.6 起開放試用。
- **DOCX：** AI 在同一次新對話實測中產生 DOCX，內容與 Google 文件逐字相同，版面設定符合規則；用桌面版 Word 開啟並另存 PDF，標楷體、縮排、標題換行、表頭與跨頁都正確。沒有母版時的預設版面，另以 Claude、Muse 與 Gemini 各測一次，結果見[不同 AI 的比較](../platforms/model-compatibility.md#v020-alpha6同一份虛構案件不同-ai2026-12-31)與[Gemini 的第一次交付](../platforms/model-compatibility.md#v020-alpha7gemini-的第一次交付2026-12-31)。更早以測試程式產生一份虛構 DOCX，以 LibreOffice 轉成 PDF 量測。提案說明（14 pt）續行內縮 14 pt；對照表（12 pt）的款為 12／24 pt、目為 24／36 pt、說明欄分點為 0／12 pt；25 字的標題在「修正草案對照表」之前換行，左右縮排各 32.64 pt。測試字型為 Noto Serif CJK TC。

**尚未驗證：** ChatGPT 等其他 Word 外掛、沒有段落樣式的 Word 母版、以及兩人同時改同一句。正式版之前的項目見[驗收紀錄](../acceptance/v0.2.0-stable.md)。
