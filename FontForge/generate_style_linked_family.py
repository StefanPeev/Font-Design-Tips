"""
================================================================================
Script Name:    generate_style_linked_family.py
Description:    FontForge Python script that interpolates between two masters
                (Foreground layer = Thin [0.0], Background layer or second open
                font = Black [1.0]) to generate a complete 9-weight static font
                family (Thin, ExtraLight, Light, Regular, Medium, SemiBold,
                Bold, ExtraBold, Black).

                Automatically applies cross-platform OpenType style linking
                (RIBBI naming for Office/Windows and Preferred Family/Subfamily
                SFNT records for Adobe/Figma) and supports exporting to .otf,
                .ttf, .ufo, and .sfd formats.

Copyright (c) 2026 Stefan Peev (https://github.com)

MIT License
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

DISCLAIMER:
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
================================================================================
"""

import fontforge
import os

WEIGHTS = [
    ("Thin",       0.000, 100),
    ("ExtraLight", 0.125, 200),
    ("Light",      0.250, 300),
    ("Regular",    0.375, 400),
    ("Medium",     0.500, 500),
    ("SemiBold",   0.625, 600),
    ("Bold",       0.750, 700),
    ("ExtraBold",  0.875, 800),
    ("Black",      1.000, 900),
]

target_font = fontforge.activeFont()
fg_layer_name = target_font.activeLayer
bg_layer_idx = 0

open_fonts = fontforge.fonts()
source_font = None
for f in open_fonts:
    if f != target_font:
        source_font = f
        break

if target_font.path:
    default_dir = os.path.dirname(target_font.path)
    raw_name = os.path.splitext(os.path.basename(target_font.path))[0]
else:
    default_dir = os.path.expanduser("~")
    raw_name = target_font.familyname if target_font.familyname else "MyFont"

base_family = raw_name.split("-")[0].strip()

user_input = fontforge.askString(
    "Generate Static Font Family (Style Linked)",
    "Enter Base Name, Format (.otf, .ttf, .ufo), and Output Folder separated by commas:",
    f"{base_family}, .otf, {default_dir}"
)

if not user_input or user_input.count(",") < 2:
    raise SystemExit

parts = [p.strip() for p in user_input.split(",", 2)]
family_name = parts[0]
file_ext = parts[1].lower()
out_dir = parts[2]

if not file_ext.startswith("."):
    file_ext = "." + file_ext

if not os.path.exists(out_dir):
    fontforge.postError("Directory Error", f"Output folder does not exist:\n{out_dir}")
    raise SystemExit

selected_glyphs = list(target_font.selection.byGlyphs)
if not selected_glyphs:
    selected_glyphs = list(target_font.glyphs())

if source_font:
    src_fg_name = source_font.activeLayer
    for glyph in selected_glyphs:
        g_name = glyph.glyphname
        if g_name in source_font:
            glyph.layers[bg_layer_idx] = source_font[g_name].layers[src_fg_name]

def apply_style_linking(font_obj, base_family_name, style_name, os2_weight):
    font_obj.fontname = f"{base_family_name}-{style_name}"
    font_obj.fullname = f"{base_family_name} {style_name}"
    font_obj.weight = style_name
    font_obj.os2_weight = os2_weight

    if style_name == "Regular":
        legacy_family = base_family_name
        legacy_subfamily = "Regular"
        mac_style = 0
    elif style_name == "Bold":
        legacy_family = base_family_name
        legacy_subfamily = "Bold"
        mac_style = 1
    else:
        legacy_family = f"{base_family_name} {style_name}"
        legacy_subfamily = "Regular"
        mac_style = 0

    font_obj.familyname = legacy_family
    font_obj.macstyle = mac_style

    font_obj.sfnt_names = ()
    for lang in ("English (US)", "English (British)"):
        font_obj.appendSFNTName(lang, "Family", legacy_family)
        font_obj.appendSFNTName(lang, "SubFamily", legacy_subfamily)
        font_obj.appendSFNTName(lang, "Fullname", f"{base_family_name} {style_name}")
        font_obj.appendSFNTName(lang, "PostScriptName", f"{base_family_name}-{style_name}")
        font_obj.appendSFNTName(lang, "Preferred Family", base_family_name)
        font_obj.appendSFNTName(lang, "Preferred Styles", style_name)

