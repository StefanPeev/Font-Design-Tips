"""
Transform to Exact Units (FontForge Script)

A Python plugin for FontForge that resizes contours and entire glyphs using
exact font units (em-units) rather than percentages. Integrates into the
Tools menu with a step-by-step wizard supporting proportional/non-proportional
scaling, anchor selection, advance width scaling, and batch processing.

Copyright (c) 2026 Stefan Peev
License: MIT License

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
"""
import fontforge
import psMat

def transform_single_glyph(glyph, mode, axis, target_w, target_h, anchor, scale_advance):
    xmin, ymin, xmax, ymax = glyph.boundingBox()
    cur_w = xmax - xmin
    cur_h = ymax - ymin

    # Skip empty glyphs (like space) without throwing an error
    if cur_w == 0 or cur_h == 0:
        return

    # 1. Calculate scale factors
    if mode == "proportional":
        if axis == "width":
            scale_x = target_w / cur_w
            scale_y = scale_x
        else:  # axis == "height"
            scale_y = target_h / cur_h
            scale_x = scale_y
    else:  # non-proportional
        scale_x = (target_w / cur_w) if target_w is not None else 1.0
        scale_y = (target_h / cur_h) if target_h is not None else 1.0

    # 2. Determine anchor point
    if anchor == "bl":
        cx, cy = xmin, ymin
    elif anchor == "origin":
        cx, cy = 0.0, 0.0
    else:  # "center"
        cx = (xmin + xmax) / 2.0
        cy = (ymin + ymax) / 2.0

    # 3. Build and apply contour transformation
    to_origin = psMat.translate(-cx, -cy)
    scale_mat = psMat.scale(scale_x, scale_y)
    from_origin = psMat.translate(cx, cy)
    final_matrix = psMat.compose(psMat.compose(to_origin, scale_mat), from_origin)

    glyph.preserveLayerAsUndo()
    glyph.transform(final_matrix)
    glyph.round()

    # 4. Scale the glyph's advance width (spacing) if enabled
    if scale_advance and scale_x != 1.0:
        glyph.width = round(glyph.width * scale_x)


