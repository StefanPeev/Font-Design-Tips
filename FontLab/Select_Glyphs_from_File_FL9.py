#FLM: Select Glyphs from File
# ---------------------------------------------------------------------------
# Script Name:  Select Glyphs from File
#
# File Name:    Select_Glyphs_from_File_FL9.py
#
# Description:  Opens a file picker dialog to load a .txt or .csv list of
#               glyph names (separated by lines, commas, semicolons, tabs,
#               spaces, or leading slashes) and selects matching glyphs in
#               the active FontLab 9 Font window.
# Credits:      Based on an idea by John Hudson (Tiro Typeworks).
#               Inspired by the FontLab Forum thread:
#               https://fontlab.com
#
# License:      MIT License
#
#               Permission is hereby granted, free of charge, to any person
#               obtaining a copy of this software and associated documentation
#               files (the "Software"), to deal in the Software without
#               restriction, including without limitation the rights to use,
#               copy, modify, merge, publish, distribute, sublicense, and/or
#               sell copies of the Software, and to permit persons to whom the
#               Software is furnished to do so, subject to the following
#               conditions:
#
#               The above copyright notice and this permission notice shall be
#               included in all copies or substantial portions of the Software.
#
# Disclaimer:   THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
#               KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
#               WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
#               AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
#               COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#               LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
#               OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
#               SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
# ---------------------------------------------------------------------------

import os
import FL as legacy
import fontlab as fl
from PythonQt import QtGui

font = fl.CurrentFont()

if not font:
    print("Error: No font is currently open.")
else:
    start_dir = os.path.join(os.path.expanduser("~"), "Desktop")
    file_path = QtGui.QFileDialog.getOpenFileName(
        None,
        "Select Glyph List File",
        start_dir,
        "Text & CSV Files (*.txt *.csv);;All Files (*)"
    )

    if file_path:
        try:
            with open(file_path, "r", encoding="utf-8-sig") as f:
                text = f.read()

            # Normalize delimiters, including '/' prefixes
            cleaned_text = (
                text.replace("/", "\n")
                .replace(",", "\n")
                .replace(";", "\n")
                .replace("\t", "\n")
                .replace(" ", "\n")
            )
            target_names = {line.strip() for line in cleaned_text.splitlines() if line.strip()}

            # Map glyph names to their exact font indices
            glyph_index_map = {g.name: idx for idx, g in enumerate(font.glyphs)}
            
            found_indices = []
            missing_glyphs = []

            for name in sorted(target_names):
                if name in glyph_index_map:
                    found_indices.append(glyph_index_map[name])
                else:
                    missing_glyphs.append(name)

            # Clear current selection and select matching glyphs by index
            legacy.fl.Unselect()
            for idx in found_indices:
                legacy.fl.Select(idx)

            # Refresh FontLab UI using legacy FL module
            legacy.fl.UpdateFont()

            print(f"Loaded: {os.path.basename(file_path)}")
            print(f"Selected {len(found_indices)} glyph(s).")
            if missing_glyphs:
                print(f"Not found in font ({len(missing_glyphs)}): {', '.join(missing_glyphs)}")

        except Exception as e:
            print(f"Error reading file: {e}")