def draw_interpolated_contour(pen, c_fore, c_back, factor):
    n = len(c_fore)
    if n == 0:
        return

    pts = []
    for i in range(n):
        p1 = c_fore[i]
        p2 = c_back[i]
        nx = round(p1.x + (p2.x - p1.x) * factor)
        ny = round(p1.y + (p2.y - p1.y) * factor)
        pts.append((nx, ny, p1.on_curve))

    if c_fore.is_quadratic:
        pen.qCurveTo(*[(x, y) for x, y, _ in pts])
        if c_fore.closed:
            pen.closePath()
        else:
            pen.endPath()
        return

    start_idx = 0
    for i, (_, _, on_c) in enumerate(pts):
        if on_c:
            start_idx = i
            break

    pen.moveTo((pts[start_idx][0], pts[start_idx][1]))
    i = 1
    while i <= n:
        curr = pts[(start_idx + i) % n]
        if curr[2]:
            if i < n or not c_fore.closed:
                pen.lineTo((curr[0], curr[1]))
            i += 1
        else:
            c1 = curr
            c2 = pts[(start_idx + i + 1) % n]
            end_pt = pts[(start_idx + i + 2) % n]
            if not c2[2] and end_pt[2]:
                pen.curveTo((c1[0], c1[1]), (c2[0], c2[1]), (end_pt[0], end_pt[1]))
                i += 3
            else:
                pen.lineTo((c1[0], c1[1]))
                i += 1

    if c_fore.closed:
        pen.closePath()
    else:
        pen.endPath()

temp_font = fontforge.font()
temp_font.encoding = "UnicodeFull"
temp_font.em = target_font.em
temp_font.ascent = target_font.ascent
temp_font.descent = target_font.descent
temp_font.version = "1.0"
temp_font.os2_version = 4

notdef = temp_font.createChar(-1, ".notdef")
notdef.width = int(target_font.em // 2)

generated_files = []
last_stats = {"ok": 0, "empty_bg": 0, "mismatch": 0}

for style_name, factor, os2_weight in WEIGHTS:
    apply_style_linking(temp_font, family_name, style_name, os2_weight)

    stats = {"ok": 0, "empty_bg": 0, "mismatch": 0}

    for glyph in selected_glyphs:
        g_name = glyph.glyphname
        if g_name == ".notdef":
            continue

        fore_layer = glyph.layers[fg_layer_name]
        back_layer = glyph.layers[bg_layer_idx]

        if source_font and g_name in source_font:
            back_width = source_font[g_name].width
        else:
            back_width = glyph.width

        new_width = int(round(glyph.width + (back_width - glyph.width) * factor))

        if glyph.unicode != -1:
            new_glyph = temp_font.createChar(glyph.unicode, g_name)
        else:
            new_glyph = temp_font.createChar(-1, g_name)

        new_glyph.clear()
        new_glyph.width = new_width

        if len(fore_layer) == 0 and len(back_layer) == 0:
            stats["ok"] += 1
            continue

        if len(fore_layer) > 0 and len(back_layer) == 0:
            stats["empty_bg"] += 1
            continue

        if len(fore_layer) != len(back_layer):
            stats["mismatch"] += 1
            continue

        compatible = True
        for c_idx in range(len(fore_layer)):
            if len(fore_layer[c_idx]) != len(back_layer[c_idx]):
                compatible = False
                stats["mismatch"] += 1
                break

        if compatible:
            pen = new_glyph.glyphPen()
            for c_idx in range(len(fore_layer)):
                draw_interpolated_contour(pen, fore_layer[c_idx], back_layer[c_idx], factor)
            pen = None
            new_glyph.width = new_width
            stats["ok"] += 1

    last_stats = stats
    out_path = os.path.join(out_dir, f"{family_name}-{style_name}{file_ext}")

    try:
        if file_ext in [".ufo", ".sfd"]:
            temp_font.save(out_path)
        else:
            temp_font.generate(out_path, flags=("opentype",))
    except OSError as err:
        temp_font.close()
        fontforge.postError("Generation Error", f"Failed writing {out_path}:\n{err}")
        raise SystemExit

    generated_files.append(os.path.basename(out_path))

temp_font.close()

msg = (
    f"Generated {len(generated_files)} style-linked fonts in:\n{out_dir}\n\n"
    f"Per-font stats:\n"
    f"- Interpolated glyphs: {last_stats['ok']}\n"
    f"- Skipped (empty Back layer): {last_stats['empty_bg']}\n"
    f"- Skipped (point/contour mismatch): {last_stats['mismatch']}"
)
fontforge.postNotice("Family Generation Complete", msg)
