# Interpolate Style-Linked Font Family (`interpolate_style_linked_family.py`)

A FontForge Python plugin that interpolates between two open master fonts (**Thin** and **Black**) to generate a complete, production-ready **9-weight static font family** with proper cross-platform OpenType style linking, OpenType layout features, and interpolated kerning.

---

## ✨ Features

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

---

## 📋 Requirements

* **FontForge** (with Python scripting support enabled)
* **Two Compatible Master Fonts**:
  1. Both masters must share the exact same **EM size** (e.g., `1000` or `2048`).
  2. Corresponding glyphs must have matching **contour counts**, **point counts**, **contour directions**, and **starting points** for smooth interpolation.

---

## 🚀 Installation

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

---

## 🛠️ Usage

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

---

## 📊 Weight & Style Linking Matrix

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

---

## ⚠️ Troubleshooting & Notes

* **Mismatch Count > 0**: If the summary reports `Mismatch` glyphs, check that those glyphs have identical point structures and contour orders in both masters. Use **Element → Correct Direction** and **Element → Set Start Point** in FontForge to fix incompatible outlines.
* **Kerning Extraction**: When exporting `GSUB` features, existing `feature kern { ... } kern;` blocks are stripped from the temporary feature file so interpolated `GPOS` kerning tables do not conflict with static Thin kerning.
* **Open Contours**: The outline drawer supports both closed paths and open contours, preserving curve types (`cubic` vs. `quadratic`).

---

## 📄 License

Copyright © 2026 **Stefan Peev**  
Released under the [MIT License](https://opensource.org).
