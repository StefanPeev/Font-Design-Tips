#FLM: OpenType Feature Auditor
# -----------------------------------------------------------------------------
# Title:         OpenType Feature Auditor
# Description:   Audits OpenType FEA code for errors, unused classes/lookups,
#                ligature ordering, Cyrillic (BGR) localization, and repeated
#                glyph groups with a native UI report.
# Version:       1.0.0
# Author:        [Your Name or Studio]
# Compatibility: FontLab 9 (Python 3 / PythonQt)
# License:       MIT License
#
# Copyright (c) 2026 Stefan Peev
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
# -----------------------------------------------------------------------------
import re
import fontlab as fl6
from PythonQt import QtGui, QtCore

FEA_KEYWORDS = {
    'feature', 'lookup', 'script', 'language', 'languagesystem', 'sub', 'substitute',
    'by', 'from', 'pos', 'position', 'ignore', 'rsub', 'reversesub', 'enum',
    'enumerate', 'lookupflag', 'useExtension', 'RightToLeft', 'IgnoreBaseGlyphs',
    'IgnoreLigatures', 'IgnoreMarks', 'UseMarkFilteringSet', 'MarkAttachmentType',
    'include', 'table', 'GDEF', 'GSUB', 'GPOS', 'head', 'hhea', 'name', 'OS_2',
    'vhea', 'vmtx', 'stat', 'GlyphClassDef', 'LigatureCaretByPos', 'LigatureCaretByIndex',
    'Attach', 'MarkGlyphSetsDef', 'exclude_dflt', 'include_dflt', 'required',
    'parameters', 'sizemenuname', 'featureNames', 'nameid', 'cvParameters',
    'FeatUILabelNameID', 'FeatUITooltipTextNameID', 'SampleTextNameID',
    'ParamUILabelNameID', 'Character', 'base', 'mark', 'ligature', 'cursive',
    'entry', 'exit', 'anchor', 'contourpoint', 'device', 'NULL', 'DFLT', 'dflt',
    'latn', 'cyrl', 'grek', 'BGR', 'SRB', 'MKD', 'RUS', 'ROM', 'MOL', 'notdef'
}

def get_full_fea_text(font):
    ot = font.features
    if not ot:
        return ""
    prefix = ot.get_prefix() if hasattr(ot, 'get_prefix') else getattr(ot, 'prefix', '')
    parts = [str(prefix)] if prefix else list()
    if hasattr(ot, 'keys'):
        for tag in ot.keys():
            fc = ot.get_feature(tag) if hasattr(ot, 'get_feature') else ot[tag]
            if fc:
                fs = str(fc).strip()
                parts.append(fs if fs.startswith(f"feature {tag}") else f"feature {tag} {{\n{fs}\n}} {tag};")
    return "\n\n".join(parts)

