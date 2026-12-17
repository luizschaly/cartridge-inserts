const P = [{"label":"9MM","name":"9mm Luger","color":"#3E6FB0","cap":86,"W":85.0,"L":250.0,"bwR":82.6,"H":14.96,"fl":1.6,"r":5.48,"pr":1.75,"cols":5,"rows":18,"px":15.91,"py":13.59,"x0":10.68,"y0":9.48,"nR":11.0,"nOff":-1.0,"nFl":3.0,"nMin":1.6,"core":true,"deck":2.0,"ow":2.0,"hw":1.2,"nw":2.0,"rr":1.2,"rIn":18.0,"rH":[0.36,0.7],"rGap":15.0,"lh":6.0,"tp":1.6,"post":{"ro":5.33,"ri":3.73,"S":31.69,"cap":2.0,"pr":1.6,"ph":1.2000000000000002}},{"label":".45 ACP","name":".45 ACP","color":"#C8463D","cap":76,"W":85.0,"L":250.0,"bwR":82.6,"H":16.18,"fl":1.6,"r":6.595,"pr":1.75,"cols":5,"rows":16,"px":15.35,"py":15.25,"x0":11.8,"y0":10.594999999999999,"nR":11.0,"nOff":-1.0,"nFl":3.0,"nMin":1.6,"core":true,"deck":2.0,"ow":2.0,"hw":1.2,"nw":2.0,"rr":1.2,"rIn":18.0,"rH":[0.36,0.7],"rGap":15.0,"lh":6.0,"tp":1.6,"post":{"ro":6.445,"ri":4.845000000000001,"S":34.39,"cap":2.0,"pr":1.6,"ph":1.2000000000000002}},{"label":".38 TPC","name":".38 TPC (Taurus)","color":"#3F9A5B","cap":86,"W":85.0,"L":250.0,"bwR":82.6,"H":14.44,"fl":1.6,"r":5.48,"pr":1.75,"cols":5,"rows":18,"px":15.91,"py":13.59,"x0":10.68,"y0":9.48,"nR":11.0,"nOff":-1.0,"nFl":3.0,"nMin":1.6,"core":true,"deck":2.0,"ow":2.0,"hw":1.2,"nw":2.0,"rr":1.2,"rIn":18.0,"rH":[0.36,0.7],"rGap":15.0,"lh":6.0,"tp":1.6,"post":{"ro":5.33,"ri":3.73,"S":30.54,"cap":2.0,"pr":1.6,"ph":1.2000000000000002}},{"label":".22 LR","name":".22 Long Rifle","color":"#8E5BA6","cap":136,"W":85.0,"L":250.0,"bwR":82.6,"H":13.03,"fl":1.6,"r":4.03,"pr":1.75,"cols":7,"rows":20,"px":11.09,"py":12.31,"x0":9.230000000000004,"y0":8.030000000000001,"nR":11.0,"nOff":-1.0,"nFl":3.0,"nMin":1.6,"core":true,"deck":2.0,"ow":2.0,"hw":1.2,"nw":2.0,"rr":1.2,"rIn":18.0,"rH":[0.36,0.7],"rGap":15.0,"lh":6.0,"tp":1.6,"post":{"ro":3.88,"ri":2.28,"S":27.4,"cap":2.0,"pr":1.6,"ph":1.2000000000000002}},{"label":".308 WIN","name":".308 Winchester","color":"#D9822B","cap":76,"W":85.0,"L":250.0,"bwR":82.6,"H":31.6,"fl":1.6,"r":6.505,"pr":1.75,"cols":5,"rows":16,"px":15.4,"py":15.27,"x0":11.7,"y0":10.504999999999999,"nR":11.0,"nOff":-1.0,"nFl":3.0,"nMin":1.6,"core":true,"deck":2.0,"ow":2.0,"hw":1.2,"nw":2.0,"rr":1.2,"rIn":18.0,"rH":[0.36,0.7],"rGap":15.0,"lh":6.0,"tp":1.6,"post":{"ro":6.355,"ri":4.755000000000001,"S":73.12,"cap":2.0,"pr":1.6,"ph":1.2000000000000002}}];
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
  for (let i = 0; i < p.cols; i++) for (let j = 0; j < p.rows; j++) {
    const x = p.x0 + i * p.px, y = p.y0 + j * p.py;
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
  const deck = outline(bx, 0, bw, p.L, 1.5, p.nR, axL, axR);
  C.forEach(([x, y]) => deck.holes.push(circle(x, y, p.r)));
  grp.add(new THREE.Mesh(ext(deck, Math.max(top, p.nFl), H), deckMat));
  if (top < p.nFl) { // band below notch floor: no notch cut
    const band = outline(bx, 0, bw, p.L, 1.5, 0.01, -1e3, 1e3); C.forEach(([x, y]) => band.holes.push(circle(x, y, p.r)));
    grp.add(new THREE.Mesh(ext(band, top, p.nFl), mat));
  }
  if (p.core) {
    // Outer skin + notch walls. Below the notch floor the outer outline has no notch,
    // so the notch floor is solid; above it the notch is cut through.
    const inner = () => outline(bx + p.ow, p.ow, bw - 2 * p.ow, p.L - 2 * p.ow, 0.5, p.nR + p.nw, axL, axR);
    const lo = outline(bx, 0, bw, p.L, 1.5, 0.01, -1e3, 1e3); lo.holes.push(inner());
    grp.add(new THREE.Mesh(ext(lo, 0, Math.min(top, p.nFl)), mat));
    const hi = outline(bx, 0, bw, p.L, 1.5, p.nR, axL, axR); hi.holes.push(inner());
    if (top > p.nFl) grp.add(new THREE.Mesh(ext(hi, p.nFl, top), mat));
    // Tubes around holes (instanced) + hole floors with push-out holes.
    const tube = new THREE.Shape(); tube.absarc(0, 0, p.r + p.hw, 0, Math.PI * 2, false); tube.holes.push(circle(0, 0, p.r));
    const flr = new THREE.Shape(); flr.absarc(0, 0, p.r + p.hw, 0, Math.PI * 2, false); flr.holes.push(circle(0, 0, p.pr));
    for (const [g, n] of [[ext(tube, p.fl, top), 0], [ext(flr, 0, p.fl), 1]]) {
      const im = new THREE.InstancedMesh(g, mat, C.length); const m4 = new THREE.Matrix4();
      C.forEach(([x, y], k) => im.setMatrixAt(k, m4.makeTranslation(x, y, 0))); grp.add(im);
    }
  } else {
    const fl = outline(bx, 0, bw, p.L, 1.5, 0.01, -1e3, 1e3); C.forEach(([x, y]) => fl.holes.push(circle(x, y, p.pr)));
    grp.add(new THREE.Mesh(ext(fl, 0, p.fl), mat));
  }
  if (ridged) { // two capsule ridges per long side, broken around the notch
    const spans = [[p.rIn, p.L / 2 - p.rGap], [p.L / 2 + p.rGap, p.L - p.rIn]];
    for (const f of p.rH) for (const x of [bx, bx + bw]) for (const [a, b] of spans) {
      const g = new THREE.CapsuleGeometry(p.rr, b - a, 6, 16); const m = new THREE.Mesh(g, mat);
      m.position.set(x, (a + b) / 2, H * f); grp.add(m);
    }
  }
  for (const back of [false, true]) { // engraved caliber name on both short ends
    const lp = labelPlane(p.label, bw - 12, p.lh, 'rgba(0,0,0,0.55)');
    lp.rotation.x = Math.PI / 2; if (back) lp.rotation.z = Math.PI;
    lp.position.set(p.W / 2, back ? p.L + 0.05 : -0.05, (H + 0.4 - 1.0) / 2); grp.add(lp);
  }
  return grp;
}

function post(p) {
  const q = p.post, pts = [[0, q.S - q.cap], [q.ri, q.S - q.cap], [q.ri, 0], [q.ro - 0.6, 0], [q.ro, 0.6], [q.ro, q.S],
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
  const k = post(p); k.position.set(x + 92.5, -28, 0); scene.add(k);
  const s = sprite([p.name, p.cap + ' rounds · standard | ridged · post'], p.color); s.position.set(x + 92.5, p.L + 40, 25); scene.add(s);
});
const cx = ((P.length - 1) * GAP + 185) / 2;
controls.target.set(cx, 110, 0);
camera.position.set(cx + 150, -980, 760);
controls.update();
(function loop() { requestAnimationFrame(loop); controls.update(); renderer.render(scene, camera); })();
