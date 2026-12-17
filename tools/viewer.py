#!/usr/bin/env python3
"""Emit docs/viewer_scene.js: an interactive three.js scene of every insert (standard + ridged)
and its stacking post, rebuilt in the browser from the same parameters build.py uses.

The STLs remain the source of truth; this scene mirrors their geometry parametrically
(deck with holes and notches, cored underside, ridges, end labels, posts). The dimple
texture is shown as a bump map, not geometry.

Usage: python3 tools/viewer.py   ->  docs/viewer_scene.js (paste into a three.js viewer)
build.py calls main(cals, std, path) after every build, so the scene follows --box/--set overrides.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build as b  # noqa: E402


def params(cals=None, std=None):
    if cals is None or std is None:
        cals, std = b.load()
    out = []
    for cal in cals:
        try:
            spec = b.compute(cal, std)
        except b.LayoutError:
            continue  # does not fit this box; build.py reports it
        spec["stacking"] = b.stacking(cal, std, spec)
        ins, st = spec["insert"], spec["stacking"]
        W, L = ins["envelope_W_x_L"]
        lay = spec["layout"]
        R, axes = b.notch_axes(spec, std)
        ys = sorted({y for _, y in b.hole_centers(spec, std)})
        n = lay["rows_per_block"]
        h1, h2, gap = std["id_label_height"], std["id_sub_height"], std["id_line_gap"]
        k = min(1.0, (lay["id_band"] - 2 * std["id_band_pad"]) / (h1 + gap + h2))
        out.append({
            "label": cal["label"], "name": cal["name"], "color": cal["color"], "cap": spec["capacity"],
            "W": W, "L": L, "bwR": ins["ridged_body_W"], "H": ins["height"],
            "fl": std["floor_thickness"], "r": ins["hole_diameter"] / 2, "pr": std["pushout_hole_dia"] / 2,
            "cols": lay["columns"], "p": lay["pitch_square"], "x0": lay["x0"], "ys": [round(y, 3) for y in ys],
            "ph": b.post_holes(spec), "rph": std["post_hole_dia"] / 2,
            "fo": b.floor_opening(cal, std) / 2,
            "win": ({"cup": std["window_cup"], "col": std["window_collar"], "a": 45 - std["window_half_angle_deg"]}
                    if std.get("core_windows") else None),
            "rc": b.corner_radius(std), "owe": std["core_outer_wall"] + std["label_depth"],
            "band": {"name": cal.get("band_label", cal["label"]), "sub": f"{spec['capacity']} ROUNDS",
                     "h1": h1 * k, "h2": h2 * k, "gap": gap * k, "w": W - 2 * (std["notch_depth"] + 3.0)},
            "nR": R, "nOff": axes[0][0], "nFl": std["notch_floor"], "nMin": std["notch_min_wall"],
            "core": bool(std.get("core_enabled")), "deck": std["core_deck"], "ow": std["core_outer_wall"],
            "hw": std["core_hole_wall"], "nw": std["core_notch_wall"],
            "rr": std["ridge_radius"], "rIn": std["ridge_end_inset"], "rH": std["ridge_heights"],
            "rGap": std["notch_width"] / 2 + 4.0,
            "lh": min(std["end_label_height"], (ins["height"] - std["insert_top_chamfer"] - std["insert_bottom_chamfer"]) * 0.55),
            "tp": std["texture_pitch"],
            "post": {"ro": st["post_od"] / 2,
                     "ri": st["post_od"] / 2 - std["post_wall"] if st["post_od"] / 2 - std["post_wall"] >= 1.5 else 0,
                     "S": st["post_shoulder_above_hole_floor"], "cap": std["post_cap"],
                     "pr": (std["pushout_hole_dia"] - std["post_peg_clearance"]) / 2,
                     "ph": std["floor_thickness"] - std["post_peg_short"]},
        })
    return out


JS = r"""const P = __PARAMS__;
const scene = new THREE.Scene();
scene.background = new THREE.Color(0xf1f2f4);
const camera = new THREE.PerspectiveCamera(35, width / height, 1, 10000);
camera.up.set(0, 0, 1);
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setSize(width, height);
renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
scene.add(new THREE.HemisphereLight(0xffffff, 0x8a9099, 0.9));
const sun = new THREE.DirectionalLight(0xffffff, 1.0); sun.position.set(300, -400, 600); scene.add(sun);
const under = new THREE.DirectionalLight(0xffffff, 0.45); under.position.set(-200, 300, -500); scene.add(under);
const CS = 28, DS = THREE.DoubleSide;