def run_audit():
    font = fl6.CurrentFont()
    if not font:
        return None, 0, ["No active font found in FontLab."], list(), list(), list()
    font_name = getattr(font, 'name', 'Untitled Font')
    fea_code = get_full_fea_text(font)
    if not fea_code.strip():
        return font_name, 0, list(), ["The current font has no OpenType feature code."], list(), list()
    clean_code = re.sub(r'#.*', '', fea_code)
    code_nt = re.sub(r'table\s+[A-Z0-9_]+\s*\{.*?\}\s*[A-Z0-9_]+\s*;', '', clean_code, flags=re.DOTALL)
    score, errors, warnings, opts, unused_classes = 100, list(), list(), list(), list()
    all_glyphs, non_exp_glyphs = {'.notdef'}, set()
    for g in font.glyphs:
        all_glyphs.add(g.name)
        if (hasattr(g, 'exportable') and not g.exportable) or (hasattr(g, 'isExportable') and not g.isExportable()):
            non_exp_glyphs.add(g.name)
    fl_classes = {getattr(c, 'name', str(c)).lstrip('@') for c in getattr(font, 'classes', None) or list()}
    def_lkps = set(re.findall(r'lookup\s+([a-zA-Z0-9_.-]+)(?:\s+useExtension)?\s*\{', code_nt))
    ref_lkps = set(re.findall(r'\blookup\s+([a-zA-Z0-9_.-]+)', code_nt))
    def_cls = {c.lstrip('@') for c in re.findall(r'(@[a-zA-Z0-9_.-]+)\s*=', code_nt)}
    ignored = FEA_KEYWORDS | def_lkps | ref_lkps | fl_classes | def_cls
    chunks = re.findall(r'(?:sub|substitute|pos|position|ignore)\s+(.*?);', code_nt, re.DOTALL) + re.findall(r'@[a-zA-Z0-9_.-]+\s*=\s*\[(.*?)\]\s*;', code_nt, re.DOTALL)
    tokens = set()
    for ch in chunks:
        cl = re.sub(r'<[^>]+>|\blookup\s+[a-zA-Z0-9_.-]+|\bmark\s+@?[a-zA-Z0-9_.-]+|@[a-zA-Z0-9_.-]+', '', ch)
        for cand in re.findall(r'(?<![\\-])\b\.?[a-zA-Z_][a-zA-Z0-9_.]*\b', cl):
            if cand not in ignored and not cand.isdigit() and not cand.startswith('.'):
                tokens.add(cand)
    missing = sorted(tokens - all_glyphs)
    if missing:
        score -= min(30, len(missing) * 5)
        errors.append(f"Missing glyphs: {', '.join(missing[:10])}" + (f" (+{len(missing)-10} more)" if len(missing) > 10 else ""))
    non_exp = sorted(tokens & non_exp_glyphs)
    if non_exp:
        score -= min(25, len(non_exp) * 5)
        errors.append(f"Non-exporting glyphs used: {', '.join(non_exp[:10])}")
    for cls in sorted(set(re.findall(r'(@[a-zA-Z0-9_.-]+)\s*=', code_nt))):
        if not cls.endswith(('_Lt', '_Rt', '_1st', '_2nd')) and not cls.startswith('@MMK_') and not re.match(r'^@mark\d*$', cls):
            if len(re.findall(re.escape(cls) + r'\b', clean_code)) <= 1:
                score -= 3
                unused_classes.append(cls)
                warnings.append(f"Unused OpenType class: {cls}")
    for lkp in sorted(def_lkps):
        mentions = len(re.findall(r'\blookup\s+' + re.escape(lkp) + r'\b', code_nt))
        defs = len(re.findall(r'\blookup\s+' + re.escape(lkp) + r'(?:\s+useExtension)?\s*\{', code_nt))
        in_feat = re.search(r'feature\s+[a-z0-9]{4}\s*\{.*?\blookup\s+' + re.escape(lkp) + r'(?:\s+useExtension)?\s*\{', code_nt, re.DOTALL)
        if not in_feat and (mentions - defs) <= 0:
            score -= 5
            warnings.append(f"Unused global lookup: '{lkp}'")

    # Track repeated groups and exact features/prefix where they appear
    ot = font.features
    secs = dict()
    p_raw = ot.get_prefix() if hasattr(ot, 'get_prefix') else getattr(ot, 'prefix', '')
    if p_raw:
        secs['prefix'] = re.sub(r'table\s+[A-Z0-9_]+\s*\{.*?\}\s*[A-Z0-9_]+\s*;', '', re.sub(r'#.*', '', str(p_raw)), flags=re.DOTALL)
    if hasattr(ot, 'keys'):
        for t in ot.keys():
            fc = ot.get_feature(t) if hasattr(ot, 'get_feature') else ot[t]
            if fc:
                secs[t] = re.sub(r'#.*', '', str(fc))
    groups, g_locs = dict(), dict()
    for s_name, s_code in secs.items():
        for grp in re.findall(r'\[([a-zA-Z0-9_.\s-]+)\]', s_code):
            norm = " ".join(grp.split())
            if len(norm.split()) > 2:
                groups[norm] = groups.get(norm, 0) + 1
                g_locs.setdefault(norm, list())
                if s_name not in g_locs[norm]:
                    g_locs[norm].append(s_name)
    for grp, cnt in groups.items():
        if cnt > 2:
            score -= 3
            locs = ", ".join(g_locs.get(grp, list()))
            opts.append(f"Repeated group [{grp[:30]}...] ({cnt}x | Found in: {locs}) -> extract to @class.")

    f_ord = re.findall(r'feature\s+([a-z0-9]{4})\s*\{', code_nt)
    if 'liga' in f_ord and 'locl' in f_ord and f_ord.index('liga') < f_ord.index('locl'):
        score -= 10
        errors.append("Feature order: 'liga' precedes 'locl'. Put 'locl' first.")
    if 'smcp' in f_ord and 'liga' in f_ord and f_ord.index('liga') < f_ord.index('smcp'):
        score -= 5
        warnings.append("Feature order: 'liga' precedes 'smcp'.")
    blocks = {f"lookup {m.group(1)}": m.group(2) for m in re.finditer(r'lookup\s+([a-zA-Z0-9_.-]+)(?:\s+useExtension)?\s*\{(.*?)\}\s*\1\s*;', code_nt, re.DOTALL)}
    for m in re.finditer(r'feature\s+([a-z0-9]{4})\s*\{(.*?)\}\s*\1\s*;', code_nt, re.DOTALL):
        blocks[f"feature {m.group(1)}"] = re.sub(r'lookup\s+([a-zA-Z0-9_.-]+)(?:\s+useExtension)?\s*\{.*?\}\s*\1\s*;', '', m.group(2), flags=re.DOTALL)
    for b_name, b_code in blocks.items():
        seen = set()
        for r in [" ".join(x.split()) for x in re.findall(r'\b(?:sub|substitute|pos|position)\s+.*?;', b_code)]:
            if r in seen:
                score -= 5
                warnings.append(f"Duplicate rule in [{b_name}]: '{r}'")
            seen.add(r)
        ligs = [s[0].strip() for s in re.findall(r'(?<!\')\bsub\s+([a-zA-Z0-9_.\s]+?)\s+by\s+[a-zA-Z0-9_.]+\s*;', b_code) if len(s[0].strip().split()) >= 2]
        for i in range(len(ligs)):
            for j in range(i + 1, len(ligs)):
                if ligs[j].startswith(ligs[i] + " ") and len(ligs[j]) > len(ligs[i]):
                    score -= 10
                    errors.append(f"Unreachable ligature in [{b_name}]: '{ligs[i]}' before '{ligs[j]}'.")
    if any(g.endswith('-cy') or g.startswith('afii100') or g in {'Acyr', 'Be', 'Ve', 'Ge', 'De'} for g in all_glyphs):
        if not re.search(r'languagesystem\s+cyrl\s+dflt\s*;', clean_code):
            score -= 5
            warnings.append("Missing 'languagesystem cyrl dflt;' in prefix.")
        if not re.search(r'languagesystem\s+cyrl\s+BGR\s*;', clean_code) or not re.search(r'language\s+BGR\b', clean_code):
            score -= 5
            opts.append("Verify 'languagesystem cyrl BGR;' and 'language BGR' in 'locl'.")
    return font_name, max(0, score), errors, warnings, opts, unused_classes

