import json, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "g20_data.json")))
E = html.escape
rows = sorted(D["countries"], key=lambda c: -c["gdp"])
GROUP = {"g20": "G20 member", "guest": "Invited guest", "excluded": "G20 member, not invited"}
table = "".join(
    f'<tr><td><i class="sw {c["group"]}"></i>{E(c["label"])}</td><td>{GROUP[c["group"]]}</td>'
    f'<td class="n">{c["gdp"]/1000:,.2f}</td><td class="n">{c["growth"]:+.1f}</td><td class="n">{c["cpi"]:.1f}</td></tr>' for c in rows)
total = sum(c["gdp"] for c in D["countries"] if c["group"] != "excluded") / 1000

doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Miami G20 by GDP: a cartogram and a growth–inflation view</title>
<meta name="generator" content="Claude (Anthropic)">
<style>
:root{{--ink:#2b2b29;--muted:#6b6a65;--line:#dcd9d0;--bg:#faf9f6;--link:#1f5f8b;--g20:#3E6FA3;--guest:#D9822B}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);background:var(--bg);line-height:1.45}}
main{{max-width:1240px;margin:0 auto;padding:24px 18px 40px}}
h1{{font-size:clamp(24px,4.2vw,38px);line-height:1.15;margin:0 0 8px}}
h2{{font-size:clamp(20px,3vw,27px);margin:34px 0 6px}}
.lede{{max-width:880px;color:#45443f}}
a{{color:var(--link)}}
.legend{{display:flex;flex-wrap:wrap;gap:14px;font-size:14px;color:var(--muted);margin:8px 0 10px}}
.sw{{display:inline-block;width:14px;height:11px;border-radius:3px;margin-inline-end:6px;vertical-align:-1px}}
.sw.g20{{background:var(--g20)}} .sw.guest{{background:var(--guest)}} .sw.excluded{{border:1.6px dashed #3a3a38}}
.frame{{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}}
#carto{{display:block;width:100%;height:auto}}
#carto .cl{{font:600 12px system-ui,sans-serif;fill:#2b2b29;paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}}
#carto .cl.big{{font-size:14px}}
#carto .cv{{font:400 11px system-ui,sans-serif;fill:#45443f;paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}}
#carto .cty:hover{{fill-opacity:1;stroke:#2b2b29;stroke-width:1.5}}
#stage{{position:relative;height:min(78vh,720px);min-height:420px;background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden;touch-action:none}}
#stage canvas{{display:block}}
.lab{{font:600 12px system-ui,sans-serif;color:#2b2b29;background:rgba(255,255,255,.82);padding:1px 5px;border-radius:4px;white-space:nowrap;pointer-events:none}}
.ax{{font:600 13px system-ui,sans-serif;color:#1f5f8b;white-space:nowrap;pointer-events:none}}
.tk{{font:11px system-ui,sans-serif;color:#6b6a65;pointer-events:none}}
#compass{{position:absolute;left:0;top:0;z-index:3;pointer-events:none;transition:transform .6s ease;overflow:visible}}
#compass text{{font:700 12px system-ui,sans-serif;paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}}
#tip{{position:absolute;z-index:4;left:10px;bottom:10px;background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px 11px;font-size:14px;min-width:200px;box-shadow:0 2px 8px rgba(0,0,0,.08)}}
.ctrls{{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:10px 0;font-size:14px}}
.ctrls button{{font:inherit;border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;cursor:pointer}}
.ctrls button[aria-pressed="true"]{{background:var(--link);color:#fff;border-color:var(--link)}}
.note{{font-size:14px;color:var(--muted);max-width:900px}}
table{{border-collapse:collapse;font-size:14px;margin-top:8px;min-width:560px}}
.tw{{overflow-x:auto}}
th,td{{text-align:left;padding:5px 10px;border-bottom:1px solid var(--line)}} th{{font-weight:650}} td.n,th.n{{text-align:right;font-variant-numeric:tabular-nums}}
footer{{font-size:13px;color:var(--muted);border-top:1px solid var(--line);margin-top:30px;padding-top:12px}}
</style>
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}}}</script>
</head>
<body>
<main>
<h1>The Miami G20 by GDP</h1>
<p class="lede">The 35 countries at the G20 leaders' summit in Miami (14–15 Dec 2026): the 18 member countries that attended and the 17 countries the US presidency invited, including Armenia and Azerbaijan. South Africa, a member that was not invited, is drawn as a dashed outline. Together the 35 produce about US${total:.0f} trillion a year. All figures are IMF projections for 2026 (World Economic Outlook, October 2026).</p>

<h2>1. Map: each country's area equals its GDP</h2>
<p class="lede">Each country keeps its own outline but is resized so that its area is proportional to its 2026 GDP in US dollars, then placed as close to its real position as it can go without overlapping. Where a shape had to move, a dotted line joins it to its real location.</p>
<div class="legend"><span><i class="sw g20"></i>G20 member</span><span><i class="sw guest"></i>Invited guest</span><span><i class="sw excluded"></i>G20 member, not invited (South Africa)</span></div>
<div class="frame">{D["svg"]}</div>
<p class="note">The EU and the African Union also attend as blocs. They are not drawn, so that their members are not counted twice. Russia was represented by its foreign minister, with President Putin joining by video.</p>

<h2>2. The same shapes in 3D: GDP, inflation and growth</h2>
<p class="lede">Each country's GDP-sized outline from map 1 now stands in a 3D space. <strong>X is GDP</strong>, <strong>Y is inflation</strong> and <strong>Z is real growth</strong>. Growth above zero rises from the floor; growth below zero hangs beneath it, so Qatar, the UAE, Saudi Arabia and Ireland drop through. Because each footprint keeps its map-1 area, the US covers far more ground than it would on an ordinary map, where Russia, Canada and China all outsize it. Drag to turn the view, pinch or scroll to zoom, and tap a country for its figures. The compass turns with the view: each arrow points the way its axis increases, a faint arrow points away from you, and the compass moves to whichever corner is clear of the bars.</p>
<div class="ctrls">
 <span>GDP axis:</span><button id="xLin" aria-pressed="true">Linear</button><button id="xLog" aria-pressed="false">Log (spreads out smaller economies)</button>
 <span>Footprints:</span><button id="fpGdp" aria-pressed="true">Sized by GDP</button><button id="fpEq" aria-pressed="false">Same size</button>
 <button id="lbl" aria-pressed="false">Label every country</button><button id="reset">Reset view</button>
</div>
<div id="stage"><svg id="compass" width="190" height="190" viewBox="-95 -95 190 190" aria-label="Compass showing the directions of the X, Y and Z axes"></svg><div id="tip">Tap or hover over a country.</div></div>
<p class="note">GDP appears twice here, as each shape's position along X and as the size of its footprint; growth is shown only by height. On the linear GDP axis most countries crowd together below US$3 tn; the log setting spreads them out, with each step on the axis three times the one before. The floor is drawn at zero growth.</p>

<h2>The figures</h2>
<div class="tw"><table><thead><tr><th>Country</th><th>Status in Miami</th><th class="n">GDP 2026, US$ tn</th><th class="n">Real growth 2026, %</th><th class="n">Inflation 2026, %</th></tr></thead><tbody>{table}</tbody></table></div>

<footer>
<p><strong>Sources.</strong> GDP: IMF World Economic Outlook, Oct 2026, nominal GDP 2026 in current US dollars, as tabulated by <a href="https://ceoworld.biz/2026/11/05/global-gdp-2026-every-major-economy-ranked-by-the-imf/">CEOWORLD, 5 Nov 2026</a>. Growth and inflation: <a href="https://www.imf.org/-/media/files/publications/weo/2026/october/english/tablea.pdf">IMF WEO Oct 2026, Online Statistical Appendix, Tables A2, A4, A6, A7</a> (2026 projections; inflation is the annual average of consumer prices). Attendance: <a href="https://en.wikipedia.org/wiki/2026_G20_Miami_summit">2026 G20 Miami summit</a>; <a href="https://aa.com.tr/en/world/world-leaders-arrive-in-miami-for-21st-g20-summit-in-us/4157692">Anadolu, 13 Dec 2026</a>. Outlines: Natural Earth via <a href="https://github.com/topojson/world-atlas">world-atlas</a>; each outline drawn in a local equal-area projection; small islands and distant territories (Alaska, Hawaii, overseas departments) left out.</p>
<p>Prepared with Claude Opus 5.5 (Anthropic), 15 Dec 2026. The figures were read from the IMF tables by an automated tool; check any number against the IMF source before citing it. The 3D view loads the three.js library from jsDelivr and needs a connection.</p>
</footer>
</main>
<script>window.G20 = {json.dumps(D["countries"], separators=(",", ":"))};</script>
<script type="module">
import * as THREE from "three";
import {{ OrbitControls }} from "three/addons/controls/OrbitControls.js";
import {{ CSS2DRenderer, CSS2DObject }} from "three/addons/renderers/CSS2DRenderer.js";
const C = window.G20, stage = document.getElementById("stage"), tip = document.getElementById("tip");
const SY = 0.75, SZ = 1.0;                       // units per % inflation, per % growth
let xMode = "lin", fpMode = "gdp", allLabels = false;
const GX = g => xMode === "lin" ? (g / 1000) * 0.8 : (Math.log10(g) - Math.log10(20)) * 9;   // g in US$ bn
const scene = new THREE.Scene(); scene.background = new THREE.Color(0xffffff);
const cam = new THREE.PerspectiveCamera(40, 1, 0.1, 500); cam.up.set(0, 0, 1);
const ren = new THREE.WebGLRenderer({{ antialias: true }}); ren.setPixelRatio(Math.min(2, devicePixelRatio)); stage.appendChild(ren.domElement);
const lab = new CSS2DRenderer(); lab.domElement.style.cssText = "position:absolute;top:0;left:0;pointer-events:none"; stage.appendChild(lab.domElement);
const ctl = new OrbitControls(cam, ren.domElement); ctl.enableDamping = true;
const HOME = {{ pos: new THREE.Vector3(-9, -30, 21), tgt: new THREE.Vector3(13, 12, -2) }};
function home() {{ const a = (stage.clientWidth || 1) / (stage.clientHeight || 1); const f = a < 1.2 ? Math.min(2.1, 1.15 / a) : 1; cam.position.copy(HOME.tgt).add(HOME.pos.clone().sub(HOME.tgt).multiplyScalar(f)); ctl.target.copy(HOME.tgt); ctl.update(); }}
scene.add(new THREE.AmbientLight(0xffffff, 0.75)); const sun = new THREE.DirectionalLight(0xffffff, 0.9); sun.position.set(-20, -30, 40); scene.add(sun);
const sun2 = new THREE.DirectionalLight(0xffffff, 0.35); sun2.position.set(10, 20, -30); scene.add(sun2);
function txt(s, cls, v) {{ const d = document.createElement("div"); d.className = cls; d.textContent = s; const o = new CSS2DObject(d); o.position.copy(v); scene.add(o); return o; }}
const Y0 = 0, Y1 = 35, Z0 = -16, Z1 = 10;
const V = (x, y, z = 0) => new THREE.Vector3(x, y * SY, z * SZ);
let frame = [];
function axes() {{
  frame.forEach(o => {{ scene.remove(o); if (o.geometry) o.geometry.dispose(); }}); frame = [];
  const add = o => {{ scene.add(o); frame.push(o); return o; }};
  const xt = xMode === "lin" ? [0, 5000, 10000, 15000, 20000, 25000, 30000, 35000] : [20, 30, 100, 300, 1000, 3000, 10000, 30000];
  const xs = xt.map(GX), X0 = Math.min(...xs) - 0.5, X1 = Math.max(...xs) + 0.5;
  const pts = [];
  for (const x of xs) pts.push(V(x, Y0), V(x, Y1));
  for (let y = 0; y <= 35; y += 5) pts.push(V(X0, y), V(X1, y));
  add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({{ color: 0xd6d2c8 }})));
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(X1 - X0, (Y1 - Y0) * SY), new THREE.MeshBasicMaterial({{ color: 0x9fb4c7, transparent: true, opacity: 0.08, side: THREE.DoubleSide, depthWrite: false }}));
  floor.position.set((X0 + X1) / 2, (Y0 + Y1) / 2 * SY, 0); add(floor);
  const zr = []; for (let z = -15; z <= 10; z += 5) zr.push(V(X0, Y1, z), V(X0 + 0.6, Y1, z)); zr.push(V(X0, Y1, Z0), V(X0, Y1, Z1));
  add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(zr), new THREE.LineBasicMaterial({{ color: 0x8c897f }})));
  xt.forEach((g, i) => add(txt(xMode === "lin" ? "$" + g / 1000 + " tn" : (g >= 1000 ? "$" + g / 1000 + " tn" : "$" + g + " bn"), "tk", V(xs[i], -2.2))));
  for (let y = 0; y <= 35; y += 5) add(txt(y + "%", "tk", V(X1 + 1.4, y)));
  for (let z = -15; z <= 10; z += 5) add(txt((z > 0 ? "+" : "") + z + "%", "tk", V(X0 - 1.6, Y1, z)));
}}
// countries
const COL = {{ g20: 0x3e6fa3, guest: 0xd9822b, excluded: 0xffffff }};
const meshes = [], labels = [];
const KEY = new Set(["United States","China","Germany","India","Japan","Türkiye","Argentina","Qatar","Saudi Arabia","UAE","Vietnam","Nigeria","Egypt","Ireland","Russia","Brazil"]);
function shapeFrom(rings, s) {{
  return rings.map(r => {{ const sh = new THREE.Shape(); r.forEach(([x, y], i) => i ? sh.lineTo(x * s, y * s) : sh.moveTo(x * s, y * s)); return sh; }});
}}
function build() {{
  axes();
  meshes.forEach(m => {{ scene.remove(m); m.geometry.dispose(); }}); meshes.length = 0;
  labels.forEach(l => scene.remove(l)); labels.length = 0;
  C.forEach((c, i) => {{
    const area = fpMode === "eq" ? 0.7 : (c.gdp / 1000) * 0.33;
    const h = Math.max(0.06, Math.abs(c.growth) * SZ);
    const geo = new THREE.ExtrudeGeometry(shapeFrom(c.rings, Math.sqrt(area)), {{ depth: h, bevelEnabled: false }});
    const ex = c.group === "excluded";
    const mat = new THREE.MeshLambertMaterial({{ color: COL[c.group], transparent: true, opacity: ex ? 0.25 : 0.9 }});
    const m = new THREE.Mesh(geo, mat); m.position.copy(V(GX(c.gdp), c.cpi, c.growth < 0 ? c.growth : 0)); m.userData.i = i; scene.add(m); meshes.push(m);
    if (ex) {{ const e = new THREE.LineSegments(new THREE.EdgesGeometry(geo, 30), new THREE.LineDashedMaterial({{ color: 0x3a3a38, dashSize: 0.15, gapSize: 0.1 }})); e.computeLineDistances(); m.add(e); }}
    if (allLabels || KEY.has(c.label)) {{ const l = txt(c.label, "lab", V(GX(c.gdp), c.cpi, c.growth < 0 ? c.growth - 0.9 : c.growth + 0.7)); labels.push(l); }}
  }});
}}
build();
function press(on, off) {{ document.getElementById(on).setAttribute("aria-pressed", "true"); document.getElementById(off).setAttribute("aria-pressed", "false"); }}
document.getElementById("fpEq").onclick = () => {{ fpMode = "eq"; press("fpEq", "fpGdp"); build(); }};
document.getElementById("fpGdp").onclick = () => {{ fpMode = "gdp"; press("fpGdp", "fpEq"); build(); }};
document.getElementById("xLin").onclick = () => {{ xMode = "lin"; press("xLin", "xLog"); build(); }};
document.getElementById("xLog").onclick = () => {{ xMode = "log"; press("xLog", "xLin"); build(); }};
document.getElementById("lbl").onclick = e => {{ allLabels = !allLabels; e.target.setAttribute("aria-pressed", allLabels); build(); }};
document.getElementById("reset").onclick = home;
// picking
const ray = new THREE.Raycaster(), mp = new THREE.Vector2(); let hot = null;
const fmt = g => g >= 1000 ? "US$" + (g / 1000).toFixed(2) + " tn" : "US$" + Math.round(g) + " bn";
const GRP = {{ g20: "G20 member", guest: "Invited guest", excluded: "G20 member, not invited" }};
function pick(ev) {{
  const r = ren.domElement.getBoundingClientRect(); mp.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(mp, cam); const h = ray.intersectObjects(meshes, false)[0];
  if (hot) hot.material.emissive.setHex(0); hot = null;
  if (h) {{ hot = h.object; hot.material.emissive.setHex(0x333333); const c = C[hot.userData.i];
    tip.innerHTML = `<strong>${{c.label}}</strong> · ${{GRP[c.group]}}<br>GDP ${{fmt(c.gdp)}}<br>Growth ${{c.growth > 0 ? "+" : ""}}${{c.growth.toFixed(1)}}% · Inflation ${{c.cpi.toFixed(1)}}%`; }}
}}
ren.domElement.addEventListener("pointermove", pick); ren.domElement.addEventListener("pointerdown", pick);
function size() {{ const w = stage.clientWidth, h = stage.clientHeight; ren.setSize(w, h); lab.setSize(w, h); cam.aspect = w / h; cam.updateProjectionMatrix(); }}
addEventListener("resize", size); size(); home();
// ---- compass: X, Y, Z arrows that turn with the view, parked in the emptiest corner ----
const cmp = document.getElementById("compass");
const AX = [
  {{ v: new THREE.Vector3(1, 0, 0), name: "X", desc: "GDP", col: "#C0392B" }},
  {{ v: new THREE.Vector3(0, 1, 0), name: "Y", desc: "inflation", col: "#2E8B57" }},
  {{ v: new THREE.Vector3(0, 0, 1), name: "Z", desc: "growth", col: "#1F5F8B" }},
];
const q = new THREE.Quaternion();
function drawCompass() {{
  q.copy(cam.quaternion).invert();
  const items = AX.map(a => {{ const w = a.v.clone().applyQuaternion(q); return {{ a, x: w.x, y: -w.y, z: w.z }}; }}).sort((p, r) => p.z - r.z);
  const L = 40;
  let out = '<circle r="92" fill="rgba(255,255,255,.9)" stroke="#dcd9d0"/><circle r="3" fill="#2b2b29"/>';
  for (const it of items) {{
    const x = it.x * L, y = it.y * L, len = Math.hypot(x, y);
    const op = it.z < -0.2 ? 0.55 : 1;
    if (len > 3) {{
      const ux = x / len, uy = y / len, hx = x - ux * 9, hy = y - uy * 9;
      out += `<g opacity="${{op}}"><line x1="0" y1="0" x2="${{hx.toFixed(1)}}" y2="${{hy.toFixed(1)}}" stroke="${{it.a.col}}" stroke-width="3" stroke-linecap="round"/>`
           + `<path d="M${{x.toFixed(1)}},${{y.toFixed(1)}} L${{(hx - uy * 5).toFixed(1)}},${{(hy + ux * 5).toFixed(1)}} L${{(hx + uy * 5).toFixed(1)}},${{(hy - ux * 5).toFixed(1)}} Z" fill="${{it.a.col}}"/></g>`;
    }} else {{
      out += `<circle r="6" fill="none" stroke="${{it.a.col}}" stroke-width="2.5" opacity="${{op}}"/>`;
    }}
    const R = Math.max(len + 22, 34);
    it.tx = len > 3 ? x / len * R : 0; it.ty = (len > 3 ? y / len * R : -16) + 4; it.op = op;
  }}
  // keep the three axis names from sitting on top of each other
  for (let a = 0; a < items.length; a++) for (let b = 0; b < a; b++) {{
    const A = items[a], B = items[b];
    if (Math.abs(A.tx - B.tx) < 62 && Math.abs(A.ty - B.ty) < 14) A.ty = B.ty + (A.ty >= B.ty ? 14 : -14);
  }}
  for (const it of items) {{
    const tx = it.tx, ty = it.ty, op = it.op, anchor = "middle";
    out += `<text x="${{tx.toFixed(1)}}" y="${{ty.toFixed(1)}}" text-anchor="${{anchor}}" fill="${{it.a.col}}" opacity="${{op}}">${{it.a.name}} ${{it.a.desc}}</text>`;
  }}
  cmp.innerHTML = out;
}}
const tmpV = new THREE.Vector3(); let spot = null, lastPick = -1e9;
function parkCompass(t) {{
  if (t - lastPick < 250) return; lastPick = t;
  const W = stage.clientWidth, H = stage.clientHeight, S = 190, m = 6;
  const pts = [];
  for (const mesh of meshes) {{
    mesh.geometry.computeBoundingBox(); const bb = mesh.geometry.boundingBox;
    for (const z of [0, bb.max.z / 2, bb.max.z]) {{
      tmpV.set(mesh.position.x, mesh.position.y, mesh.position.z + z).project(cam);
      if (tmpV.z < 1) pts.push([(tmpV.x + 1) / 2 * W, (1 - tmpV.y) / 2 * H]);
    }}
  }}
  const tipR = tip.getBoundingClientRect(), stR = stage.getBoundingClientRect();
  const tL = tipR.left - stR.left, tT = tipR.top - stR.top, tR = tipR.right - stR.left;
  const cands = [[m, m], [W - S - m, m], [W - S - m, H - S - m], [m, (H - S) / 2], [W - S - m, (H - S) / 2], [(W - S) / 2, m], [(W - S) / 2, H - S - m]];
  let best = null, bestD = -1;
  for (const [x, y] of cands) {{
    if (x < tR && x + S > tL && y + S > tT) continue;
    const cx = x + S / 2, cy = y + S / 2;
    let d = Infinity; for (const [px, py] of pts) d = Math.min(d, Math.hypot(px - cx, py - cy));
    if (d > bestD) {{ bestD = d; best = [x, y]; }}
  }}
  if (best && (!spot || best[0] !== spot[0] || best[1] !== spot[1])) {{ spot = best; cmp.style.transform = `translate(${{best[0]}}px, ${{best[1]}}px)`; }}
}}
(function loop(t) {{ ctl.update(); ren.render(scene, cam); lab.render(scene, cam); drawCompass(); parkCompass(t || 0); requestAnimationFrame(loop); }})();
</script>
</body>
</html>'''
open(os.path.join(HERE, "..", "..", "g20-gdp-maps.html"), "w").write(doc)
print(len(doc))
