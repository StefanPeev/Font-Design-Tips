# SCRIPT NAME: Convert_SVG_and_Expand_Strokes_All_Masters_FL9.py
# DESCRIPTION: Converts placed SVG artwork into editable contours, ungroups elements,
#              and expands live strokes across all masters for selected glyphs in FontLab 9,
#              then closes the active glyph tab when finished.
# COPYRIGHT:   (c) 2026 Stefan Peev (https://github.com). All rights reserved.
# LICENSE:     MIT
# DISCLAIMER:  Permission is hereby granted, free of charge, to any person obtaining a copy
#              of this software and associated documentation files (the "Software"), to deal
#              in the Software without restriction, including without limitation the rights
#              to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#              copies of the Software, and to permit persons to whom the Software is
#              furnished to do so, subject to the following conditions:
#
#              The above copyright notice and this permission notice shall be included in all
#              copies or substantial portions of the Software.
#
#              THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#              IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#              FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#              AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#              LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#              OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#              SOFTWARE.

import FL as legacy
import fontlab as fl
from PythonQt import QtCore, QtGui


def get_all_actions():
    actions = {}
    for widget in QtGui.QApplication.allWidgets():
        for action in widget.actions():
            clean_text = action.text.replace("&", "").strip()
            if clean_text:
                actions.setdefault(clean_text, []).append(action)
    return actions


def pick_enabled_action(actions_map, candidates):
    for name in candidates:
        for act in actions_map.get(name, []):
            if act.enabled:
                return act
    return None


def get_selected_indices(font):
    indices = []
    for i in range(len(font.glyphs)):
        try:
            if legacy.fl.Selected(i):
                indices.append(i)
        except Exception:
            pass
    return indices


def run_on_current_master(make_svg_editable, expand_strokes):
    # Step 1: Make SVG Editable
    if make_svg_editable:
        actions_map = get_all_actions()
        act_select_all = pick_enabled_action(actions_map, ["Select All"])
        if act_select_all:
            act_select_all.trigger()
            QtGui.QApplication.processEvents()

        actions_map = get_all_actions()
        act_svg = pick_enabled_action(actions_map, ["Make SVG Editable"])
        if act_svg:
            act_svg.trigger()
            QtGui.QApplication.processEvents()

    # Step 2: Ungroup converted SVG elements (if grouped) and re-select all contours
    actions_map = get_all_actions()
    act_select_all = pick_enabled_action(actions_map, ["Select All"])
    if act_select_all:
        act_select_all.trigger()
        QtGui.QApplication.processEvents()

    actions_map = get_all_actions()
    act_ungroup = pick_enabled_action(actions_map, ["Ungroup", "Ungroup All"])
    if act_ungroup:
        act_ungroup.trigger()
        QtGui.QApplication.processEvents()

    # Step 3: Re-select all elements and refresh actions so Expand Stroke is enabled
    if expand_strokes:
        actions_map = get_all_actions()
        act_select_all = pick_enabled_action(actions_map, ["Select All"])
        if act_select_all:
            act_select_all.trigger()
            QtGui.QApplication.processEvents()

        actions_map = get_all_actions()
        act_stroke = pick_enabled_action(actions_map, ["Expand Stroke"])
        if act_stroke:
            act_stroke.trigger()
            QtGui.QApplication.processEvents()


def close_active_glyph_tab():
    if fl.CurrentGlyph() is None:
        return
    target = QtGui.QApplication.focusWidget() or QtGui.QApplication.activeWindow()
    if target:
        press = QtGui.QKeyEvent(QtCore.QEvent.KeyPress, QtCore.Qt.Key_F4, QtCore.Qt.ControlModifier)
        release = QtGui.QKeyEvent(QtCore.QEvent.KeyRelease, QtCore.Qt.Key_F4, QtCore.Qt.ControlModifier)
        QtGui.QApplication.sendEvent(target, press)
        QtGui.QApplication.sendEvent(target, release)
        QtGui.QApplication.processEvents()


def process_glyphs(make_svg_editable=True, expand_strokes=True, all_masters=True, close_tab=True):
    font = fl.CurrentFont()
    if not font:
        print("Error: No active font open.")
        return

    pkg = fl.flPackage(font)
    master_names = list(pkg.masters) if (all_masters and pkg.masters) else [None]
    original_master = pkg.master if hasattr(pkg, "master") else None

    indices = get_selected_indices(font)
    if indices:
        target_indices = indices
    elif fl.CurrentGlyph() is not None:
        current_name = fl.CurrentGlyph().name
        target_indices = [i for i, g in enumerate(font.glyphs) if g.name == current_name]
    else:
        print("Error: Please select at least one glyph.")
        return

    for m_name in master_names:
        if m_name is not None:
            pkg.setMaster(m_name, True)
            QtGui.QApplication.processEvents()

        for idx in target_indices:
            legacy.fl.EditGlyph(idx)
            QtGui.QApplication.processEvents()

            run_on_current_master(make_svg_editable, expand_strokes)

    if original_master and len(master_names) > 1:
        pkg.setMaster(original_master, True)
        QtGui.QApplication.processEvents()

    if close_tab:
        close_active_glyph_tab()

    font.update()
    fl.UpdateAll()
    print(f"Done. Processed {len(target_indices)} glyph(s) across {len(master_names)} master(s).")


process_glyphs(
    make_svg_editable=True,
    expand_strokes=True,
    all_masters=True,
    close_tab=True
)
