# Italicize Selected (FontLab 9) | Italicize_Selected_FL9.py | MIT License
# (c) 2026 Stefan Peev (https://github.com). Provided "as is", without warranty.
# Slants glyphs around half x-height across masters with curve comp, extrema & anchor shift.

import fontpr, fontlab as fl, math
from PythonQt import QtGui

def _names(p):
    if not p: return []
    it = next((list(p[k]) for k in ("glyph_names", "glyphs", "selected", "active_glyphs") if isinstance(p, dict) and p.get(k)), [p] if isinstance(p, dict) and "name" in p else (list(p) if isinstance(p, (list, tuple)) else []))
    return [x["name"].strip() if isinstance(x, dict) else str(x).strip() for x in it if (isinstance(x, str) and x.strip()) or (isinstance(x, dict) and str(x.get("name", "")).strip())]

def _masters():
    out = []
    for fn in ("get_active_font", "get_font_info", "get_font_metrics"):
        if not hasattr(fontpr, fn): continue
        try:
            st = [getattr(fontpr, fn)()]
            while st:
                c = st.pop()
                if isinstance(c, dict):
                    for m in (c.get("masters") or ()):
                        n = m.strip() if isinstance(m, str) else (m.get("name") or m.get("layer_name") or "").strip() if isinstance(m, dict) else ""
                        if n and n not in out: out.append(n)
                    st.extend(v for v in c.values() if isinstance(v, (dict, list, tuple)))
                elif isinstance(c, (list, tuple)): st.extend(v for v in c if isinstance(v, (dict, list, tuple)))
        except Exception: pass
        if len(out) > 1: break
    return out or [None]

def correct_curves(g, tn, st, lyr=None):
    kw = {"glyph_name": g, **({"layer_name": lyr} if lyr else {})}
    ops = []
    for sh in fontpr.get_glyph_nodes(**kw).get("shapes", ()):
        if not sh.get("editable"): continue
        for ct in sh.get("contours", ()):
            nds = list(ct.get("nodes", ())); n = len(nds)
            if n < 4 or not ct.get("closed", True): continue
            for i, nd in enumerate(nds):
                if nd.get("type") != "on" or not nd.get("smooth"): continue
                p1, p2 = nds[(i - 1) % n], nds[(i + 1) % n]
                if p1.get("type") != "curve" or p2.get("type") != "curve": continue
                ox, oy = float(nd["x"]), float(nd["y"])
                vx1, vy1, vx2, vy2 = float(p1["x"]) - ox, float(p1["y"]) - oy, float(p2["x"]) - ox, float(p2["y"]) - oy
                l1, l2 = math.hypot(vx1, vy1), math.hypot(vx2, vy2)
                if l1 < 1e-3 or l2 < 1e-3: continue
                if (abs(vx1 - vy1 * tn) < l1 * 0.15 and abs(vx2 - vy2 * tn) < l2 * 0.15) or (abs(vy1) < l1 * 0.12 and abs(vy2) < l2 * 0.12):
                    avg = (l1 + l2) * 0.5
                    for idx, vx, vy, ln in (((i - 1) % n, vx1, vy1, l1), ((i + 1) % n, vx2, vy2, l2)):
                        d = (ln + (avg - ln) * st) - ln
                        if abs(d) > 0.2: ops.append({"op": "move", "shape_index": sh["shape_index"], "contour_index": ct["contour_index"], "node_index": idx, "dx": round((vx / ln) * d, 2), "dy": round((vy / ln) * d, 2)})
    if ops: fontpr.edit_glyph_nodes(**kw, operations=ops)
    return len(ops)

def _ext_t(pts):
    if len(pts) == 4:
        p0, p1, p2, p3 = pts; a, b, c = -p0 + 3*p1 - 3*p2 + p3, 2*(p0 - 2*p1 + p2), -p0 + p1
        if abs(a) < 1e-9: return [-c/b] if abs(b) > 1e-9 and 1e-3 < -c/b < 0.999 else []
        d = b*b - 4*a*c
        return [t for t in ((-b + math.sqrt(d))/(2*a), (-b - math.sqrt(d))/(2*a)) if 1e-3 < t < 0.999] if d >= 0 else []
    if len(pts) == 3:
        p0, p1, p2 = pts; den = p0 - 2*p1 + p2
        return [(p0 - p1)/den] if abs(den) > 1e-9 and 1e-3 < (p0 - p1)/den < 0.999 else []
    return []

def add_extrema(g, lyr=None):
    kw = {"glyph_name": g, **({"layer_name": lyr} if lyr else {})}
    ops = []
    for sh in fontpr.get_glyph_nodes(**kw).get("shapes", ()):
        if not sh.get("editable"): continue
        for ct in sh.get("contours", ()):
            nds = list(ct.get("nodes", ())); ons = [i for i, nd in enumerate(nds) if nd.get("type") == "on"]
            if len(ons) < 2: continue
            sp = []
            for s in range(len(ons) if ct.get("closed", True) else len(ons) - 1):
                i0, i1 = ons[s], ons[(s + 1) % len(ons)]; btw, idx = [], (i0 + 1) % len(nds)
                while idx != i1: btw.append(nds[idx]); idx = (idx + 1) % len(nds)
                if (len(btw) == 2 and all(b.get("type") == "curve" for b in btw)) or (len(btw) == 1 and btw[0].get("type") == "off"):
                    seg = [nds[i0]] + btw + [nds[i1]]
                    ts, uq = sorted(_ext_t([float(p["x"]) for p in seg]) + _ext_t([float(p["y"]) for p in seg])), []
                    for t in ts:
                        if not uq or abs(t - uq[-1]) > 0.02: uq.append(t)
                    for t in reversed(uq): sp.append((i0, round(t, 6)))
            for ni, tv in sorted(sp, key=lambda x: (x[0], x[1]), reverse=True):
                ops.append({"op": "split", "shape_index": sh["shape_index"], "contour_index": ct["contour_index"], "node_index": ni, "t": tv})
    if ops: fontpr.edit_glyph_nodes(**kw, operations=ops)
    return len(ops)