// Hex-dimple bump texture (world UVs on extrude caps are in mm).
const bump = (() => { const c = document.createElement('canvas'); c.width = 64; c.height = 111;
  const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, 64, 111);
  for (const [x, y] of [[0,0],[64,0],[0,111],[64,111],[32,55.5]]) { const rg = g.createRadialGradient(x, y, 0, x, y, 26);
    rg.addColorStop(0, '#000'); rg.addColorStop(1, '#fff'); g.fillStyle = rg; g.beginPath(); g.arc(x, y, 26, 0, 7); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; })();

function outline(x0, y0, w, l, rc, nR, axL, axR) {
  const s = new THREE.Shape(), cy = y0 + l / 2, x1 = x0 + w, y1 = y0 + l;
  const hR = Math.sqrt(Math.max(nR * nR - (x1 - axR) ** 2, 0)), hL = Math.sqrt(Math.max(nR * nR - (x0 - axL) ** 2, 0));
  s.moveTo(x0 + rc, y0); s.lineTo(x1 - rc, y0); s.absarc(x1 - rc, y0 + rc, rc, -Math.PI / 2, 0, false);
  if (hR > 0) { s.lineTo(x1, cy - hR); s.absarc(axR, cy, nR, Math.atan2(-hR, x1 - axR), Math.atan2(hR, x1 - axR), true); }
  s.lineTo(x1, y1 - rc); s.absarc(x1 - rc, y1 - rc, rc, 0, Math.PI / 2, false);
  s.lineTo(x0 + rc, y1); s.absarc(x0 + rc, y1 - rc, rc, Math.PI / 2, Math.PI, false);
  if (hL > 0) { s.lineTo(x0, cy + hL); s.absarc(axL, cy, nR, Math.atan2(hL, x0 - axL), Math.atan2(-hL, x0 - axL), true); }
  s.lineTo(x0, y0 + rc); s.absarc(x0 + rc, y0 + rc, rc, Math.PI, 1.5 * Math.PI, false);
  return s;
}
const circle = (x, y, r) => { const p = new THREE.Path(); p.absarc(x, y, r, 0, Math.PI * 2, true); return p; };
const ext = (shape, z0, z1) => { const g = new THREE.ExtrudeGeometry(shape, { depth: z1 - z0, bevelEnabled: false, curveSegments: CS }); g.translate(0, 0, z0); return g; };

function centers(p) {
  const axL = p.nOff, axR = p.W - p.nOff, cy = p.L / 2, lim = p.nR + p.r + p.nMin, out = [];
  for (let i = 0; i < p.cols; i++) for (const y of p.ys) {
    const x = p.x0 + i * p.p;
    if (Math.hypot(x - axL, y - cy) >= lim && Math.hypot(x - axR, y - cy) >= lim) out.push([x, y]);
  }
  return out;
}

function labelPlane(text, w, h, color) {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 128; const g = c.getContext('2d');
  g.font = 'bold 104px DejaVu Sans, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = color; g.fillText(text, 512, 68);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, w / 8), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  m.scale.setScalar(h / (w / 8) * 1.35); return m;
}