def transform_exact_units_dialog(junk, glyph_or_font):
    is_font_view = isinstance(glyph_or_font, fontforge.font)

    if is_font_view:
        glyphs = list(glyph_or_font.selection.byGlyphs)
        if not glyphs:
            fontforge.postError("Error", "No glyphs selected in Font View.")
            return
        header = f"Selected Glyphs: {len(glyphs)}\n"
        default_w = "500"
        default_h = "700"
    else:
        glyphs = [glyph_or_font]
        xmin, ymin, xmax, ymax = glyph_or_font.boundingBox()
        cur_w = round(xmax - xmin)
        cur_h = round(ymax - ymin)
        if cur_w == 0 or cur_h == 0:
            fontforge.postError("Error", "Selection has zero width or height.")
            return
        header = f"Current Size: {cur_w} x {cur_h} units\n"
        default_w = str(cur_w)
        default_h = str(cur_h)

    # State variables remembered across Back / Forward clicks
    mode = "proportional"
    axis = "width"
    w_val = default_w
    h_val = default_h
    target_w = float(default_w)
    target_h = float(default_h)
    anchor = "center"
    scale_advance = is_font_view

    step = 1
    while 1 <= step <= 4:
        # --- STEP 1: Transform Mode ---
        if step == 1:
            buttons = ["Proportional", "Non-Proportional", "Forward >", "Cancel"]
            choice = fontforge.ask(
                "Step 1 of 4: Transform Mode",
                header + f"Current setting: {mode.capitalize()}\nChoose scaling mode:",
                buttons
            )
            if choice == 0:
                mode = "proportional"
                step = 2
            elif choice == 1:
                mode = "non-proportional"
                step = 2
            elif choice == 2:  # Forward >
                step = 2
            else:
                return

        # --- STEP 2: Target Dimensions ---
        elif step == 2:
            if mode == "proportional":
                buttons = ["Set Width (Auto Height)", "Set Height (Auto Width)", "< Back", "Forward >", "Cancel"]
                choice = fontforge.ask(
                    "Step 2 of 4: Proportional Axis",
                    f"Current setting: Set {axis.capitalize()} ({w_val if axis == 'width' else h_val} units)\nWhich dimension do you want to set?",
                    buttons
                )
                if choice == 2:  # < Back
                    step = 1
                    continue
                elif choice == 3:  # Forward >
                    step = 3
                    continue
                elif choice == 4 or choice == -1:
                    return

                if choice == 0:
                    axis = "width"
                    inp = fontforge.askString(
                        "Step 2: Proportional Width",
                        "Enter Target Width in units (click Cancel to go Back):",
                        w_val
                    )
                    if inp is None:
                        continue  # Stays on Step 2 (acts as Back)
                    try:
                        target_w = float(inp)
                        w_val = inp
                        step = 3
                    except ValueError:
                        fontforge.postError("Invalid Input", "Please enter a valid number.")

                elif choice == 1:
                    axis = "height"
                    inp = fontforge.askString(
                        "Step 2: Proportional Height",
                        "Enter Target Height in units (click Cancel to go Back):",
                        h_val
                    )
                    if inp is None:
                        continue
                    try:
                        target_h = float(inp)
                        h_val = inp
                        step = 3
                    except ValueError:
                        fontforge.postError("Invalid Input", "Please enter a valid number.")

            else:  # Non-Proportional
                buttons = ["Edit Width & Height", "< Back", "Forward >", "Cancel"]
                choice = fontforge.ask(
                    "Step 2 of 4: Non-Proportional Size",
                    f"Current target: {w_val or 'Keep'} x {h_val or 'Keep'} units",
                    buttons
                )
                if choice == 1:  # < Back
                    step = 1
                    continue
                elif choice == 2:  # Forward >
                    step = 3
                    continue
                elif choice == 3 or choice == -1:
                    return

                w_inp = fontforge.askString(
                    "Step 2a: Target Width",
                    "Enter Target Width (leave blank to keep, Cancel to go Back):",
                    w_val
                )
                if w_inp is None:
                    continue

                h_inp = fontforge.askString(
                    "Step 2b: Target Height",
                    "Enter Target Height (leave blank to keep, Cancel to go Back):",
                    h_val
                )
                if h_inp is None:
                    continue

                try:
                    target_w = float(w_inp) if w_inp.strip() else None
                    target_h = float(h_inp) if h_inp.strip() else None
                    w_val = w_inp
                    h_val = h_inp
                    step = 3
                except ValueError:
                    fontforge.postError("Invalid Input", "Please enter valid numbers.")

        # --- STEP 3: Anchor Point ---
        elif step == 3:
            anchor_names = {"center": "Center", "bl": "Bottom-Left", "origin": "Origin (0,0)"}
            buttons = ["Center", "Bottom-Left", "Origin (0,0)", "< Back", "Forward >", "Cancel"]
            choice = fontforge.ask(
                "Step 3 of 4: Anchor Point",
                f"Current setting: {anchor_names[anchor]}\nScale from which anchor point?",
                buttons
            )
            if choice in (0, 1, 2):
                anchor = ["center", "bl", "origin"][choice]
                step = 4
            elif choice == 3:  # < Back
                step = 2
            elif choice == 4:  # Forward >
                step = 4
            else:
                return

        # --- STEP 4: Advance Width / Spacing ---
        elif step == 4:
            spacing_label = "Yes (Scale Spacing)" if scale_advance else "No (Keep Spacing)"
            buttons = ["Yes (Scale Spacing)", "No (Keep Spacing)", "< Back", "Apply Now", "Cancel"]
            choice = fontforge.ask(
                "Step 4 of 4: Advance Width (Spacing)",
                f"Current setting: {spacing_label}\nScale the glyph's advance width proportionally?",
                buttons
            )
            if choice == 0:
                scale_advance = True
                break  # Apply immediately
            elif choice == 1:
                scale_advance = False
                break  # Apply immediately
            elif choice == 2:  # < Back
                step = 3
            elif choice == 3:  # Apply Now (uses current default/saved setting)
                break
            else:
                return

    # Execute across all selected glyphs
    for g in glyphs:
        transform_single_glyph(g, mode, axis, target_w, target_h, anchor, scale_advance)


# Register into both Glyph View and Font View Tools menus
fontforge.registerMenuItem(
    callback=transform_exact_units_dialog,
    enable=None,
    context=("Glyph", "Font"),
    name="Transform to Exact Units..."
)