def build_suggested_classes():
    font = fl6.CurrentFont()
    if not font:
        return ""
    ot = font.features
    if not ot:
        return ""

    # Collect clean code per section (prefix + individual features)
    sections = dict()
    prefix = ot.get_prefix() if hasattr(ot, 'get_prefix') else getattr(ot, 'prefix', '')
    if prefix:
        p_clean = re.sub(r'#.*', '', str(prefix))
        p_clean = re.sub(r'table\s+[A-Z0-9_]+\s*\{.*?\}\s*[A-Z0-9_]+\s*;', '', p_clean, flags=re.DOTALL)
        sections['prefix'] = p_clean

    if hasattr(ot, 'keys'):
        for tag in ot.keys():
            fc = ot.get_feature(tag) if hasattr(ot, 'get_feature') else ot[tag]
            if fc:
                sections[tag] = re.sub(r'#.*', '', str(fc))

    groups_count = dict()
    groups_locs = dict()

    for sec_name, sec_code in sections.items():
        for grp in re.findall(r'\[([a-zA-Z0-9_.\s-]+)\]', sec_code):
            norm = " ".join(grp.split())
            if len(norm.split()) > 2:
                groups_count[norm] = groups_count.get(norm, 0) + 1
                if norm not in groups_locs:
                    groups_locs[norm] = list()
                if sec_name not in groups_locs[norm]:
                    groups_locs[norm].append(sec_name)

    lines = list()
    idx = 1
    for grp, cnt in groups_count.items():
        if cnt > 2:
            locs = ", ".join(groups_locs.get(grp, list()))
            lines.append(f"# Used {cnt} times | Found in: {locs}\n@opt_group_{idx} = [{grp}];")
            idx += 1
    return "\n\n".join(lines)