function insert(p, ridged) {
  const grp = new THREE.Group();
  const mat = new THREE.MeshStandardMaterial({ color: p.color, roughness: 0.72, side: DS });
  const deckMat = mat.clone(); deckMat.bumpMap = bump.clone(); deckMat.bumpMap.needsUpdate = true;
  deckMat.bumpMap.repeat.set(1 / p.tp, 1 / (p.tp * Math.sqrt(3))); deckMat.bumpScale = 0.6;
  const bw = ridged ? p.bwR : p.W, bx = (p.W - bw) / 2, axL = p.nOff, axR = p.W - p.nOff;
  const C = centers(p), H = p.H, top = p.core ? H - p.deck : p.fl;

  // Deck: outline with notches, cartridge holes through it.
  const deck = outline(bx, 0, bw, p.L, p.rc, p.nR, axL, axR);
  C.forEach(([x, y]) => deck.holes.push(circle(x, y, p.r)));
  p.ph.forEach(([x, y]) => deck.holes.push(circle(x, y, p.rph)));
  grp.add(new THREE.Mesh(ext(deck, Math.max(top, p.nFl), H), deckMat));
  if (top < p.nFl) { // band below notch floor: no notch cut
    const band = outline(bx, 0, bw, p.L, p.rc, 0.01, -1e3, 1e3); C.forEach(([x, y]) => band.holes.push(circle(x, y, p.r)));
    p.ph.forEach(([x, y]) => band.holes.push(circle(x, y, p.rph)));
    grp.add(new THREE.Mesh(ext(band, top, p.nFl), mat));
  }
  if (p.core) {
    // Outer skin + notch walls. Below the notch floor the outer outline has no notch,
    // so the notch floor is solid; above it the notch is cut through.
    const inner = () => outline(bx + p.ow, p.owe, bw - 2 * p.ow, p.L - 2 * p.owe, Math.max(p.rc - p.ow, 0.5), p.nR + p.nw, axL, axR);
    const lo = outline(bx, 0, bw, p.L, p.rc, 0.01, -1e3, 1e3); lo.holes.push(inner());
    grp.add(new THREE.Mesh(ext(lo, 0, Math.min(top, p.nFl)), mat));
    const hi = outline(bx, 0, bw, p.L, p.rc, p.nR, axL, axR); hi.holes.push(inner());
    if (top > p.nFl) grp.add(new THREE.Mesh(ext(hi, p.nFl, top), mat));
    // Tubes around holes (instanced) + hole floors with push-out holes.
    const tube = new THREE.Shape(); tube.absarc(0, 0, p.r + p.hw, 0, Math.PI * 2, false); tube.holes.push(circle(0, 0, p.r));
    const flr = new THREE.Shape(); flr.absarc(0, 0, p.r + p.hw, 0, Math.PI * 2, false); flr.holes.push(circle(0, 0, p.fo));
    const ptube = new THREE.Shape(); ptube.absarc(0, 0, p.rph + p.hw, 0, Math.PI * 2, false); ptube.holes.push(circle(0, 0, p.rph));
    const pflr = new THREE.Shape(); pflr.absarc(0, 0, p.rph + p.hw, 0, Math.PI * 2, false); pflr.holes.push(circle(0, 0, p.pr));
    const parts = [[ext(flr, 0, p.fl), C], [ext(ptube, p.fl, top), p.ph], [ext(pflr, 0, p.fl), p.ph]];
    if (p.win && top - p.win.col - p.fl - p.win.cup > 1) { // windowed tubes: cup + collar rings, 4 columns between
      const z0 = p.fl + p.win.cup, z1 = top - p.win.col;
      parts.push([ext(tube, p.fl, z0), C], [ext(tube, z1, top), C]);
      const a = p.win.a * Math.PI / 180, ri = p.r, ro = p.r + p.hw;
      for (let k = 0; k < 4; k++) {
        const c = k * Math.PI / 2, sh = new THREE.Shape();
        sh.absarc(0, 0, ro, c - a, c + a, false); sh.absarc(0, 0, ri, c + a, c - a, true);
        parts.push([ext(sh, z0, z1), C]);
      }
    } else parts.push([ext(tube, p.fl, top), C]);
    for (const [g, pts] of parts) {
      const im = new THREE.InstancedMesh(g, mat, pts.length); const m4 = new THREE.Matrix4();
      pts.forEach(([x, y], k) => im.setMatrixAt(k, m4.makeTranslation(x, y, 0))); grp.add(im);
    }
  } else {
    const fl = outline(bx, 0, bw, p.L, p.rc, 0.01, -1e3, 1e3); C.forEach(([x, y]) => fl.holes.push(circle(x, y, p.fo))); p.ph.forEach(([x, y]) => fl.holes.push(circle(x, y, p.pr)));
    grp.add(new THREE.Mesh(ext(fl, 0, p.fl), mat));
  }
  if (ridged) { // two capsule ridges per long side, broken around the notch
    const spans = [[p.rIn, p.L / 2 - p.rGap], [p.L / 2 + p.rGap, p.L - p.rIn]];
    for (const f of p.rH) for (const x of [bx, bx + bw]) for (const [a, b] of spans) {
      const g = new THREE.CapsuleGeometry(p.rr, b - a, 6, 16); const m = new THREE.Mesh(g, mat);
      m.position.set(x, (a + b) / 2, H * f); grp.add(m);
    }
  }
  { // ID band on the deck: caliber + capacity, readable from the front end
    const B = p.band, tot = B.h1 + B.gap + B.h2;
    const a = labelPlane(B.name, B.w, B.h1, 'rgba(0,0,0,0.6)'); a.position.set(p.W / 2, p.L / 2 + tot / 2 - B.h1 / 2, H + 0.05); grp.add(a);
    const c = labelPlane(B.sub, B.w, B.h2, 'rgba(0,0,0,0.6)'); c.position.set(p.W / 2, p.L / 2 - tot / 2 + B.h2 / 2, H + 0.05); grp.add(c);
  }
  for (const back of [false, true]) { // engraved caliber name on both short ends
    const lp = labelPlane(p.label, bw - 12, p.lh, 'rgba(0,0,0,0.55)');
    lp.rotation.x = Math.PI / 2; if (back) lp.rotation.z = Math.PI;
    lp.position.set(p.W / 2, back ? p.L + 0.05 : -0.05, (H + 0.4 - 1.0) / 2); grp.add(lp);
  }
  return grp;
}

