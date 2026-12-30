---
mode: docx
status: prerelease
---

# DOCX mode

Use this file with [`amendment-drafting`](../SKILL.md); read that file first. Its legal rules, shared layout, template and underline rules all apply here. This file adds only what DOCX needs.

This mode generates a DOCX file, only when the user explicitly chooses it. To edit a document that people already have open, use Google Docs or Word mode instead.

## Text and fonts

- Use actual editable Word text, native Word tables and genuine underline formatting; never convert provisions or tables into images.
- Follow a supplied formal or institutional template's fonts and layout. Otherwise specify **標楷體** in the file, even when it is not installed in your environment: the font is taken from the computer that opens the file, not from yours. Use a fallback font only to render a preview, and do not write its name into the file. Specify another font only when the user says that the target computer has no 標楷體: first **全字庫正楷體**, then a font that displays Traditional Chinese correctly. Report the font specified in the file and the font used for the preview.
- When the font is installed, verify its actual family name with system font tools or font metadata. When generating DOCX through OOXML, `python-docx` or similar tools, set the East Asian font property (`w:eastAsia`) as well as the Western one, or Word may substitute another font.
- State whether a font was only **specified** or was **verified** in rendering, and never claim to have seen a font that the environment does not have. When rendering is available, check the Chinese font, bold, underline and table text, and that fonts caused no unwanted page breaks, overflow or clipping.
- Font selection is formatting, not a policy decision. Do not add or copy font files into the repository or this Skill package; point users to official download sources.

## 沒有正式範本時的預設版面

以下僅為無正式範本時的 fallback，不得凌駕使用者提供的正式範本。使用一致、可讀且不破壞法規層級的格式。不預設固定字級，但提案內文不小於 12 pt，對照表不小於 10 pt；放不下就增加頁數。

C = 該段落實際正文所使用的中文字型與字級之一個全形中文字寬（約 1 em），是版面基準，不是插入空白字元的指令。

共用縮排表在 DOCX 中的設定：

| 段落 | 左縮排 | 首行 |
| --- | --- | --- |
| 條號＋第一項 | C | 凸排 C |
| 第二項及後續無編號項 | C | 首行縮排 C |
| 款 | 2C | 凸排 C |
| 目 | 3C | 凸排 C |
| 提案「說明」的各點、對照表說明欄的分點 | C | 凸排 C |
| 沒有分點的說明欄 | 0 | 0 |

- C 依各該段落的字級計算；提案「說明」的各點以該段左側基準起算。表格內以儲存格內容區左界為縮排原點，不把儲存格內距算入 C。
- 無正式範本另有規定時，法規正文及修正條文對照表中的條文段落，段前與段後間距均設為 0 pt，行距設為 single／1.0；不得預設 1.5 倍行距或用空白行製造段落距離。此處 0 pt 指 paragraph spacing before／after，不等於強制單行距；但本 fallback 的行距為 single／1.0。正式範本優先。表格儲存格內的條文段落也適用此規則。
- 無正式範本另有規定時，Word 原生修正條文對照表的可見格線使用黑色（`#000000`）；OOXML 應明確指定 `w:color="000000"`，不得依賴 theme color 或應用程式預設灰色。正式範本優先。
- 優先使用 Word／OOXML 原生 paragraph indentation。環境支援時可用 character-based indentation；若工具只能使用 points／twips，依有效字級換算近似一個 em，並以實際渲染結果驗證。不得同時疊加互相衝突的 hanging、first-line、character 或 twips 設定；應確認 paragraph style 的繼承縮排與最終有效格式。

## 長表格分頁與文件品質驗證

- 每一條文的「修正條文｜現行條文｜說明」必須保留同一邏輯列與可追溯的來源版本／條次對應。長列跨頁不能省略、截斷、重複正文或把相鄰條文移入錯誤欄位；不得為了好看而刪字、合併不同項或改寫引文。
- 以 Word 原生標題列重複欄名（OOXML `w:tblHeader`），各列都允許跨頁分割。不得對任何一列或整張表套用 `w:cantSplit`、連鎖 `keepNext`／整段 `keepLines` 或固定 `exact` 列高，造成長文截斷、大片空白或無法合理換頁。檢查 style 繼承與最終有效屬性，不只直接格式。
- 固定且可讀的三欄欄寬、頂端對齊與可見格線應保持續頁欄位關係。重複的是標題列而非條文正文；長短差異造成的空白欄不代表內容遺失，不得塞入別條或重複原文補滿。若需人工續列，標明非正文續頁資訊，保留逐段來源映射並核對三欄重組後全文，不能任意切斷法律結構。
- 對照表來源、最終修正文字與逐條說明逐列比對；保留條→項→款→目獨立段落及既有縮排、中文標點、唯一 U+3000、原文保真、空白／未變動文字不加底線規則。格式調整不是實質修正，可能變更法意時依既有確認流程，不默認「技術修正」。
- 生成後從 DOCX 實際位元組提取各列／欄／段落文字與來源核對，檢查多條連續長文、兩側長度不等及長說明；確認無截斷、重複、錯位、版本混用及誤加底線。此結構／文字檢查不證明 Word 分頁、字型替代或視覺品質。
- 可渲染時實際逐頁檢查重複標題、跨頁接續、欄位、空白頁、clipping／overflow、段落階層及底線，核對中文字型實際套用與 fallback；記錄 DOCX/PDF 身分、renderer／版本、頁數、字型與檢查範圍。只有指定 East Asian font 不等於渲染已用該字型，不由單一平台推論跨平台一致。
- 分開回報 DOCX generation、OOXML／source fidelity、rendering、visual QA、font QA 與真人模型行為。沒有實際渲染／看圖則寫 **VISUAL QA: NOT TESTED**；局部檢查如實列 PARTIAL 與未驗項目，不能拿靜態規則或 CI PASS 冒充版面驗證。可在 Skill Feedback Package 的 outputs verification／limitations 附上同一份驗證紀錄。

交付前從完成的檔案讀回每個段落的左縮排與首行設定，包含對照表以外的段落，例如修正總說明與附帶說明的各點，逐段和上方的縮排表比對。換算成字數後，左縮排應該在 0 到 3 個字之間；超過就是單位換算錯誤，必須修正。實測時曾有 AI 把「第二項及後續無編號項」設成和「款」相同，使項看起來像沒有編號的款；也有 AI 沒有發現修正總說明的縮排放大了一萬多倍。

DOCX QA 若環境支援，核對條文段落 paragraph spacing before／after 為 0 pt、fallback line spacing 為 single／1.0；渲染後檢查不同項仍可區分、首行與續行縮排正確、款目階層未消失、說明各點凸排一字、長標題換行位置正確、表格內格式正常、換頁未破壞法規結構，以及新設縮排未以新增前置空白字元假裝實現。同時核對 underline、bold、East Asian font 與既有字型規則；若無法渲染，明確說明版面尚未驗證。既有原文含有的空白不得僅為 QA 而刪改。

可重建的虛構案例與開發者驗證方式見 [DOCX quality regression](../../../docs/regression/v0.1.4-docx-quality.md)。這些是 reference fixtures，不是有效法規、真人模型測試或正式文件引擎；Release ZIP 未含 docs 時，以上規則仍可獨立使用。