def shift_anchors(g, tn, hx, lyr=None):
    try: gd = fontpr.get_glyph(glyph_name=g)
    except Exception: return 0
    lyrs = (gd.get("glyph", gd) if isinstance(gd, dict) else {}).get("layers", ())
    tl = next((L for L in lyrs if isinstance(L, dict) and (not lyr or L.get("name") == lyr)), lyrs[0] if lyrs else None)
    if not isinstance(tl, dict): return 0
    ptc = []
    for a in (tl.get("anchors") or ()):
        if not isinstance(a, dict) or not a.get("name"): continue
        pts = a["point"].split() if isinstance(a.get("point"), str) else []
        ax, ay = (float(pts[0]), float(pts[1])) if len(pts) >= 2 else (float(a["x"]), float(a["y"])) if "x" in a and "y" in a else (None, None)
        if ax is not None: ptc.append({"name": str(a["name"]), "x": round(ax + (ay - hx) * tn), "y": ay})
    if ptc and hasattr(fontpr, "set_glyph_anchors"):
        try: fontpr.set_glyph_anchors(glyph_name=g, anchors=ptc, **({"layer_name": lyr} if lyr else {}))
        except Exception: return 0
    return len(ptc)

def run():
    if not fontpr.get_active_font(): return
    cands = _names(fontpr.get_current_glyphs()) or (_names(fontpr.get_active_glyphs()) if hasattr(fontpr, "get_active_glyphs") else [])
    if not cands: return QtGui.QMessageBox.warning(None, "Italicize", "Select glyphs in Font Window or open a Glyph Window first.")
    dlg = QtGui.QDialog(); dlg.setWindowTitle("Italicize"); dlg.setMinimumWidth(310); lay = QtGui.QVBoxLayout(dlg)
    lay.addWidget(QtGui.QLabel(f"Selected glyphs: {len(cands)}")); frm = QtGui.QFormLayout()
    spn = QtGui.QDoubleSpinBox(); spn.setRange(-45, 45); spn.setValue(10.0); spn.setSuffix(" deg"); frm.addRow("Angle:", spn)
    crv = QtGui.QDoubleSpinBox(); crv.setRange(0.0, 1.0); crv.setSingleStep(0.1); crv.setValue(0.65); frm.addRow("Curve comp:", crv)
    lay.addLayout(frm)
    cb_ext = QtGui.QCheckBox("Insert extreme nodes"); cb_ext.setChecked(True); lay.addWidget(cb_ext)
    cb_anc = QtGui.QCheckBox("Shift anchors"); cb_anc.setChecked(True); lay.addWidget(cb_anc)
    cb_mst = QtGui.QCheckBox("All masters"); cb_mst.setChecked(True); lay.addWidget(cb_mst)
    cb_cmp = QtGui.QCheckBox("Skip pure composites"); cb_cmp.setChecked(True); lay.addWidget(cb_cmp)
    cb_inf = QtGui.QCheckBox("Update Font Info angle"); lay.addWidget(cb_inf)
    row = QtGui.QHBoxLayout(); row.addStretch()
    b0 = QtGui.QPushButton("Cancel"); b0.clicked.connect(lambda *_: dlg.reject()); row.addWidget(b0)
    b1 = QtGui.QPushButton("OK"); b1.setDefault(True); b1.clicked.connect(lambda *_: dlg.accept()); row.addWidget(b1)
    lay.addLayout(row); spn.setFocus(); spn.selectAll()
    if dlg.exec_() != QtGui.QDialog.Accepted or spn.value == 0: return
    ang, cs, de, da, am, sc, ui = float(spn.value), float(crv.value), cb_ext.isChecked(), cb_anc.isChecked(), cb_mst.isChecked(), cb_cmp.isChecked(), cb_inf.isChecked()
    m = fontpr.get_font_metrics(); hx = float((m.get("metrics", m) if isinstance(m, dict) else {}).get("x_height") or 500.0) / 2.0
    tn = math.tan(math.radians(ang)); mat = [1.0, 0.0, tn, 1.0, -tn * hx, 0.0]; lyrs = _masters() if am else [None]
    dn = cc = ec = ac = sk = 0
    for g in cands:
        ch = False
        for l in lyrs:
            kw = {"glyph_name": g, **({"layer_name": l} if l else {})}
            try: nd = fontpr.get_glyph_nodes(**kw)
            except Exception: continue
            ops = [{"op": "transform", "shape_index": s["shape_index"], "contour_index": c["contour_index"], "matrix": mat} for s in nd.get("shapes", ()) if s.get("editable") for c in s.get("contours", ())]
            if not ops:
                if sc: sk += 1
                continue
            fontpr.edit_glyph_nodes(**kw, operations=ops); ch = True
            if cs > 0: cc += correct_curves(g, tn, cs, l)
            if de: ec += add_extrema(g, l)
            if da: ac += shift_anchors(g, tn, hx, l)
        if ch: dn += 1
    if ui and hasattr(fontpr, "set_font_info"):
        try: fontpr.set_font_info(italic_angle=-abs(ang))
        except Exception: pass
    try: fl.Update()
    except Exception: pass
    print(f"Italicized {dn} glyph(s) at {ang} deg | masters={lyrs} | handles={cc} | extremes={ec} | anchors={ac} | skipped={sk}")

run()