function post(p) {
  const q = p.post, bore = q.ri > 0 ? [[0, q.S - q.cap], [q.ri, q.S - q.cap], [q.ri, 0]] : [[0, 0]];
  const pts = [...bore, [q.ro - 0.6, 0], [q.ro, 0.6], [q.ro, q.S],
    [q.pr, q.S], [q.pr, q.S + q.ph - 0.3], [q.pr - 0.3, q.S + q.ph], [0, q.S + q.ph]].map(([r, z]) => new THREE.Vector2(r, z));
  const g = new THREE.LatheGeometry(pts, 40); g.rotateX(Math.PI / 2);
  return new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0x2e333b, roughness: 0.5, side: DS }));
}

function sprite(lines, color) {
  const c = document.createElement('canvas'); c.width = 900; c.height = 160; const g = c.getContext('2d');
  g.textAlign = 'center'; g.fillStyle = color; g.font = 'bold 56px Arial, sans-serif'; g.fillText(lines[0], 450, 62);
  g.fillStyle = '#444'; g.font = '36px Arial, sans-serif'; g.fillText(lines[1], 450, 122);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false }));
  s.scale.set(180, 32, 1); return s;
}

const GAP = 235;
P.forEach((p, i) => {
  const x = i * GAP;
  const a = insert(p, false); a.position.set(x, 0, 0); scene.add(a);
  const b = insert(p, true); b.position.set(x + 100, 0, 0); scene.add(b);
  p.ph.forEach(([u, v]) => { const k = post(p); k.position.set(x + 100 + u, v, p.fl); scene.add(k); }); // posts seated in the sockets
  const s = sprite([p.name, p.cap + ' rounds · standard | ridged + 4 posts'], p.color); s.position.set(x + 92.5, p.L + 40, 25); scene.add(s);
});
const cx = ((P.length - 1) * GAP + 185) / 2;
controls.target.set(cx, 110, 0);
camera.position.set(cx + 150, -980, 760);
controls.update();
(function loop() { requestAnimationFrame(loop); controls.update(); renderer.render(scene, camera); })();
"""


def main(cals=None, std=None, out=None):
    js = JS.replace("__PARAMS__", json.dumps(params(cals, std), separators=(",", ":")))
    out = Path(out) if out else ROOT / "docs" / "viewer_scene.js"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(js)
    # Standalone page next to the scene: three.js inlined, opens by double-click, works offline.
    page = (ROOT / "tools" / "viewer_page.html").read_text()
    lib = (ROOT / "tools" / "viewer_lib.js").read_text().replace("</script", "<\\/script")
    html = page.replace("/*__LIB__*/", lib).replace("/*__SCENE__*/", js)
    (out.parent / "viewer.html").write_text(html)
    print(out, len(js), "bytes")


if __name__ == "__main__":
    main()
