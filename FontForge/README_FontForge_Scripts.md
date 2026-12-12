# FontForge Python Scripts

A collection of Python automation scripts for **FontForge**, designed to streamline the creation of fonts.

**Author:** Stefan Peev ([https://github.com/StefanPeev](https://github.com/StefanPeev))

---

## Table of Contents

1. [Overview & Script Index](#overview--script-index)
2. [Installation](#installation)
3. [Scripts Documentation](#scripts-documentation)
   - [1. FontForge Simplepolator v.2.0](#1-fontforge-simplepolator-v.2.0)
   - [2. FontForge Layer Manager](#2-fontforge-layer-manager)
   - [3. Adjust Anchors (FontLab 9)](#3-adjust-anchors-fontlab-9)
   - [4. Anchor Names (FontLab 9)](#4-anchor-names-fontlab-9)
4. [License & Disclaimer](#license--disclaimer)

---

## Overview & Script Index

| Script Name | File | Purpose | Scope |
| :--- | :--- | :--- | :--- |
| [**FontForge Simplepolator v.2.0**](#1-fontforge-simplepolator-v.2.0) | `simplepolator.py` | A FontForge plug-in to generate interpolated glyph instances ("children") between two compatible master characters directly from the **Tools** menu. | - |
| [**FontForge Layer Manager**](#2-fontforge-layer-manager) | `layer_manager.py` | A lightweight, GUI-driven Python plugin for **FontForge** that simplifies batch layer management across a single active glyph, a custom selection of glyphs, or an entire font project. | - |
| [**Interpolate Style Linked Family**](#3-interpolate-style-linked-family) | `interpolate_style_linked_family.py` | Interactive dialog with nudge buttons and keyboard shortcuts (`±1`, `±5`, `±20`) for real-time anchor tuning. | - |
| [**FontForge Static Font Family Generator**](#4-FontForge-Static-Font-Family-Generator) | `generate_style_linked_family.py` | A Python script for FontForge that interpolates between two font masters (Thin and Black) to generate a complete 9-weight static font family in a single click, complete with cross-platform OpenType style linking. | - |

---

## Installation

Place the Python script in FontForge's Python startup directory so it loads automatically when FontForge starts.

### 1. Standard Installations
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

### 2. Portable Installations (Windows)
1. Locate your portable FontForge directory and open the Python startup folder:
   ```text
   <FontForgePortable>\share\fontforge\python\
   ```
   *(Create the `python` folder if it does not already exist. You can verify the exact startup paths inside FontForge via **File > Execute Script...** by running `import fontforge; fontforge.postNotice("Paths", str(fontforge.scriptPath()))`.)*
2. Copy `[script_name].py` into that folder.

### 3. Activate
Completely restart **FontForge** after copying the file.

---

## Scripts Documentation

### 1. FontForge Simplepolator v.2.0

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


