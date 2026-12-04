#FLM: Missing Script Glyphs
# SCRIPT NAME: Missing Script Glyphs (FontLab 9)
# DESCRIPTION: Checks Unicode script coverage and full European Latin, Cyrillic, and Greek
#              language support in FontLab 9, reporting missing characters by codepoint and
#              glyph name, with optional red-marked empty glyph slot generation.
# COPYRIGHT:   (c) 2026 Stefan Peev (https://github.com). All rights reserved.
# LICENSE:     MIT license
# DISCLAIMER:  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#              IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#              FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#              AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#              LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#              OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#              SOFTWARE.

import fontlab as fl, unicodedata
from PythonQt import QtGui

SCRIPTS = {
    "Basic Latin (U+0020-007E)": [(0x0020, 0x007E)],
    "Latin-1 Supplement (U+00A0-00FF)": [(0x00A0, 0x00FF)],
    "Latin Extended-A (U+0100-017F)": [(0x0100, 0x017F)],
    "Latin Extended-B (U+0180-024F)": [(0x0180, 0x024F)],
    "Latin Core (Basic + Lat-1 + Ext-A)": [(0x0020, 0x007E), (0x00A0, 0x017F)],
    "Cyrillic Basic (U+0400-045F)": [(0x0400, 0x045F)],
    "Cyrillic Full (U+0400-04FF)": [(0x0400, 0x04FF)],
    "Cyrillic Supplement (U+0500-052F)": [(0x0500, 0x052F)],
    "Greek and Coptic (U+0370-03FF)": [(0x0370, 0x03FF)],
    "Custom Hex Range (enter below)": [],
}

_LAT = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

LANGUAGES = {
    # Western & Southern European Latin
    "English": _LAT,
    "Dutch": _LAT + "ÄËÏÖÜÉÈÊËÍÓÚĲäëïöüéèêëíóúĳ",
    "German": _LAT + "ÄÖÜäöüßẞ",
    "French": _LAT + "ÀÂÆÇÉÈÊËÎÏÔŒÙÛÜŸàâæçéèêëîïôœùûüÿ",
    "Spanish": _LAT + "ÁÉÍÑÓÚÜáéíñóúü",
    "Catalan": _LAT + "ÀÇÉÈÍÏÓÒÚÜàçéèíïóòúüĿŀ",
    "Galician": _LAT + "ÁÉÍÑÓÚÜáéíñóúü",
    "Basque": _LAT + "ÑñÜü",
    "Portuguese": _LAT + "ÁÂÃÀÇÉÊÍÓÔÕÚáâãàçéêíóôõú",
    "Italian": _LAT + "ÀÈÉÌÒÓÙàèéìòóù",
    "Maltese": _LAT + "ĊĠĦŻċġħż",
    # Celtic
    "Irish": _LAT + "ÁÉÍÓÚáéíóú",
    "Scottish Gaelic": _LAT + "ÀÈÌÒÙàèìòù",
    "Welsh": _LAT + "ÂÊÎÔÛŴŶÄËÏÖÜẄŸÁÉÍÓÚẂÝÀÈÌÒÙẀỲâêîôûŵŷäëïöüẅÿáéíóúẃýàèìòùẁỳ",
    # Nordic
    "Danish / Norwegian": _LAT + "ÆØÅæøå",
    "Swedish / Finnish": _LAT + "ÅÄÖåäö",
    "Icelandic": _LAT + "ÁÐÉÍÓÚÝÞÆÖáðéíóúýþæö",
    "Faroese": _LAT + "ÁÐÍÓÚÝÆØáðíóúýæø",
    # Baltic
    "Estonian": _LAT + "ÄÖÕÜŠŽäöõüšž",
    "Latvian": _LAT + "ĀČĒĢĪĶĻŅŠŪŽāčēģīķļņšūž",
    "Lithuanian": _LAT + "ĄČĘĖĮŠŲŪŽąčęėįšųūž",
    # Central, Eastern & Southeastern European Latin
    "Polish": _LAT + "ĄĆĘŁŃÓŚŹŻąćęłńóśźż",
    "Czech": _LAT + "ÁČĎÉĚÍŇÓŘŠŤÚŮÝŽáčďéěíňóřšťúůýž",
    "Slovak": _LAT + "ÁÄČĎÉÍĹĽŇÓÔŔŠŤÚÝŽáäčďéíĺľňóôŕšťúýž",
    "Hungarian": _LAT + "ÁÉÍÓÖŐÚÜŰáéíóöőúüű",
    "Slovenian": _LAT + "ČŠŽčšž",
    "Croatian / Bosnian / Serbian (Lat)": _LAT + "ČĆĐŠŽčćđšž",
    "Albanian": _LAT + "ÇËçë",
    "Romanian / Moldovan": _LAT + "ĂÂÎȘȚăâîșț",
    "Turkish": _LAT + "ÇĞİÖŞÜçğıöşü",
    # Cyrillic & Greek
    "Bulgarian": "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЬЮЯабвгдежзийклмнопрстуфхцчшщъьюя",
    "Russian": "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя",
    "Ukrainian": "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯабвгґдеєжзиіїйклмнопрстуфхцчшщьюя",
    "Serbian (Cyrillic)": "АБВГДЂЕЖЗИЈКЛЉМНЊОПРСТЋУФХЦЧЏШабвгдђежзијклљмнњопрстћуфхцчџш",
    "Macedonian": "АБВГДЃЕЖЗЅИЈКЛЉМНЊОПРСТЌУФХЦЧЏШабвгдѓежзѕијклљмнњопрстќуфхцчџш",
    "Belarusian": "АБВГДЕЁЖЗІЙКЛМНОПРСТУЎФХЦЧШЫЬЭЮЯабвгдеёжзійклмнопрстуўфхцчшыьэюя",
    "Kazakh": "АӘБВГҒДЕЁЖЗИЙКҚЛМНҢОӨПРСТУҰҮФХҺЦЧШЩЪЫІЬЭЮЯаәбвгғдеёжзийкқлмнңоөпрстуұүфхһцчшщъыіьэюя",
    "Greek": "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩΆΈΉΊΌΎΏΪΫαβγδεζηθικλμνξοπρςστυφχψωάέήίόύώϊϋΐΰ",
}