class OpenTypeAuditorWindow(QtGui.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("OpenType Feature Auditor — FontLab 9")
        self.resize(620, 480)
        self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowStaysOnTopHint)
        lay = QtGui.QVBoxLayout(self)
        top = QtGui.QHBoxLayout()
        self.lbl_font = QtGui.QLabel("Font: —")
        self.lbl_font.setStyleSheet("font-size: 14px; font-weight: bold;")
        self.lbl_score = QtGui.QLabel("SCORE: —/100")
        self.lbl_score.setAlignment(QtCore.Qt.AlignCenter)
        self.lbl_score.setFixedSize(140, 30)
        top.addWidget(self.lbl_font)
        top.addStretch()
        top.addWidget(self.lbl_score)
        lay.addLayout(top)
        self.lbl_sum = QtGui.QLabel("")
        lay.addWidget(self.lbl_sum)
        self.view = QtGui.QTextBrowser()
        lay.addWidget(self.view)
        btns = QtGui.QHBoxLayout()
        b_run = QtGui.QPushButton("🔄 Re-run Audit")
        b_run.clicked.connect(lambda: self.refresh())
        self.b_opt = QtGui.QPushButton("💡 Copy Suggested @Classes")
        self.b_opt.clicked.connect(lambda: self.copy_classes())
        self.b_copy = QtGui.QPushButton("📋 Copy Report")
        self.b_copy.clicked.connect(lambda: self.copy_txt())
        b_cls = QtGui.QPushButton("Close")
        b_cls.clicked.connect(lambda: self.close())
        btns.addWidget(b_run)
        btns.addWidget(self.b_opt)
        btns.addWidget(self.b_copy)
        btns.addStretch()
        btns.addWidget(b_cls)
        lay.addLayout(btns)
        self.refresh()

    def refresh(self):
        fn, sc, err, wrn, opt, _ = run_audit()
        self.lbl_font.setText(f"Font: {fn}" if fn else "No Active Font")
        self.lbl_score.setText(f"SCORE: {sc}/100")
        bg, fg = ("#1e4620", "#a3e635") if sc >= 85 else (("#4d3800", "#facc15") if sc >= 60 else ("#4c1d1d", "#f87171"))
        self.lbl_score.setStyleSheet(f"background:{bg}; color:{fg}; font-weight:bold; border-radius:6px;")
        self.lbl_sum.setText(f"Errors: {len(err)}  |  Warnings: {len(wrn)}  |  Optimizations: {len(opt)}")
        self.b_opt.setEnabled(bool(opt))
        txt = list()
        for title, items in [("🚨 CRITICAL ERRORS:", err), ("⚠️ WARNINGS:", wrn), ("💡 OPTIMIZATIONS:", opt)]:
            if items:
                txt.append(title + "\n" + "\n".join(f"  • {i}" for i in items))
        self.view.setPlainText("\n\n".join(txt) if txt else "✅ Excellent! All checks passed cleanly.")

    def copy_classes(self):
        code = build_suggested_classes()
        if not code:
            return
        QtGui.QApplication.clipboard().setText(code)
        self.b_opt.setText("✅ Copied!")
        QtCore.QTimer.singleShot(1500, lambda: self.b_opt.setText("💡 Copy Suggested @Classes"))

    def copy_txt(self):
        QtGui.QApplication.clipboard().setText(self.view.toPlainText())
        self.b_copy.setText("✅ Copied!")
        QtCore.QTimer.singleShot(1500, lambda: self.b_copy.setText("📋 Copy Report"))

_auditor_win = OpenTypeAuditorWindow()
_auditor_win.show()
