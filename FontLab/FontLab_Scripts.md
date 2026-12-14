# FontLab 9 Python Scripts

A collection of Python 3.11 + PythonQt automation scripts for **FontLab 9**, designed to streamline anchor management, diacritic construction, guideline placement, and stem inspection across single- and multi-master fonts.

**Author:** Stefan Peev ([https://github.com/StefanPeev](https://github.com/StefanPeev))

---

## Table of Contents

1. [Overview & Script Index](#overview--script-index)
2. [Requirements](#requirements)
3. [Installation](#installation)
4. [Scripts Documentation](#scripts-documentation)
   - [1. Add Anchor to Selected Glyphs](#1-add-anchor-to-selected-glyphs)
   - [2. Add Center Vertical Guideline (`width/2`)](#2-add-center-vertical-guideline-width2)
   - [3. Adjust Anchors (FontLab 9)](#3-adjust-anchors-fontlab-9)
   - [4. Anchor Names (FontLab 9)](#4-anchor-names-fontlab-9)
   - [5. Build Combining Diacritical Marks (FontLab 9)](#5-build-combining-diacritical-marks-fontlab-9)
   - [6. Compare Two Open Fonts (FontLab 9)](#6-compare-two-open-fonts-fontlab-9)
   - [7. Convert SVG and Expand Strokes (FontLab 9)](#7-convert-svg-and-expand-strokes-fontlab-9)
   - [8. Italicize Selected (FontLab 9)](#8-italicize-selected-fontlab-9)
   - [9. Missing Script Glyphs and Language Coverage (FontLab 9)](#9-missing-script-glyphs-and-language-coverage-fontlab-9)
   - [10. Select Glyphs by Anchor (FontLab 9)](#10-select-glyphs-by-anchor-fontlab-9)
   - [11. Select Glyphs from File](#11-select-glyphs-from-file)
   - [12. Stem Finder Pro (FontLab 9)](#12-stem-finder-pro-fontlab-9)
   - [13. OpenType Feature Auditor (FontLab 9)](#13-opentype-feature-auditor-fontlab-9)
5. [License & Disclaimer](#license--disclaimer)

---

## Overview & Script Index

| Script Name | File | Purpose | Scope |
| :--- | :--- | :--- | :--- |
| [**Add Anchor to Selected Glyphs**](#1-add-anchor-to-selected-glyphs) | `Add_Anchor_to_Selected_Glyphs_FL9.py` | Adds or updates named anchors with fixed/relative alignment, metric snapping, and italic angle compensation. | Current or All Masters |
| [**Add Center Vertical Guideline (`width/2`)**](#2-add-center-vertical-guideline-width2) | `Add_Center_Vertical_Guideline_FL9.py` | Places a dynamic `width/2` local vertical guideline on selected glyphs, skipping duplicates. | Active Layer |
| [**Adjust Anchors (FontLab 9)**](#3-adjust-anchors-fontlab-9) | `Adjust_Anchors_FL9.py` | Interactive dialog with nudge buttons and keyboard shortcuts (`±1`, `±5`, `±20`) for real-time anchor tuning. | All Masters |
| [**Anchor Names (FontLab 9)**](#4-anchor-names-fontlab-9) | `Anchor_Names_FL9.py` | Audits base glyphs across masters (skipping composites) and copies missing anchors into remaining masters. | All Masters |
| [**Build Combining Diacritical Marks (FontLab 9)**](#5-build-combining-diacritical-marks-fontlab-9) | `Build_Combining_Diacritical_Marks_FL9.py` | Generates or updates zero-width combining marks (`U+0300`–`U+036F`) from spacing marks as italic-centered Element References. | All Masters |
| [**Compare Two Open Fonts (FontLab 9)**](#6-compare-two-open-fonts-fontlab-9) | `Compare_Two_Open_Fonts_FL9.py` | A Python script for **FontLab 9** that compares the glyph sets of two currently open fonts and generates a clean, structured text report of the missing glyphs in each font. |  |
| [**Convert SVG and Expand Strokes (FontLab 9)**](#7-convert-svg-and-expand-strokes-fontlab-9) | `Convert_SVG_and_Expand_Strokes_All_Masters_FL9.py` | A Python automation script for **FontLab 9** that converts placed SVG artwork into editable contours, ungroups elements, expands live strokes across all masters for selected glyphs, and closes the active glyph tab when finished. |  |
| [**Italicize Selected (FontLab 9)**](#8-italicize-selected-fontlab-9) | `Italicize_Selected_FL9.py` | A Python script for **FontLab 9** that automates slanting selected glyphs with optical curve handle compensation, exact Bézier extreme node insertion, anchor shifting, and multi-master support via a native Qt dialog. | All Masters |
| [**Missing Script Glyphs and Language Coverage (FontLab 9)**](#9-missing-script-glyphs-and-language-coverage-fontlab-9) | `Missing_Script_Glyphs_FL9.py` | A Python script for **FontLab 9** that checks Unicode script coverage and European Latin, Cyrillic, and Greek orthography language support in your open font, listing every missing character by Unicode codepoint and glyph name with an option to automatically generate red-marked empty glyph slots. |  |
| [**Select Glyphs by Anchor (FontLab 9)**](#10-select-glyphs-by-anchor-fontlab-9) | `Select_Glyphs_by_Anchor_FL9.py` | Filters and previews glyphs by anchor presence/absence and selects or opens them in a Glyph Window. | Active or All Masters |
| [**Select Glyphs from File**](#11-select-glyphs-from-file) | `Select_Glyphs_from_File_FL9.py` | A Python script for **FontLab 9** (also compatible with FontLab 7 & 8) that opens a native system file picker dialog to load a `.txt` or `.csv` list of glyph names and selects all matching glyphs in the active Font window. | Active or All Masters |
| [**Stem Finder Pro (FontLab 9)**](#12-stem-finder-pro-fontlab-9) | `Stem_Finder_Pro_FL9.py` | Locates straight and curved stems matching a target width `± tolerance`, highlights nodes, and opens matched glyphs. | Active or All Masters |
| [**OpenType Feature Auditor (FontLab 9)**](#13-opentype-feature-auditor-fontlab-9) | `Stem_Finder_Pro_FL9.py` | A native PythonQt diagnostic and linting tool for **FontLab 9** that audits OpenType Feature (`.fea`) code, scores code quality from `0` to `100`, detects common compilation or logic bugs, and suggests class optimizations through a floating UI window. | - |

---

## Requirements

* **FontLab 9** (with built-in Python 3.11 and `PythonQt` enabled)
* **macOS** or **Windows**
* No external third-party Python libraries required.

---

## Installation

1. Download the desired `.py` script(s) from this repository.
2. Locate your FontLab 9 `Scripts` directory:
   * Via FontLab menu: **Scripts > Open Scripts Folder** (or **Help > Open User Data Folder**, then open the **`Scripts`** subfolder).
   * **macOS default:** `~/Library/Application Support/FontLab/FontLab 9/Scripts/`
   * **Windows default:** `%APPDATA%\FontLab\FontLab 9\Scripts\`
3. Copy the `.py` file(s) into the **`Scripts`** folder (or a custom subfolder inside it).
4. In FontLab 9, choose **Scripts > Update / Rescan Scripts** (or restart FontLab).
5. Launch any installed tool from the **Scripts** menu.

*(Alternatively, paste any script's code into **Window > Panels > Scripting** and click **Run**.)*

> **Note:** Always save a backup copy of your font project (`File > Save Font As...`) before running batch modification scripts.

---

## Scripts Documentation

### 1. Add Anchor to Selected Glyphs

**File:** `Add_Anchor_to_Selected_Glyphs_FL9.py`

Adds or updates a named anchor on all selected glyphs across the current master or all masters, with fixed or relative X/Y alignment, vertical font metric snapping, italic angle compensation, and persistent dialog settings.

#### Features
* **Flexible Horizontal Alignment (X):**
  * **Fixed X:** Places the anchor at an exact horizontal coordinate.
  * **Advance Width / 2:** Centers the anchor horizontally within each glyph's advance width (plus optional offset).
  * **Bounding Box Center:** Centers the anchor on the glyph's outline bounding box (falling back to `Advance Width / 2` if empty).
* **Italic Angle Compensation:** Shifts the X coordinate along each master's `italicAngle` (`y * tan(-italicAngle)`).
* **Vertical Metric Snapping (Y):** Places the anchor at a **Fixed Y** coordinate or relative to **Baseline (0)**, **x-Height**, **Cap Height**, **Ascender**, or **Descender** with a custom offset.
* **Multi-Master & Overwrite Control:** Apply to **Current Master** or **All Masters**, and toggle **Skip if anchor already exists**.
* **Auto-Layer Protection:** Automatically ignores auto-layers so generated components are not disrupted.
* **Persistent Preferences:** Saves your last-used parameters to a temporary JSON file (`fl9_add_anchor.json`) between runs.

#### Usage
1. Select one or more glyphs in the **Font Window** (or open a glyph in the **Glyph Window**).
2. Run **Scripts > Add Anchor to Selected Glyphs**.
3. Enter the **Anchor Name** (e.g., `top`, `_top`, `bottom`, `_bottom`), choose horizontal and vertical alignment/offsets, and set master/skip options.
4. Click **OK**. A summary of added, updated, and skipped anchors is printed in **Window > Panels > Output**.

---

### 2. Add Center Vertical Guideline (`width/2`)

**File:** `Add_Center_Vertical_Guideline_FL9.py`

Adds a dynamic local vertical guideline with the expression `"width/2"` to the active layer of all selected glyphs, automatically skipping glyphs that already contain one.

#### Features
* **Dynamic Expression Binding:** Sets `guide.expression = "width/2"` and binds layer dependencies so the guideline automatically moves whenever the glyph's advance width changes.
* **Duplicate Prevention:** Checks existing layer guidelines and skips any glyph that already has a `"width/2"` guideline.
* **Smart Selection Fallback:** Operates on glyphs selected in the **Font Window**, or falls back to the currently active glyph in an open **Glyph Window**.

#### Usage
1. Select glyphs in the **Font Window** or open a glyph in the **Glyph Window**.
2. Run **Scripts > Add Center Vertical Guideline (width/2)**.
3. The script adds the local guideline, refreshes the canvas, and reports the count of updated glyphs in **Window > Panels > Output**.

---

### 3. Adjust Anchors (FontLab 9)

**File:** `Adjust_Anchors_FL9.py`

An interactive non-modal dialog for precision coordinate tuning of anchors in FontLab 9, featuring directional nudge buttons, keyboard shortcuts, live canvas updates, and full rollback on Cancel.

#### Features
* **Glyph & Anchor Filtering:** Lists all glyphs containing anchors with a dropdown filter to isolate specific anchor names across the font.
* **Multi-Master Switching:** Switch between font masters via radio buttons while inspecting or nudging anchors.
* **Directional Nudge Pad & Shortcuts:**
  * **Arrow keys / buttons:** `±1` unit
  * **Shift + Arrow keys / buttons:** `±5` units
  * **Ctrl + Left/Right / buttons:** `±20` units
* **Live Coordinate Tracking:** Displays **Original**, **Shift (delta)**, and **Final** X/Y coordinates while syncing live with the Glyph canvas and FontLab's **Anchors** panel.
* **Safe Commit / Cancel:** Clicking **OK** commits all pending changes; clicking **Cancel** restores every modified anchor to its original coordinates.

#### Usage
1. Open a font containing anchors and run **Scripts > Adjust Anchors (FontLab 9)**.
2. Filter by anchor name if desired, select a **Glyph**, **Master**, and **Anchor**.
3. Use the on-screen nudge buttons or keyboard shortcuts to adjust coordinates in real time.
4. Click **OK** to keep changes or **Cancel** to revert all edits.

---

### 4. Anchor Names (FontLab 9)

**File:** `Anchor_Names_FL9.py`

Ensures consistent anchor sets across all masters in a font by scanning all base glyphs, copying missing anchors from existing masters, and selecting every modified glyph for manual adjustment.

#### Features
* **Automatic Composite Skipping:** Detects and ignores composite glyphs (glyphs containing components or referenced elements) in any master so only base glyphs are modified.
* **Cross-Master Anchor Synchronization:** Builds a union of all anchor names present across every master and copies missing anchors into the remaining masters using the first available coordinates.
* **Smart Font Window Selection:** Automatically selects all modified base glyphs in the Font Window upon completion for quick visual inspection and manual positioning.
* **Detailed Console Logging:** Prints a clear summary of checked masters, added anchors per master, skipped composite count, and modified glyphs to **Window > Panels > Output**.

#### Usage
1. Open a multi-master font in **FontLab 9**.
2. Run **Scripts > Anchor Names (FontLab 9)**.
3. Review **Window > Panels > Output** to see which anchors were added to each base glyph and master.
4. Inspect the highlighted glyphs in the **Font Window** and adjust the newly added anchor positions as needed.

#### Example Output

```text
Checking base glyphs across 3 masters: Light, Regular, Bold
------------------------------------------------------------
Fixed base glyph: /A
   • [Bold]: added ogonek, top
Fixed base glyph: /e
   • [Light]: added bottom
------------------------------------------------------------
Skipped 142 composite glyphs.
Added missing anchors in 2 base glyph(s).
Modified base glyphs have been selected in the Font Window so you can adjust anchor positions.
```

---

### 5. Build Combining Diacritical Marks (FontLab 9)

**File:** `Build_Combining_Diacritical_Marks_FL9.py`

Finds spacing diacritic glyphs in the active font with Unicode equivalents in the Combining Diacritical Marks block (`U+0300`–`U+036F`), creates or updates each corresponding combining mark glyph across all masters, places the source glyph as a linked Element Reference optically centered along each master's italic angle, and sets the advance width to zero.

#### Features
* **Automatic Source Discovery:** Searches the active font by both glyph name (e.g., `acute`, `grave`, `dieresis`, `cedilla`) and spacing Unicode codepoint (e.g., `U+00B4`, `U+0060`, `U+00A8`, `U+00B8`) across 30 standard diacritic mappings.
* **Glyph Creation & Unicode Assignment:** Creates missing combining mark glyphs (`uni0300`–`uni033F`) or updates existing `*comb` / `uni03XX` glyphs and assigns the target combining Unicode codepoint.
* **Linked Element References:** Inserts the spacing diacritic as a linked `GlyphComponent` so outline edits to the spacing mark automatically propagate to the combining mark.
* **Italic-Aware Optical Centering:** Computes the horizontal center of each source glyph's bounding box relative to its vertical midpoint and aligns it along each master's `italicAngle` (`center_y * tan(-italicAngle)`).
* **Multi-Master Processing:** Processes every master layer in the font in a single run.
* **Clean Rebuild & Zero Advance Width:** Clears old shapes and `_top`/`_bottom` anchors on the target layer before placing the updated component and sets `advanceWidth = 0`.

#### Supported Diacritic Mappings

| Spacing Source | Spacing Unicode | Combining Target | Combining Unicode |
| :--- | :--- | :--- | :--- |
| `grave` | `U+0060` | `gravecomb` / `uni0300` | `U+0300` |
| `acute` | `U+00B4` | `acutecomb` / `uni0301` | `U+0301` |
| `circumflex` | `U+02C6` | `circumflexcomb` / `uni0302` | `U+0302` |
| `tilde` | `U+02DC` | `tildecomb` / `uni0303` | `U+0303` |
| `macron` | `U+00AF` | `macroncomb` / `uni0304` | `U+0304` |
| `overline` | `U+203E` | `overlinecomb` / `uni0305` | `U+0305` |
| `breve` | `U+02D8` | `brevecomb` / `uni0306` | `U+0306` |
| `dotaccent` | `U+02D9` | `dotaccentcomb` / `uni0307` | `U+0307` |
| `dieresis` | `U+00A8` | `dieresiscomb` / `uni0308` | `U+0308` |
| `hookabove` | — | `hookabovecomb` / `uni0309` | `U+0309` |
| `ring` | `U+02DA` | `ringcomb` / `uni030A` | `U+030A` |
| `hungarumlaut` | `U+02DD` | `hungarumlautcomb` / `uni030B` | `U+030B` |
| `caron` | `U+02C7` | `caroncomb` / `uni030C` | `U+030C` |
| `verticallineabove` | — | `verticallineabovecomb` / `uni030D` | `U+030D` |
| `dblverticallineabove` | — | `dblverticallineabovecomb` / `uni030E` | `U+030E` |
| `commaaccentturned` | — | `commaaccentturnedcomb` / `uni0312` | `U+0312` |
| `gravebelow` | — | `gravebelowcomb` / `uni0316` | `U+0316` |
| `acutebelow` | — | `acutebelowcomb` / `uni0317` | `U+0317` |
| `horn` | — | `horncomb` / `uni031B` | `U+031B` |
| `dotbelow` | — | `dotbelowcomb` / `uni0323` | `U+0323` |
| `dieresisbelow` | — | `dieresisbelowcomb` / `uni0324` | `U+0324` |
| `ringbelow` | — | `ringbelowcomb` / `uni0325` | `U+0325` |
| `commaaccent` | — | `commaaccentcomb` / `uni0326` | `U+0326` |
| `cedilla` | `U+00B8` | `cedillacomb` / `uni0327` | `U+0327` |
| `ogonek` | `U+02DB` | `ogonekcomb` / `uni0328` | `U+0328` |
| `verticallinebelow` | — | `verticallinebelowcomb` / `uni0329` | `U+0329` |
| `brevebelow` | — | `brevebelowcomb` / `uni032E` | `U+032E` |
| `macronbelow` | — | `macronbelowcomb` / `uni0331` | `U+0331` |
| `lowline` | — | `lowlinecomb` / `uni0332` | `U+0332` |
| `dbloverline` | — | `dbloverlinecomb` / `uni033F` | `U+033F` |

#### Usage
1. Open a font containing spacing diacritic glyphs in **FontLab 9**.
2. Run **Scripts > Build Combining Diacritical Marks (FontLab 9)**.
3. Open **Window > Panels > Output** to view the list of created or updated combining mark glyphs and their assigned Unicode codepoints.

---

### 6. Compare Two Open Fonts (FontLab 9)

**File:** `Compare_Two_Open_Fonts_FL9.py`

A Python script for **FontLab 9** that compares the glyph sets of two currently open fonts and generates a clean, structured text report of the missing glyphs in each font.

#### Features
* **Two-Way Comparison:** Identifies glyphs present in Font 2 that are missing in Font 1, and vice versa.
* **Smart Naming:** Automatically extracts the font family and style names from font metadata (falling back to the file name if metadata is unavailable).
* **Dual Output:** Prints the comparison report directly to FontLab's **Output** panel and prompts you to save the results as a UTF-8 encoded `.txt` file.
* **Zero Dependencies:** Uses only FontLab 9's built-in Python API and standard Python libraries (`os`).

#### Usage
1. Open the **two fonts** you want to compare in FontLab 9. *(Note: The script compares the first two open fonts in the workspace, so make sure only the target pair is open or that they are the first two tabs).*
2. Run the script via **Scripts > Compare Two Open Fonts** (or paste and run it inside **Window > Panels > Scripting**).
3. View the immediate summary in **Window > Panels > Output**.
4. Choose a destination folder and file name in the save dialog to export the `.txt` report.

#### Example Output

```text
GLYPH COMPARISON REPORT
==================================================
Font 1: Common Serif Regular (Total glyphs: 850)
Font 2: Common Serif Italic (Total glyphs: 842)
==================================================

Missing in 'Common Serif Regular' (2 glyphs):
--------------------------------------------------
f_f_i.alt
germandbls.calt

Missing in 'Common Serif Italic' (10 glyphs):
--------------------------------------------------
Aogonek
Eogonek
...
```
---

### 7. Convert SVG and Expand Strokes (FontLab 9)

A Python automation script for FontLab 9 that converts placed SVG artwork into editable contours, ungroups elements, expands live strokes across all masters for selected glyphs, and closes the active glyph tab when finished.

**File:** `Convert_SVG_and_Expand_Strokes_All_Masters_FL9.py`

#### Features

• Placed SVG to Editable Contours: Selects placed SVG artwork on the active layer and runs the corresponding FontLab action to make SVG editable.
• Automatic Ungrouping: Ungroups converted SVG container elements so individual paths become accessible.
• Live Stroke Expansion: Re-selects elements and triggers stroke expansion to flatten strokes into closed outlines.
• Multi-Master Processing: Iterates through every master in the font, applies operations cleanly, and restores the original active master upon completion.
• Smart Selection Support: Works on selected glyphs in the Font Window or falls back to the currently open glyph.
• Auto-Close Glyph Tab: Automatically closes the active glyph window tab once processing completes.
• Configurable Toggles: Adjust script behavior via boolean flags at the bottom of the file (make_svg_editable, expand_strokes, all_masters, close_tab).

#### Requirements & Installation

• FontLab 9 with Python 3.11 and PythonQt enabled.
• macOS or Windows.
1. Copy Convert_SVG_and_Expand_Strokes_All_Masters_FL9.py into your FontLab 9 Scripts folder:
	• macOS: ~/Library/Application Support/FontLab/FontLab 9/Scripts/
	• Windows: %APPDATA%\FontLab\FontLab 9\Scripts/
2. Rescan scripts in FontLab 9 or execute it directly via Window > Panels > Scripting.
Note: It is recommended to save a backup of your font project before running batch modification scripts.

#### Usage

1. Open your font in FontLab 9 and select target glyphs.
2. Run the script via the Scripts menu or Scripting panel.
3. The script loops through masters, processes the selected glyphs, and logs the results in the Output panel.

#### License

Distributed under the MIT License. Copyright (c) 2026 Stefan Peev. See the source file header for full license text.

---

### 8. Italicize Selected (FontLab 9)

A Python script for **FontLab 9** that automates slanting selected glyphs with optical curve handle compensation, exact Bézier extreme node insertion, anchor shifting, and multi-master support via a native Qt dialog.

**File:** `Italicize_Selected_FL9.py`

#### Features

- **Native Qt Dialog:** Set the slant angle and toggle options without editing the script.
- **Half x-Height Pivot:** Shears outlines horizontally around half of the font's `x_height` so glyphs remain visually centered in their advance width.
- **Optical Curve Compensation:** Re-balances opposing off-curve Bézier handle lengths along slanted stems and bowls (`0.0` to `1.0` strength) to prevent diagonal oval bulging.
- **Exact Bézier Extreme Insertion:** Solves $B'(t) = 0$ on both $X$ and $Y$ axes for cubic and quadratic segments and inserts extreme nodes via exact de Casteljau subdivision.
- **Anchor Shifting:** Automatically shifts anchor $X$ coordinates along the slant angle so mark attachments stay aligned.
- **Multi-Master Support:** Applies transformations across all masters in a single pass or restricts changes to the active layer.
- **Composite Protection:** Detects and skips pure composite glyphs so accented characters inherit the slant from their base glyphs without being double-slanted.
- **Font Info Sync:** Optionally updates the font's `italic_angle` metadata (`-angle`).

#### Requirements

- **FontLab 9** (uses FontLab 9's native `fontpr` engine and bundled `PythonQt`).

#### Installation

1. Download `Italicize_Selected_FL9.py` from this repository.
2. Place the file into your FontLab 9 **Scripts** folder:
   - **macOS:** `~/Library/Application Support/FontLab/FontLab 9/Scripts/`
   - **Windows:** `C:\Users\<YourUsername>\Documents\FontLab\FontLab 9\Scripts\`
3. In FontLab 9, refresh your scripts via **Scripts > Update / Refresh Scripts** (or restart FontLab 9).

#### Usage

1. Open a font in **FontLab 9**.
2. Highlight one or more glyphs in the **Font Window** (or open a glyph in the **Glyph Window**).
3. Run **Scripts > Italicize Selected FL9** (or paste the script into **Window > Panels > Scripting** and click **Run**).
4. Configure your settings in the popup dialog and click **OK**:
   - **Angle:** Target slant angle in degrees (positive leans right, negative leans left).
   - **Curve comp:** Handle re-balancing strength (`0.65` recommended; `0.0` disables curve compensation).
   - **Insert extreme nodes:** Adds vertical and horizontal extreme points on slanted curves.
   - **Shift anchors:** Moves anchors horizontally to match the slant angle.
   - **All masters:** Processes every master in the font simultaneously.
   - **Skip pure composites:** Skips component-only layers to avoid double-slanting.
   - **Update Font Info angle:** Writes `-Angle` into **File > Font Info > Italic Angle**.
5. Press **Cmd+Z** (macOS) or **Ctrl+Z** (Windows) at any time to undo.

#### License

MIT License — Copyright (c) 2026 Stefan Peev. See the header of `Italicize_Selected_FL9.py` for full license and disclaimer details.

---

### 9. Missing Script Glyphs and Language Coverage (FontLab 9)

**File:** `Missing_Script_Glyphs_FL9.py`

A Python script for **FontLab 9** that checks Unicode script coverage and European Latin, Cyrillic, and Greek orthography language support in your open font, listing every missing character by Unicode codepoint and glyph name with an option to automatically generate red-marked empty glyph slots.

#### Features

- **Native Qt Dialog:** Select any built-in Unicode script/block or enter custom hexadecimal ranges without editing the script.
- **Unicode Script Coverage Check:** Audits your font's Unicode map against standard ranges:
  - **Basic Latin** (`U+0020–007E`)
  - **Latin-1 Supplement** (`U+00A0–00FF`)
  - **Latin Extended-A** (`U+0100–017F`)
  - **Latin Extended-B** (`U+0180–024F`)
  - **Latin Core** (`U+0020–007E`, `U+00A0–017F`)
  - **Cyrillic Basic** (`U+0400–045F`)
  - **Cyrillic Full** (`U+0400–04FF`)
  - **Cyrillic Supplement** (`U+0500–052F`)
  - **Greek and Coptic** (`U+0370–03FF`)
  - **Custom Hex Range** (e.g. `0400-045F, 20AC`)
- **Language Support Audit (38 Languages):** Reports **100% supported** languages and ranks all incomplete languages by fewest missing characters, showing exact `U+XXXX (uniXXXX)` requirements for:
  - **European Latin (30 entries):** English, Dutch, German, French, Spanish, Catalan, Galician, Basque, Portuguese, Italian, Maltese, Irish, Scottish Gaelic, Welsh, Danish, Norwegian, Swedish, Finnish, Icelandic, Faroese, Estonian, Latvian, Lithuanian, Polish, Czech, Slovak, Hungarian, Slovenian, Croatian, Bosnian, Serbian (Latin), Albanian, Romanian, Moldovan, and Turkish.
  - **Cyrillic & Greek (8 entries):** Bulgarian, Russian, Ukrainian, Serbian (Cyrillic), Macedonian, Belarusian, Kazakh, and Greek.
- **Unassigned & Control Slot Filtering:** Automatically skips unassigned codepoints (`Cn`) and control characters (`Cc`, `Cs`, `Co`).
- **Auto-Generate Red-Marked Glyph Slots:** Optionally creates empty glyph slots for all missing script characters (`fgFont.createGlyph`) and marks them red (`mark = 1`) in the Font Window.

#### Requirements

- **FontLab 9** (uses FontLab 9's `fontlab` Python 3 API and bundled `PythonQt`).

#### Installation

1. Download `Missing_Script_Glyphs_FL9.py` from this repository.
2. Place the file into your FontLab 9 **Scripts** folder:
   - **macOS:** `~/Library/Application Support/FontLab/FontLab 9/Scripts/`
   - **Windows:** `C:\Users\<YourUsername>\Documents\FontLab\FontLab 9\Scripts\`
3. In FontLab 9, refresh your scripts via **Scripts > Update / Refresh Scripts** (or restart FontLab 9).

#### Usage

1. Open a font in **FontLab 9**.
2. Run **Scripts > Missing Script Glyphs** (or paste the script into **Window > Panels > Scripting** and click **Run**).
3. Configure your options in the dialog and click **Run**:
   - **Script:** Choose a preset Unicode block or select **Custom Hex Range**.
   - **Custom Hex:** Enter comma-separated hex codepoints or ranges (e.g. `0400-045F, 20AC`).
   - **Ignore unassigned & control codepoints:** Skips non-character and control slots.
   - **Generate missing script glyph slots (marked red):** Creates empty glyph cells with Unicode assignments and red color flags in the Font Window.
   - **Report language coverage for this font:** Prints 100% supported languages and missing characters per incomplete language in the Output panel.
4. View the detailed report in **Window > Panels > Output**.

#### License

MIT License — Copyright (c) 2026 Stefan Peev. See the header of `Missing_Script_Glyphs_FL9.py` for full license and disclaimer details.

---

### 10. Select Glyphs by Anchor (FontLab 9)

**File:** `Select_Glyphs_by_Anchor_FL9.py`

Scans master layers for anchor names, provides a live preview of matching glyphs, and allows you to select them in the Font Window or open them directly in a Glyph Window tab.

#### Features
* **Automatic Anchor Discovery:** Scans all master layers in the active font and populates a searchable, editable dropdown list of existing anchor names.
* **Flexible Search Scopes & Filters:**
  * **Any Master (Default):** Matches glyphs containing the target anchor in at least one master layer.
  * **Active Master Only:** Restricts the search to the currently active master layer.
  * **Require in ALL Masters:** Ensures the target anchor is present across every master layer in the font (useful for checking variable font / multi-master consistency).
  * **Invert Match:** Finds glyphs *missing* the specified anchor across the selected scope.
* **Live Preview & Quick Inspection:** Displays a real-time count and scrollable list of matching glyph names. Double-clicking any glyph in the preview list immediately selects and opens it in a Glyph Window tab.
* **Batch Actions & Safety Guards:**
  * **Select in Font Window:** Highlights matching glyphs in the Font Window, with an option to append to your existing selection.
  * **Open in Glyph Window:** Opens matching glyphs in a new Glyph Window tab, featuring a built-in safety prompt when opening more than 150 glyphs at once.

#### Usage
1. Open a font in **FontLab 9**.
2. Run **Scripts > Select Glyphs by Anchor (FontLab 9)**.
3. Choose an existing anchor from the **Anchor name** dropdown or type a custom anchor name.
4. *(Optional)* Adjust the **Search Scope & Filter** checkboxes (`Search in active master only`, `Require anchor in ALL masters`, or `Invert match`).
5. Review the matching glyphs in the live preview list:
   * **Double-click** a single glyph name to jump straight to it in a Glyph Window.
   * Check **Add to current Font Window selection** if you want to preserve your existing selection.
   * Click **Select in Font Window** or **Open in Glyph Window** to apply the action to all matched glyphs.

---

### 11. Select Glyphs from File

**File:** `Select_Glyphs_from_File_FL9.py`

A Python script for **FontLab 9** (also compatible with FontLab 7 & 8) that opens a native system file picker dialog to load a `.txt` or `.csv` list of glyph names and selects all matching glyphs in the active Font window.

#### Features

- **Native File Picker**: Browse and select any `.txt` or `.csv` file from your computer without needing a hardcoded file path.
- **Flexible List Formatting**: Automatically parses glyph names separated by newlines, commas, semicolons, tabs, spaces, or leading slashes (`/uni0432.ss01`).
- **Spreadsheet & Feature Code Friendly**: Paste or export lists directly from Excel, Google Sheets, OpenType feature files, or FontLab's Text/Preview panels.
- **Fast Index-Based Selection**: Uses fast dictionary lookups and index selection to highlight glyphs cleanly and refresh the Font window immediately.
- **Output Summary**: Reports the loaded filename, the total number of selected glyphs, and any glyph names from the list that were not found in the active font.

#### Installation

1. Download `Select Glyphs from File.py` from this repository.
2. Open **FontLab 9**.
3. In the top menu bar, go to **Scripts > Open Scripts Folder**.
4. Move `Select Glyphs from File.py` into the Scripts folder (or a subfolder of your choice).
5. In FontLab 9, click **Scripts > Refresh Scripts**.

The script will now appear in your **Scripts** menu as **Select Glyphs from File**.

#### Usage

1. Open a font in **FontLab 9** and make sure the **Font window** is active.
2. Prepare a `.txt` or `.csv` file containing your glyph names in any of the supported formats:

   **Newline-separated:**
   ```text
   uni0432.ss01
   uni0433.ss01
   uni0434.ss01
   ```

   **Comma- or space-separated:**
   ```text
   uni0432.ss01, uni0433.ss01, uni0434.ss01
   ```

   **Slash-prefixed (copied from FontLab Text/Features):**
   ```text
   /uni0432.ss01 /uni0433.ss01 /uni0434.ss01
   ```

3. Run **Scripts > Select Glyphs from File**.
4. Choose your text or CSV file in the file picker dialog.
5. Check the **Output** panel (`Window > Panels > Output`) to see the selection count and any missing glyph names.

> **Tip:** If some selected alternates (such as `.ss01` glyphs) are not visible in the Font window, ensure the Font window view mode in the top-left toolbar is set to **Names** or **Index** (showing all glyphs) rather than a restricted Unicode range or encoding filter.

#### Credits

- Based on an idea by **John Hudson** ([Tiro Typeworks](https://tiro.com)).
- Inspired by discussions on the [FontLab Forum](https://fontlab.com).

#### License

This project is licensed under the **MIT License**.

```text
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

#### Disclaimer

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

---

### 12. Stem Finder Pro (FontLab 9)

**File:** `Stem_Finder_Pro_FL9.py`

Detects vertical and horizontal stems (both straight segments and curved extrema) matching a target width and tolerance, highlights the corresponding stem nodes, copies the matched glyph string to the clipboard, and opens matched glyphs in a new Glyph Window.

#### Features
* **Vertical & Horizontal Stem Detection:** Scans glyph contours for parallel vertical or horizontal stem edges within a configurable **Target Stem Width** and **Tolerance (+/-)**.
* **Curved Stem Support:** Optionally detects extrema on curved contours (such as `O`, `C`, and `S`) by analyzing on-curve nodes paired with vertical or horizontal off-curve handles.
* **Serif Filtering:** Uses a **Minimum Stem Length** threshold (`Min. Stem Length (serif filter)`) to exclude short serif edges and small contour details.
* **Multi-Master & Selection Scopes:**
  * Scan either the **active master** or **all masters** across the font.
  * Restrict the search to **selected glyphs only** or scan the entire font.
* **Visual Node Highlighting:** Automatically selects the matching stem nodes on the inspected layers and updates the glyphs for immediate visual inspection.
* **Batch Output & Glyph Window Integration:**
  * Prints detailed per-glyph and per-master measurements (`width`, `start`, `end`, `straight`/`curve`) to **Window > Panels > Output**.
  * Displays a slash-separated glyph string (e.g., `/H/I/O/n`) in the dialog and copies it directly to the system clipboard.
  * Selects matched glyphs in the Font Window and opens them in a new Glyph Window tab.

#### Usage
1. Open a font in **FontLab 9**.
2. Run **Scripts > Stem Finder Pro (FontLab 9)**.
3. Configure your search parameters in the dialog:
   * **Target Stem Width:** Desired stem thickness in font units (default: `22.0`).
   * **Tolerance (+/-):** Allowed deviation from the target width in font units (default: `1.0`).
   * **Min. Stem Length (serif filter):** Minimum segment length required to qualify as a straight stem (default: `5.0`).
   * **Include curved stems (O, C, S):** Include curved extrema alongside straight segments.
   * **Scan all masters:** Check every master in the font instead of only the active master.
   * **Search selected glyphs only:** Limit scanning to glyphs currently selected in the Font Window.
4. Click **1. Find Vertical Stems** or **2. Find Horizontal Stems**.
5. Review the results:
   * Matched glyphs are selected in the Font Window, opened in a Glyph Window tab, and copied to your clipboard as `/glyph1/glyph2/...`.
   * Matching stem nodes are highlighted directly on the contours.
   * Detailed stem coordinates and types are logged in **Window > Panels > Output**.

---

### 13. OpenType Feature Auditor (FontLab 9)

**File:** `OpenType_Feature_Auditor.py`

A native PythonQt diagnostic and linting tool for **FontLab 9** that audits OpenType Feature (`.fea`) code, scores code quality from `0` to `100`, detects common compilation or logic bugs, and suggests class optimizations through a floating UI window.

#### ✨ Features

* **Quality Score (`0–100`):** Color-coded health badge (`Green` ≥ 85, `Yellow` 60–84, `Red` < 60) that updates live as you refine your code.
* **Glyph Inventory & Export Validation:**
  * Detects glyph names referenced in FEA rules or classes that do not exist in the current font.
  * Flags glyphs marked as **non-exporting** that are still referenced inside active OpenType rules.
* **Class & Lookup Hygiene:**
  * Identifies unused OpenType `@classes` (automatically ignoring auto-generated kerning classes such as `_Lt`, `_Rt`, `MMK_`, and `mark` classes).
  * Detects unused global `lookup` blocks that are never called in any feature.
* **Logic, Ordering & Duplicate Checks:**
  * **Feature Ordering:** Warns if `liga` precedes `locl` or `smcp`.
  * **Unreachable Ligatures:** Flags shorter ligature rules placed before longer ones within the same block (e.g., `sub f f by ...` before `sub f f i by ...`).
  * **Duplicate Rules:** Detects identical `sub` or `pos` statements within the same lookup or feature.
* **Cyrillic & Bulgarian (`BGR`) Localization Checks:**
  * Automatically checks fonts containing Cyrillic glyphs for `languagesystem cyrl dflt;`, `languagesystem cyrl BGR;`, and `language BGR` blocks in `locl`.
* **Smart Optimization Helper (`💡 Copy Suggested @Classes`):**
  * Finds repeated inline glyph groups (`[...]`) used 3 or more times, displays the exact features where they appear (`Found in: ...`), and copies ready-to-paste `@class` definitions to your clipboard.
* **Non-Blocking Floating UI:** Stays on top of FontLab so you can edit your Features/Classes panels and click **🔄 Re-run Audit** without closing the tool.

#### 📋 Requirements

* **FontLab 9** (uses FontLab's built-in Python 3 and `PythonQt` environment — no external packages required).

#### 🚀 Installation

1. **Download from GitHub:**
   * Click the green **`<> Code`** button at the top of this repository and select **Download ZIP** (or download `OpenType Feature Auditor.py` directly).
   * Extract the downloaded ZIP archive to find `OpenType Feature Auditor.py`.
2. **Locate the FontLab Scripts Folder:**
   * Open **FontLab 9**.
   * In the top menu bar, go to **Scripts → Open Scripts Folder** (typically located in `Documents/FontLab/Scripts` on Windows and macOS).
3. **Copy the Script:**
   * Copy `OpenType Feature Auditor.py` into the opened `Scripts` folder (optionally inside a subfolder such as `OpenType/` or `Audit/` to organize your menu).
4. **Restart FontLab:**
   * Close and **restart FontLab 9** so the application registers the new script in the **Scripts** menu.

#### 🛠 Usage

1. Open any font project in FontLab 9.
2. Run **Scripts → OpenType Feature Auditor** (or **Scripts → [Subfolder] → OpenType Feature Auditor**).
3. Review the categorized report:
   * **🚨 Critical Errors:** Issues that will break compilation or cause unreachable substitutions.
   * **⚠️ Warnings:** Unused classes, unused lookups, duplicate rules, or missing language declarations.
   * **💡 Optimizations:** Repeated inline glyph lists with exact feature locations (`Found in: ...`).
4. *(Optional)* Click **💡 Copy Suggested @Classes** to copy formatted `@class` blocks to your clipboard, paste them into your **Prefix** tab, and replace the repeated groups in your features.
5. Click **🔄 Re-run Audit** after making edits to verify your updated score.

#### 📄 License

This project is licensed under the **MIT License** — see the header in `OpenType Feature Auditor.py` or the `LICENSE` file for details.

---

## License & Disclaimer

All scripts in this repository are offered under the **MIT License**.

```text
MIT License

Copyright (c) 2026 Stefan Peev (https://github.com/StefanPeev)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

> **Note:** Always save a backup copy of your font file before running batch modification scripts.

