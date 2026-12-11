# FontForge Static Font Family Generator (`generate_style_linked_family.py`)

A Python script for [FontForge](https://fontforge.org) that interpolates between two font masters (**Thin** and **Black**) to generate a complete 9-weight static font family in a single click, complete with cross-platform OpenType style linking.

## Features

* **Full 9-Weight Interpolation:** Generates **Thin**, **ExtraLight**, **Light**, **Regular**, **Medium**, **SemiBold**, **Bold**, **ExtraBold**, and **Black** from two compatible masters.
* **Flexible Master Setup:** Reads the light master from your active Foreground layer (`0.0`) and pulls the heavy master (`1.0`) either from a second open font in FontForge or directly from your active font's Background layer.
* **Advance Width Interpolation:** Automatically interpolates glyph widths (sidebearings) between the two open masters.
* **Cross-Platform OpenType Style Linking:** Configures both legacy **RIBBI** naming (`Family` / `SubFamily` for Windows and Microsoft Office) and **Preferred Family / Subfamily** SFNT records (for Adobe Creative Cloud, Figma, and macOS) so all 9 weights group cleanly under one family menu while preserving `Bold` button linking.
* **Multiple Export Formats:** Supports generating binary fonts (`.otf`, `.ttf`) as well as saving editable project sources (`.ufo`, `.sfd`).
* **Crash-Safe Architecture:** Reuses a single font container and draws outlines directly via `glyphPen()` to avoid FontForge GUI/memory segmentation faults during batch generation.

---

## Weight & Interpolation Scale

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

---

## Master Requirements

For successful interpolation, your **Thin** and **Black** masters must be point-compatible:

1. **Matching Contour Counts:** Each glyph must have the exact same number of contours in both masters.
2. **Matching Point Counts & Order:** Each corresponding contour must have the same number of points, identical starting points, and matching path directions (clockwise/counter-clockwise).
3. **Outlines Over References:** Composite glyphs (such as accented characters) should have their references unlinked (`Edit > Unlink Reference`) before running the script so their contours can be interpolated.

---

## Installation

You can run the script directly via FontForge's built-in script execution dialog, or install it permanently into your **Tools** menu:

1. Download `generate_style_linked_family.py`.
2. Locate your FontForge user preferences script folder:
   * **Windows:** `C:\Users\<YourUsername>\AppData\Roaming\FontForge\python\`
   * **macOS:** `~/.config/fontforge/python/` or `~/Library/Application Support/FontForge/python/`
   * **Linux:** `~/.config/fontforge/python/`
3. Copy `generate_style_linked_family.py` into that `python` folder (create the folder if it does not exist).
4. Restart FontForge. The script will now appear under **Tools** in the top menu bar.

---

## How to Use

### Method 1: Using Two Open Fonts (Recommended)
1. Open both your **Thin** font and your **Black** font in FontForge.
2. Make sure the **Thin** font window is the active window.
3. *(Optional)* Select specific glyphs if you only want to export a subset; otherwise, leave nothing selected to export the entire font.
4. Run the script via **Tools > generate_style_linked_family** (or **File > Execute Script...**).
5. In the dialog prompt, enter the **Base Font Name**, **File Format**, and **Output Directory** separated by commas:
   ```text
   MyFont, .otf, C:\Users\Name\Desktop\Output
   ```
6. Click **OK**. The script will copy the heavy master outlines into the background layer, interpolate all 9 weights, and display a summary report showing how many glyphs were processed or skipped.

### Method 2: Using Foreground and Background Layers
1. Open a single font where the **Foreground** layer contains the **Thin** master and the **Background** layer contains the **Black** master.
2. Run the script and enter your desired Base Name, Format, and Output Folder.

---

## How It Works Under the Hood

1. **Master Synchronization:** Checks `fontforge.fonts()` for a second open font. If found, it copies each glyph's active foreground layer into index `0` (Background) of the active font and calculates proportional advance widths.
2. **Compatibility Validation:** Before drawing, each glyph is verified for matching contour counts and point-per-contour counts. Incompatible glyphs are safely skipped and tallied in the final diagnostic report rather than halting execution.
3. **Direct `glyphPen` Construction:** Calculates rounded `(x, y)` coordinates for every on-curve and off-curve point (`p1 + (p2 - p1) * factor`) and draws them directly into a reusable `fontforge.font()` container via `glyphPen()`, supporting both cubic (PostScript/OTF) and quadratic (TrueType/TTF) splines.
4. **SFNT Name Table & RIBBI Style Linking:**
   * **Regular** and **Bold** share the base family name (`MyFont`) under Legacy Family (`Name ID 1`) with `Regular` and `Bold` subfamilies (`Name ID 2`), enabling automatic bold toggling in word processors.
   * All other weights receive `<BaseName> <Style>` under Legacy Family (`Name ID 1`) with `Regular` subfamily (`Name ID 2`) so Windows does not hide non-RIBBI weights.
   * All 9 fonts share `<BaseName>` under Preferred Family (`Name ID 16`) and their true weight name under Preferred Subfamily (`Name ID 17`) for unified grouping in professional design software.

---

## License

Copyright (c) 2026 [Stefan Peev](https://github.com)

This project is licensed under the **MIT License**. See the header in `generate_style_linked_family.py` for full license terms and disclaimer.
# FontForge Static Font Family Generator (`generate_style_linked_family.py`)

A Python script for [FontForge](https://fontforge.org) that interpolates between two font masters (**Thin** and **Black**) to generate a complete 9-weight static font family in a single click, complete with cross-platform OpenType style linking.

## Features

* **Full 9-Weight Interpolation:** Generates **Thin**, **ExtraLight**, **Light**, **Regular**, **Medium**, **SemiBold**, **Bold**, **ExtraBold**, and **Black** from two compatible masters.
* **Flexible Master Setup:** Reads the light master from your active Foreground layer (`0.0`) and pulls the heavy master (`1.0`) either from a second open font in FontForge or directly from your active font's Background layer.
* **Advance Width Interpolation:** Automatically interpolates glyph widths (sidebearings) between the two open masters.
* **Cross-Platform OpenType Style Linking:** Configures both legacy **RIBBI** naming (`Family` / `SubFamily` for Windows and Microsoft Office) and **Preferred Family / Subfamily** SFNT records (for Adobe Creative Cloud, Figma, and macOS) so all 9 weights group cleanly under one family menu while preserving `Bold` button linking.
* **Multiple Export Formats:** Supports generating binary fonts (`.otf`, `.ttf`) as well as saving editable project sources (`.ufo`, `.sfd`).
* **Crash-Safe Architecture:** Reuses a single font container and draws outlines directly via `glyphPen()` to avoid FontForge GUI/memory segmentation faults during batch generation.

---

## Weight & Interpolation Scale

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

---

## Master Requirements

For successful interpolation, your **Thin** and **Black** masters must be point-compatible:

1. **Matching Contour Counts:** Each glyph must have the exact same number of contours in both masters.
2. **Matching Point Counts & Order:** Each corresponding contour must have the same number of points, identical starting points, and matching path directions (clockwise/counter-clockwise).
3. **Outlines Over References:** Composite glyphs (such as accented characters) should have their references unlinked (`Edit > Unlink Reference`) before running the script so their contours can be interpolated.

---

## Installation

You can run the script directly via FontForge's built-in script execution dialog, or install it permanently into your **Tools** menu:

1. Download `generate_style_linked_family.py`.
2. Locate your FontForge user preferences script folder:
   * **Windows:** `C:\Users\<YourUsername>\AppData\Roaming\FontForge\python\`
   * **macOS:** `~/.config/fontforge/python/` or `~/Library/Application Support/FontForge/python/`
   * **Linux:** `~/.config/fontforge/python/`
3. Copy `generate_style_linked_family.py` into that `python` folder (create the folder if it does not exist).
4. Restart FontForge. The script will now appear under **Tools** in the top menu bar.

---

## How to Use

### Method 1: Using Two Open Fonts (Recommended)
1. Open both your **Thin** font and your **Black** font in FontForge.
2. Make sure the **Thin** font window is the active window.
3. *(Optional)* Select specific glyphs if you only want to export a subset; otherwise, leave nothing selected to export the entire font.
4. Run the script via **Tools > generate_style_linked_family** (or **File > Execute Script...**).
5. In the dialog prompt, enter the **Base Font Name**, **File Format**, and **Output Directory** separated by commas:
   ```text
   MyFont, .otf, C:\Users\Name\Desktop\Output
   ```
6. Click **OK**. The script will copy the heavy master outlines into the background layer, interpolate all 9 weights, and display a summary report showing how many glyphs were processed or skipped.

### Method 2: Using Foreground and Background Layers
1. Open a single font where the **Foreground** layer contains the **Thin** master and the **Background** layer contains the **Black** master.
2. Run the script and enter your desired Base Name, Format, and Output Folder.

---

## How It Works Under the Hood

1. **Master Synchronization:** Checks `fontforge.fonts()` for a second open font. If found, it copies each glyph's active foreground layer into index `0` (Background) of the active font and calculates proportional advance widths.
2. **Compatibility Validation:** Before drawing, each glyph is verified for matching contour counts and point-per-contour counts. Incompatible glyphs are safely skipped and tallied in the final diagnostic report rather than halting execution.
3. **Direct `glyphPen` Construction:** Calculates rounded `(x, y)` coordinates for every on-curve and off-curve point (`p1 + (p2 - p1) * factor`) and draws them directly into a reusable `fontforge.font()` container via `glyphPen()`, supporting both cubic (PostScript/OTF) and quadratic (TrueType/TTF) splines.
4. **SFNT Name Table & RIBBI Style Linking:**
   * **Regular** and **Bold** share the base family name (`MyFont`) under Legacy Family (`Name ID 1`) with `Regular` and `Bold` subfamilies (`Name ID 2`), enabling automatic bold toggling in word processors.
   * All other weights receive `<BaseName> <Style>` under Legacy Family (`Name ID 1`) with `Regular` subfamily (`Name ID 2`) so Windows does not hide non-RIBBI weights.
   * All 9 fonts share `<BaseName>` under Preferred Family (`Name ID 16`) and their true weight name under Preferred Subfamily (`Name ID 17`) for unified grouping in professional design software.

---

## License

Copyright (c) 2026 [Stefan Peev](https://github.com)

This project is licensed under the **MIT License**. See the header in `generate_style_linked_family.py` for full license terms and disclaimer.
