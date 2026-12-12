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
   - [3. Adjust Anchors (FontLab 9)](#3-adjust-anchors-fontlab-9)
   - [4. Anchor Names (FontLab 9)](#4-anchor-names-fontlab-9)
4. [License & Disclaimer](#license--disclaimer)

---

## Overview & Script Index

| Script Name | File | Purpose | Scope |
| :--- | :--- | :--- | :--- |
| [**FontForge Simplepolator**](#1-fontforge-simplepolator) | `simplepolator.py` | A FontForge plug-in to generate interpolated glyph instances ("children") between two compatible master characters directly from the **Tools** menu. | - |
| [**FontForge Layer Manager**](#2-fontforge-layer-manager) | `layer_manager.py` | A lightweight, GUI-driven Python plugin for **FontForge** that simplifies batch layer management across a single active glyph, a custom selection of glyphs, or an entire font project. | - |
| [**Interpolate Style Linked Family**](#3-interpolate-style-linked-family) | `interpolate_style_linked_family.py` | Interactive dialog with nudge buttons and keyboard shortcuts (`±1`, `±5`, `±20`) for real-time anchor tuning. | - |
| [**FontForge Static Font Family Generator**](#4-FontForge-Static-Font-Family-Generator) | `generate_style_linked_family.py` | A Python script for FontForge that interpolates between two font masters (Thin and Black) to generate a complete 9-weight static font family in a single click, complete with cross-platform OpenType style linking. | - |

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

---

#### Features

- **Tools Menu Integration:** Registers directly under **Tools > Simplepolator** in FontForge's Font view.
- **Smart Selection Guard:** Automatically enables the menu item only when **exactly 2 glyphs** are selected (otherwise grayed out).
- **Automatic Compatibility Check:** Verifies contour counts, point counts per contour, and component reference counts between both selected glyphs before interpolating, reporting exact mismatches if found.
- **Interactive Step Prompt:** Prompts for the desired number of intermediate interpolated glyphs (default: `5`) each time the tool is executed.
- **Automatic Advance Width Interpolation:** Linearly interpolates both foreground outlines and glyph advance widths, creating unencoded glyph slots named `<glyphname>.interp_<percentage>`.

---

#### Activate
Completely restart **FontForge** after copying the file.

---

#### Usage

1. Open your font in **FontForge** (Font view).
2. Select **exactly 2 compatible glyphs** (e.g., a Light master glyph and a Bold master glyph).
3. In the top menu bar, click **Tools > Simplepolator**.
   - *If fewer or more than 2 glyphs are selected, **Simplepolator** will appear grayed out.*
   - *If the two glyphs have different contour, point, or reference counts, a warning dialog will display the exact mismatch.*
4. Enter the number of intermediate children you want to generate (e.g., `5`) and click **OK**.
5. FontForge will generate the new interpolated glyphs at the end of the font table named `<first_glyph>.interp_16`, `<first_glyph>.interp_33`, etc.

---

#### License & Credits

- **Copyright (c) 2012**, Dave Crossland (`dave@understandingfonts.com`)
- **Copyright (c) 2012**, Michal Nowakowski (`miszka@limes.com.pl`)
- **Copyright (c) 2026**, Stefan Peev (`localfonts.eu@gmail.com`)

Licensed under the **BSD 3-Clause License**. See the header inside `simplepolator.py` for full license terms.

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