def _gname(cp):
    if cp == 0x20: return "space"
    ch = chr(cp)
    return ch if ch.isascii() and ch.isalpha() else (f"uni{cp:04X}" if cp <= 0xFFFF else f"u{cp:05X}")

def run():
    fg = fl.CurrentFont()
    if not fg: return QtGui.QMessageBox.warning(None, "Missing Glyphs", "No active font open.")
    dlg = QtGui.QDialog(); dlg.setWindowTitle("Unicode Script & Language Coverage"); dlg.setMinimumWidth(420)
    lay = QtGui.QVBoxLayout(dlg); frm = QtGui.QFormLayout()
    cmb = QtGui.QComboBox(); cmb.addItems(list(SCRIPTS.keys())); frm.addRow("Script:", cmb)
    rng = QtGui.QLineEdit(); rng.setPlaceholderText("e.g. 0400-045F, 20AC"); frm.addRow("Custom Hex:", rng)
    lay.addLayout(frm)
    cb_ign = QtGui.QCheckBox("Ignore unassigned & control codepoints"); cb_ign.setChecked(True); lay.addWidget(cb_ign)
    cb_add = QtGui.QCheckBox("Generate missing script glyph slots (marked red)"); cb_add.setChecked(False); lay.addWidget(cb_add)
    cb_lng = QtGui.QCheckBox("Report language coverage for this font"); cb_lng.setChecked(True); lay.addWidget(cb_lng)
    row = QtGui.QHBoxLayout(); row.addStretch()
    b0 = QtGui.QPushButton("Cancel"); b0.clicked.connect(lambda *_: dlg.reject()); row.addWidget(b0)
    b1 = QtGui.QPushButton("Run"); b1.setDefault(True); b1.clicked.connect(lambda *_: dlg.accept()); row.addWidget(b1)
    lay.addLayout(row)
    if dlg.exec_() != QtGui.QDialog.Accepted: return
    ranges = list(SCRIPTS[cmb.currentText]) or [(int(p.split("-")[0], 16), int(p.split("-")[-1], 16)) for p in rng.text.split(",") if p.strip()]
    present = {u for g in fg.glyphs for u in ([getattr(g, "unicode", 0)] + list(getattr(g, "unicodes", ()) or ())) if isinstance(u, int) and u > 0}
    if cb_lng.isChecked():
        full, partial = [], []
        for lang, chars in LANGUAGES.items():
            miss = sorted({ord(ch) for ch in chars} - present)
            if not miss: full.append(lang)
            else: partial.append((len(miss), lang, miss))
        partial.sort(key=lambda x: (x[0], x[1]))
        print(f"=== Language Coverage (Font codepoints: {len(present)}) ===")
        print("Supported (100%):", ", ".join(full) if full else "None")
        if partial:
            print(f"Incomplete ({len(partial)} languages):")
            for cnt_m, lang, miss in partial:
                print(f"  - {lang} (-{cnt_m}): " + ", ".join(f"U+{c:04X} ({_gname(c)})" for c in miss))
        print()
    missing = [(cp, _gname(cp), unicodedata.name(chr(cp), "UNNAMED"))
               for a, b in ranges for cp in range(a, b + 1) if cp not in present and not (cb_ign.isChecked() and unicodedata.category(chr(cp)) in ("Cn", "Cc", "Cs", "Co"))]
    print(f"=== {cmb.currentText} | Missing: {len(missing)} ===")
    cnt = 0
    for i in range(0, len(missing), 4):
        print("  " + " | ".join(f"U+{cp:04X} ({gn})" for cp, gn, _ in missing[i:i+4]))
    if cb_add.isChecked() and missing:
        for cp, gn, _ in missing:
            g = fg.createGlyph(gn, cp, False)
            if g is not None: g.mark = 1; cnt += 1
        fg.update(); fl.flPackage(fg).update()
        print(f"Created {cnt} red-marked empty glyph slot(s).")

run()
