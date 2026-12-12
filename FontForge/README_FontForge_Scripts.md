# FontForge Python Scripts

A collection of Python automation scripts for **FontForge**, designed to streamline the creation of fonts.

**Author:** Stefan Peev ([https://github.com/StefanPeev](https://github.com/StefanPeev))

---

## Table of Contents

1. [Overview & Script Index](#overview--script-index)
2. [Installation](#installation)
3. [Scripts Documentation](#scripts-documentation)
   - [1. FontForge Simplepolator](#1-fontforge-simplepolator)
   - [2. FontForge Layer Manager](#2-fontforge-layer-manager)
   - [3. FontForge Static Font Family Generator)](#3-FontForge-Static-Font-Family-Generator)
   - [4. Interpolate Style Linked Font Family](#4-interpolate-style-linked-font-family)
4. [License & Disclaimer](#license--disclaimer)

---

## Overview & Script Index

| Script Name | File | Purpose | Scope |
| :--- | :--- | :--- | :--- |
| [**FontForge Simplepolator**](#1-fontforge-simplepolator) | `simplepolator.py` | A FontForge plug-in to generate interpolated glyph instances ("children") between two compatible master characters directly from the **Tools** menu. | - |
| [**FontForge Layer Manager**](#2-fontforge-layer-manager) | `layer_manager.py` | A lightweight, GUI-driven Python plugin for **FontForge** that simplifies batch layer management across a single active glyph, a custom selection of glyphs, or an entire font project. | - |
| [**FontForge Static Font Family Generator**](#3-FontForge-Static-Font-Family-Generator) | `generate_style_linked_family.py` | A Python script for FontForge that interpolates between two font masters (Thin and Black) to generate a complete 9-weight static font family in a single click, complete with cross-platform OpenType style linking. | - |
| [**Interpolate Style Linked Family**](#4-interpolate-style-linked-font-family) | `interpolate_style_linked_family.py` | Interactive dialog with nudge buttons and keyboard shortcuts (`±1`, `±5`, `±20`) for real-time anchor tuning. | - |


---

## Installation

Place the Python script in FontForge's Python startup directory so it loads automatically when FontForge starts.

### Standard Installations

- **Linux / macOS:**
  Copy `[script_name].py` to:
  ```text
  ~/.FontForge/python/
  ```
  *(or `~/.config/fontforge/python/` depending on your FontForge build)*

- **Windows (Installed):**
  Copy `[script_name]` to:
  ```text
  %APPDATA%\FontForge\python\
  ```

### Portable Installations (Windows)
1. Locate your portable FontForge directory and open the Python startup folder:
   ```text
   <FontForgePortable>\share\fontforge\python\
   ```
   *(Create the `python` folder if it does not already exist. You can verify the exact startup paths inside FontForge via **File > Execute Script...** by running `import fontforge; fontforge.postNotice("Paths", str(fontforge.scriptPath()))`.)*
2. Copy `[script_name].py` into that folder.

### Activate
Completely restart **FontForge** after copying the file.

---

## Scripts Documentation

### 1. FontForge Simplepolator

A FontForge plug-in to generate interpolated glyph instances ("children") between two compatible master characters directly from the **Tools** menu. See how it works in the [video tutorial](https://www.youtube.com/watch?v=QzUyu032LxM).

Inspired by the Simplepolator FontLab/RoboFont script by Pablo Impallari ([Simplepolation](http://www.impallari.com/projects/overview/simplepolation)) to apply Gunnlaugur SE Briem's interpolation method ([Briem's Method](http://66.147.242.192/~operinan/2/2.3.3a/2.3.3.02.tests.htm)).

#### Features

- **Tools Menu Integration:** Registers directly under **Tools > Simplepolator** in FontForge's Font view.
- **Smart Selection Guard:** Automatically enables the menu item only when **exactly 2 glyphs** are selected (otherwise grayed out).
- **Automatic Compatibility Check:** Verifies contour counts, point counts per contour, and component reference counts between both selected glyphs before interpolating, reporting exact mismatches if found.
- **Interactive Step Prompt:** Prompts for the desired number of intermediate interpolated glyphs (default: `5`) each time the tool is executed.
- **Automatic Advance Width Interpolation:** Linearly interpolates both foreground outlines and glyph advance widths, creating unencoded glyph slots named `<glyphname>.interp_<percentage>`.

#### Activate

Completely restart **FontForge** after copying the file.

#### Usage

1. Open your font in **FontForge** (Font view).
2. Select **exactly 2 compatible glyphs** (e.g., a Light master glyph and a Bold master glyph).
3. In the top menu bar, click **Tools > Simplepolator**.
   - *If fewer or more than 2 glyphs are selected, **Simplepolator** will appear grayed out.*
   - *If the two glyphs have different contour, point, or reference counts, a warning dialog will display the exact mismatch.*
4. Enter the number of intermediate children you want to generate (e.g., `5`) and click **OK**.
5. FontForge will generate the new interpolated glyphs at the end of the font table named `<first_glyph>.interp_16`, `<first_glyph>.interp_33`, etc.

#### License & Credits

- **Copyright (c) 2012**, Dave Crossland (`dave@understandingfonts.com`)
- **Copyright (c) 2012**, Michal Nowakowski (`miszka@limes.com.pl`)
- **Copyright (c) 2026**, Stefan Peev (`localfonts.eu@gmail.com`)

Licensed under the **BSD 3-Clause License**. See the header inside `simplepolator.py` for full license terms.

---

### 2. FontForge Layer Manager

A lightweight, GUI-driven Python plugin (`layer_manager.py`) for **FontForge** that simplifies batch layer management across a single active glyph, a custom selection of glyphs, or an entire font project.

#### Features

* **Add Custom Layers:** Create new **Background (Guide)** or **Foreground (Printable)** layers and initialize them across your chosen glyph scope.
* **Safe Layer Deletion:** Clear all contours, points, and references from a custom layer without triggering C-level memory crashes (`Segmentation Fault`) in FontForge.
* **Rename & Migrate Layers:** Rename custom layers in place across the entire font, or migrate layer contents to a new layer name for specific glyphs.
* **Flexible Target Scopes:** Apply any operation to:
  * **Current Active Glyph** (when editing in the Glyph View)
  * **Selected Glyphs** (highlighted in the Font View)
  * **All Glyphs in Font**
* **System Layer Protection:** Automatically hides and protects built-in FontForge layers (`Fore`, `Back`, `Guide`) from accidental deletion or renaming.

#### Workflow & UI Preview

```text
FontForge Menu: [ Tools ] ──▶ [ Layer Manager... ]
                                      │
                                      ▼
                     ┌─────────────────────────────────┐
                     │          Layer Manager          │
                     │       Select an operation:      │
                     │                                 │
                     │  [ Add Layer ]                  │
                     │  [ Delete Layer ]               │
                     │  [ Rename Layer ]               │
                     │  [ Cancel ]                     │
                     └────────────────┬────────────────┘
                                      │
                                      ▼
                     ┌─────────────────────────────────┐
                     │          Target Scope           │
                     │  Apply this action to which...? │
                     │                                 │
                     │  [ Current Active Glyph ]       │
                     │  [ Selected Glyphs ]            │
                     │  [ All Glyphs in Font ]         │
                     │  [ Cancel ]                     │
                     └────────────────┬────────────────┘
                                      │
        ┌─────────────────────────────┼─────────────────────────────┐
        ▼                             ▼                             ▼
┌───────────────┐             ┌───────────────┐             ┌───────────────┐
│   Add Layer   │             │ Delete Layer  │             │ Rename Layer  │
├───────────────┤             ├───────────────┤             ├───────────────┤
│ 1. Enter Name │             │ 1. Pick Layer │             │ 1. Pick Layer │
│ 2. Pick Type: │             │ 2. Clear Data │             │ 2. Enter New  │
│   • Background│             │    on Target  │             │    Name       │
│   • Foreground│             │    Glyphs     │             │ 3. Rename /   │
│ 3. Initialize │             │               │             │    Migrate    │
└───────────────┘             └───────────────┘             └───────────────┘
```

#### Installation

#### Option 1: Install as a Permanent Menu Plugin (Recommended)
1. Locate your FontForge user `python` directory:
   * **Linux / macOS:** `~/.config/fontforge/python/`
   * **Windows:** `C:\Users\<YourUsername>\AppData\Roaming\FontForge\python\`
   *(Tip: You can verify your exact directory by running `import fontforge, os; fontforge.postNotice("Path", os.path.join(fontforge.getPrefs("PrefsDir") or "", "python"))` inside FontForge's script dialog.)*
2. Copy `layer_manager.py` into that `python` folder (create the folder if it does not exist).
3. Restart FontForge. The tool will appear under **Tools → Layer Manager...** in both the Font View and Glyph View.

#### Option 2: Run On-Demand (No Installation)
1. Open your font in FontForge.
2. Go to **File → Execute Script...**
3. Paste the contents of `layer_manager.py` (or load the file) and click **OK**.

#### Usage

1. Open your `.sfd` project in FontForge.
2. Launch **Tools → Layer Manager...**
3. Choose an **Operation**:
   * **Add Layer:** Enter a layer name and select whether it should act as a *Background (Guide)* or *Foreground (Printable)* layer.
   * **Delete Layer:** Select an existing custom layer to clear its contents.
   * **Rename Layer:** Select an existing custom layer and provide its new name.
4. Choose a **Target Scope**:
   * *Current Active Glyph*, *Selected Glyphs*, or *All Glyphs in Font*.

#### Technical Notes & Limitations

* **Removing Empty Layer Names from Master List:** To prevent stability issues in FontForge's C core, deleting a layer clears all outline data on the targeted glyphs rather than forcibly removing the key from `font.layers` via Python. If you wish to remove an unused layer name from the font's master layer table completely, navigate to **Element → Font Info → Layers** after clearing it.
* **File Format:** Always save your working files in FontForge's native **`.sfd`** format to preserve custom layers, as compiled formats like `.otf` and `.ttf` flatten or discard non-standard guide layers upon export.

#### License

Copyright (c) 2026 Stefan Peev. Released under the **MIT License**.

---

### 3. FontForge Static Font Family Generator

A Python script (`generate_style_linked_family.py`) for [FontForge](https://fontforge.org) that interpolates between two font masters (**Thin** and **Black**) to generate a complete 9-weight static font family in a single click, complete with cross-platform OpenType style linking.

#### Features

* **Full 9-Weight Interpolation:** Generates **Thin**, **ExtraLight**, **Light**, **Regular**, **Medium**, **SemiBold**, **Bold**, **ExtraBold**, and **Black** from two compatible masters.
* **Flexible Master Setup:** Reads the light master from your active Foreground layer (`0.0`) and pulls the heavy master (`1.0`) either from a second open font in FontForge or directly from your active font's Background layer.
* **Advance Width Interpolation:** Automatically interpolates glyph widths (sidebearings) between the two open masters.
* **Cross-Platform OpenType Style Linking:** Configures both legacy **RIBBI** naming (`Family` / `SubFamily` for Windows and Microsoft Office) and **Preferred Family / Subfamily** SFNT records (for Adobe Creative Cloud, Figma, and macOS) so all 9 weights group cleanly under one family menu while preserving `Bold` button linking.
* **Multiple Export Formats:** Supports generating binary fonts (`.otf`, `.ttf`) as well as saving editable project sources (`.ufo`, `.sfd`).
* **Crash-Safe Architecture:** Reuses a single font container and draws outlines directly via `glyphPen()` to avoid FontForge GUI/memory segmentation faults during batch generation.

#### Weight & Interpolation Scale

The script uses the following linear interpolation factors and OpenType `OS/2` weight classes:

| Style Name | Interpolation Factor | OS/2 Weight Class | Output Filename Example |
| :--- | :---: | :---: | :--- |
| **Thin** | `0.000` | `100` | `MyFont-Thin.otf` |
| **ExtraLight** | `0.125` | `200` | `MyFont-ExtraLight.otf` |
| **Light** | `0.250` | `300` | `MyFont-Light.otf` |
| **Regular** | `0.375` | `400` | `MyFont-Regular.otf` |
| **Medium** | `0.500` | `500` | `MyFont-Medium.otf` |
| **SemiBold** | `0.625` | `600` | `MyFont-SemiBold.otf` |
| **Bold** | `0.750` | `700` | `MyFont-Bold.otf` |
| **ExtraBold** | `0.875` | `800` | `MyFont-ExtraBold.otf` |
| **Black** | `1.000` | `900` | `MyFont-Black.otf` |

*(You can customize the factors or add extra weights like `ExtraBlack` by editing the `WEIGHTS` list at the top of `generate_style_linked_family.py`.)*

#### Master Requirements

For successful interpolation, your **Thin** and **Black** masters must be point-compatible:

1. **Matching Contour Counts:** Each glyph must have the exact same number of contours in both masters.
2. **Matching Point Counts & Order:** Each corresponding contour must have the same number of points, identical starting points, and matching path directions (clockwise/counter-clockwise).
3. **Outlines Over References:** Composite glyphs (such as accented characters) should have their references unlinked (`Edit > Unlink Reference`) before running the script so their contours can be interpolated.

#### Installation

You can run the script directly via FontForge's built-in script execution dialog, or install it permanently into your **Tools** menu:

1. Download `generate_style_linked_family.py`.
2. Locate your FontForge user preferences script folder:
   * **Windows:** `C:\Users\<YourUsername>\AppData\Roaming\FontForge\python\`
   * **macOS:** `~/.config/fontforge/python/` or `~/Library/Application Support/FontForge/python/`
   * **Linux:** `~/.config/fontforge/python/`
3. Copy `generate_style_linked_family.py` into that `python` folder (create the folder if it does not exist).
4. Restart FontForge. The script will now appear under **Tools** in the top menu bar.

#### How to Use

##### Method 1: Using Two Open Fonts (Recommended)
1. Open both your **Thin** font and your **Black** font in FontForge.
2. Make sure the **Thin** font window is the active window.
3. *(Optional)* Select specific glyphs if you only want to export a subset; otherwise, leave nothing selected to export the entire font.
4. Run the script via **Tools > generate_style_linked_family** (or **File > Execute Script...**).
5. In the dialog prompt, enter the **Base Font Name**, **File Format**, and **Output Directory** separated by commas:
   ```text
   MyFont, .otf, C:\Users\Name\Desktop\Output
   ```
6. Click **OK**. The script will copy the heavy master outlines into the background layer, interpolate all 9 weights, and display a summary report showing how many glyphs were processed or skipped.

##### Method 2: Using Foreground and Background Layers
1. Open a single font where the **Foreground** layer contains the **Thin** master and the **Background** layer contains the **Black** master.
2. Run the script and enter your desired Base Name, Format, and Output Folder.

#### How It Works Under the Hood

1. **Master Synchronization:** Checks `fontforge.fonts()` for a second open font. If found, it copies each glyph's active foreground layer into index `0` (Background) of the active font and calculates proportional advance widths.
2. **Compatibility Validation:** Before drawing, each glyph is verified for matching contour counts and point-per-contour counts. Incompatible glyphs are safely skipped and tallied in the final diagnostic report rather than halting execution.
3. **Direct `glyphPen` Construction:** Calculates rounded `(x, y)` coordinates for every on-curve and off-curve point (`p1 + (p2 - p1) * factor`) and draws them directly into a reusable `fontforge.font()` container via `glyphPen()`, supporting both cubic (PostScript/OTF) and quadratic (TrueType/TTF) splines.
4. **SFNT Name Table & RIBBI Style Linking:**
   * **Regular** and **Bold** share the base family name (`MyFont`) under Legacy Family (`Name ID 1`) with `Regular` and `Bold` subfamilies (`Name ID 2`), enabling automatic bold toggling in word processors.
   * All other weights receive `<BaseName> <Style>` under Legacy Family (`Name ID 1`) with `Regular` subfamily (`Name ID 2`) so Windows does not hide non-RIBBI weights.
   * All 9 fonts share `<BaseName>` under Preferred Family (`Name ID 16`) and their true weight name under Preferred Subfamily (`Name ID 17`) for unified grouping in professional design software.

#### License

Copyright (c) 2026 [Stefan Peev](https://github.com)

This project is licensed under the **MIT License**. See the header in `generate_style_linked_family.py` for full license terms and disclaimer.

---

### 4. Interpolate Style-Linked Font Family

A FontForge Python plugin (`interpolate_style_linked_family.py`) that interpolates between two open master fonts (**Thin** and **Black**) to generate a complete, production-ready **9-weight static font family** with proper cross-platform OpenType style linking, OpenType layout features, and interpolated kerning.

#### ✨ Features

* **Complete 9-Weight Interpolation**: Linearly interpolates **Thin (100)**, **ExtraLight (200)**, **Light (300)**, **Regular (400)**, **Medium (500)**, **SemiBold (600)**, **Bold (700)**, **ExtraBold (800)**, and **Black (900)** static instances.
* **Geometry & Metrics Interpolation**: Interpolates cubic (PostScript) and quadratic (TrueType) glyph outlines, advance widths, and vertical font metrics (`ascent` and `descent`).
* **OpenType Feature Transfer (`GSUB`)**: Extracts OpenType layout features (ligatures, stylistic sets, small caps, etc.) from the Thin master via a temporary `.fea` file and merges them into every generated weight.
* **Class & Pair Kerning Interpolation (`GPOS`)**: Extracts both class-based kerning tables and flat kerning pairs from both masters and interpolates values across all weights.
* **Safe Topology Fallback**: Automatically detects missing glyphs or mismatched contour/point counts between masters and safely falls back to the Thin master outline without crashing.
* **Cross-Platform Style Linking**:
  * **RIBBI Naming (Windows / Microsoft Office)**: Links `Regular` and `Bold` under the base family name while assigning separate family entries for other weights (`<Family> <Weight>`).
  * **Preferred Family / Subfamily (Adobe / Figma / macOS)**: Populates SFNT `Preferred Family` and `Preferred Styles` records so all 9 weights group cleanly under a single family dropdown.
* **Multiple Export Formats**: Supports exporting directly to `.otf`, `.ttf`, `.ufo`, and `.sfd`.
* **Selective Glyph Generation**: Generates either the currently selected glyphs in the Thin master or the entire glyph set if no selection is active.

#### 📋 Requirements

* **FontForge** (with Python scripting support enabled)
* **Two Compatible Master Fonts**:
  1. Both masters must share the exact same **EM size** (e.g., `1000` or `2048`).
  2. Corresponding glyphs must have matching **contour counts**, **point counts**, **contour directions**, and **starting points** for smooth interpolation.

#### 🚀 Installation

Place `interpolate_style_linked_family.py` into your FontForge user plugins directory so it loads automatically in the GUI menu:

* **Windows**:
  ```text
  %APPDATA%\FontForge\python\
  ```
* **macOS**:
  ```text
  ~/Library/Application Support/FontForge/python/
  ```
* **Linux**:
  ```text
  ~/.config/FontForge/python/
  ```

Restart FontForge after copying the file. The script will appear under **Tools → Font → Generate Static Family** (or **Font → Generate Static Family** depending on your FontForge version).

#### 🛠️ Usage

1. **Open the Thin Master First**: Open your lightest master (`0.0` weight) in FontForge and ensure its window is the **active font**.
2. **Open the Black Master Second**: Open your heaviest master (`1.0` weight) in FontForge.
3. *(Optional)* **Select Specific Glyphs**: If you only want to test or export a subset of characters, highlight them in the Thin master's font view. Leave all unselected to export the full font.
4. **Run the Script**: Navigate to **Font → Generate Static Family** in the top menu bar.
5. **Configure Output Parameters**: In the dialog prompt, enter three comma-separated values:
   ```text
   Base Name, Format (.otf/.ttf/.ufo/.sfd), Output Folder
   ```
   **Example:**
   ```text
   InterNeue, .otf, /Users/designer/Fonts/Output
   ```
6. **Review Summary**: Once complete, a notification window will display the total number of generated weights, interpolated/missing/mismatched glyph counts, GSUB status, and interpolated kerning statistics.

#### 📊 Weight & Style Linking Matrix

The script uses the following interpolation factors, OS/2 weight classes, and SFNT naming rules:

| Style Name | Factor | OS/2 Weight | SFNT Family (RIBBI) | SFNT SubFamily | Preferred Family | Preferred Styles |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Thin** | `0.000` | `100` | `<Base> Thin` | `Regular` | `<Base>` | `Thin` |
| **ExtraLight** | `0.125` | `200` | `<Base> ExtraLight` | `Regular` | `<Base>` | `ExtraLight` |
| **Light** | `0.250` | `300` | `<Base> Light` | `Regular` | `<Base>` | `Light` |
| **Regular** | `0.375` | `400` | `<Base>` | `Regular` | `<Base>` | `Regular` |
| **Medium** | `0.500` | `500` | `<Base> Medium` | `Regular` | `<Base>` | `Medium` |
| **SemiBold** | `0.625` | `600` | `<Base> SemiBold` | `Regular` | `<Base>` | `SemiBold` |
| **Bold** | `0.750` | `700` | `<Base>` | `Bold` | `<Base>` | `Bold` |
| **ExtraBold** | `0.875` | `800` | `<Base> ExtraBold` | `Regular` | `<Base>` | `ExtraBold` |
| **Black** | `1.000` | `900` | `<Base> Black` | `Regular` | `<Base>` | `Black` |

#### ⚠️ Troubleshooting & Notes

* **Mismatch Count > 0**: If the summary reports `Mismatch` glyphs, check that those glyphs have identical point structures and contour orders in both masters. Use **Element → Correct Direction** and **Element → Set Start Point** in FontForge to fix incompatible outlines.
* **Kerning Extraction**: When exporting `GSUB` features, existing `feature kern { ... } kern;` blocks are stripped from the temporary feature file so interpolated `GPOS` kerning tables do not conflict with static Thin kerning.
* **Open Contours**: The outline drawer supports both closed paths and open contours, preserving curve types (`cubic` vs. `quadratic`).

#### 📄 License

Copyright © 2026 **Stefan Peev**  
Released under the [MIT License](https://opensource.org).

