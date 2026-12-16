import json, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "g20_data.json")))
E = html.escape
# Liquidity data, Trading Economics country lists, read 16 Dec 2026.
# Policy rate: (latest, previous) in %. Euro-area members use the ECB rate.
RATE = {"United States":(4.25,4.0),"China":(3,3),"Japan":(1.25,1.25),"United Kingdom":(4,3.75),"India":(6,5.5),"Russia":(14,14),"Brazil":(13.75,13.75),
 "Canada":(2.75,2.5),"South Korea":(3.25,3),"Mexico":(6.25,6.5),"Australia":(4.85,4.85),"Türkiye":(36,36),"Indonesia":(6.25,6),"Saudi Arabia":(4.75,4.5),
 "Argentina":(29,29),"Poland":(3.75,3.75),"Singapore":(1.79,1.84),"UAE":(4.15,3.9),"Norway":(4.5,4.5),"Vietnam":(4.5,4.5),"Egypt":(20,20),
 "Kazakhstan":(15.75,15.75),"Nigeria":(23,23),"Qatar":(4.85,4.6),"Uzbekistan":(14,14),"Kenya":(8.75,8.75),"Azerbaijan":(6.5,6.5),"Armenia":(7.25,7),"South Africa":(7.25,7.25)}
EURO = ["Germany","France","Italy","Spain","Netherlands","Ireland","Finland"]
for k in EURO: RATE[k] = (2.65, 2.65)
# Foreign-exchange reserves as reported (amount, currency, millions or billions); converted at Trading Economics rates of 16 Dec 2026.
USD_PER = {"USD":1, "EUR":1.06664, "AUD":0.63887, "SAR":1/3.7525, "SGD":1/1.30445, "AED":1/3.6725, "NOK":1/10.1499, "QAR":1/3.6591}
RES = {"United States":(37852,"USD",1e-3),"China":(3384000,"USD",1e-3),"Japan":(1168500,"USD",1e-3),"United Kingdom":(220033,"USD",1e-3),"India":(698590,"USD",1e-3),
 "Russia":(687134,"USD",1e-3),"Brazil":(359797,"USD",1e-3),"Canada":(123510,"USD",1e-3),"South Korea":(449260,"USD",1e-3),"Mexico":(256247,"USD",1e-3),
 "Australia":(105252,"AUD",1e-3),"Türkiye":(54453,"USD",1e-3),"Indonesia":(147900,"USD",1e-3),"Saudi Arabia":(1677828,"SAR",1e-3),"Argentina":(47434,"USD",1e-3),
 "Poland":(285200,"USD",1e-3),"Singapore":(547769,"SGD",1e-3),"UAE":(943,"AED",1),"Norway":(799292,"NOK",1e-3),"Vietnam":(82653,"USD",1e-3),
 "Egypt":(57600,"USD",1e-3),"Kazakhstan":(64293,"USD",1e-3),"Nigeria":(53885,"USD",1e-3),"Qatar":(262420,"QAR",1e-3),"Uzbekistan":(58740,"USD",1e-3),
 "Kenya":(21684,"USD",1e-3),"Azerbaijan":(15430,"USD",1e-3),"Armenia":(7040,"USD",1e-3),"South Africa":(72645,"USD",1e-3)}
for c in D["countries"]:
    r, p = RATE[c["label"]]
    c["rate"], c["move"], c["real"] = r, round(r - p, 2), round(r - c["cpi"], 2)
    if c["label"] in RES:
        a, cur, sc = RES[c["label"]]; usd_bn = a * sc * USD_PER[cur]
        c["res"] = round(usd_bn / c["gdp"] * 100, 1)
    else:
        c["res"] = None
rows = sorted(D["countries"], key=lambda c: -c["gdp"])
GROUP = {"g20": "G20 member", "guest": "Invited guest", "excluded": "G20 member, not invited"}
table = "".join(
    f'<tr><td><i class="sw {c["group"]}"></i>{E(c["label"])}</td><td>{GROUP[c["group"]]}</td>'
    f'<td class="n">{c["gdp"]/1000:,.2f}</td><td class="n">{c["growth"]:+.1f}</td><td class="n">{c["cpi"]:.1f}</td>'
    f'<td class="n">{c["rate"]:g}</td><td class="n">{c["real"]:+.1f}</td><td class="n">{(f"{c[chr(114)+chr(101)+chr(115)]:.1f}" if c["res"] is not None else "euro area, see below")}</td><td class="n">{c["move"]:+.2f}</td></tr>' for c in rows)
# EU and euro area: G20 member bloc, shown in the table only (its member states are drawn on the maps).
# GDP = sum of members' IMF Oct 2026 figures (same CEOWORLD table); growth/inflation IMF WEO Oct 2026 Tables A1, A2, A5;
# reserves = Eurosystem foreign-currency reserves, end-Nov 2026, EUR 307,149 m (gold EUR 1,163,045 m excluded).
EA_GDP, EU_GDP = 19264.70, 22806.17
# African Union: GDP = sum of the 52 members with IMF Oct 2026 figures (Senegal, Eritrea and the Sahrawi Republic have none);
# growth and inflation = GDP-weighted averages of those members' IMF WEO Oct 2026 Table A4 / A7 figures, computed here.
AU_GDP = 3628.71
EA_RES = round(307149 * USD_PER["EUR"] / 1000 / EA_GDP * 100, 1)
EA_RATE = RATE["Germany"]
blocrows = (
    '<tr class="bloc"><td colspan="9"><strong>Blocs.</strong> The G20 has two member blocs. The EU was represented in Miami by Ursula von der Leyen and António Costa; the African Union by its chair, Burundi\'s President Évariste Ndayishimiye, and its Commission chair, Mahmoud Ali Youssouf. Neither bloc is drawn on the maps, because their member states that attended are drawn there separately.</td></tr>'
    f'<tr class="bloc"><td><i class="sw g20"></i>African Union (55 states)</td><td>G20 member (bloc)</td><td class="n">{AU_GDP/1000:,.2f}</td><td class="n">+4.3</td><td class="n">7.8</td>'
    '<td class="n">no shared central bank</td><td class="n">–</td><td class="n">no shared reserves</td><td class="n">–</td></tr>'
    f'<tr class="bloc"><td><i class="sw g20"></i>European Union (27 states)</td><td>G20 member (bloc)</td><td class="n">{EU_GDP/1000:,.2f}</td><td class="n">+1.4</td><td class="n">3.1</td>'
    '<td class="n">see euro area</td><td class="n">–</td><td class="n">see euro area</td><td class="n">–</td></tr>'
    f'<tr class="bloc sub"><td>of which euro area (21 states)</td><td>Shares the euro and the ECB</td><td class="n">{EA_GDP/1000:,.2f}</td><td class="n">+1.1</td><td class="n">3.1</td>'
    f'<td class="n">{EA_RATE[0]:g}</td><td class="n">{EA_RATE[0]-3.1:+.1f}</td><td class="n">{EA_RES:.1f}</td><td class="n">{EA_RATE[0]-EA_RATE[1]:+.2f}</td></tr>')
table += blocrows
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
.sw.g20{{background:var(--g20)}} tr.bloc td{{background:#f4f3ee}} tr.bloc.sub td:first-child{{padding-left:2.2em}} .sw.guest{{background:var(--guest)}} .sw.excluded{{border:1.6px dashed #3a3a38}}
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
.liqkey{{max-width:560px;margin:4px 0 10px}} .ramp{{height:12px;border-radius:6px;background:linear-gradient(90deg,#2f5d9a,#9db8d6,#efece4,#f2b36b,#e07b14)}} .rampl{{display:flex;justify-content:space-between;font-size:12px;color:var(--muted);margin-top:2px}}
.views #presets{{display:contents}} .views button{{font-size:13px}} .lens label{{display:flex;align-items:center;gap:6px}} .lens input{{width:150px}} .lens output{{min-width:44px;font-variant-numeric:tabular-nums;font-weight:600}} .hint{{color:var(--muted);font-size:13px}}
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
<p class="lede">Each country's GDP-sized outline from map 1 now stands in a 3D space. <strong>X is GDP</strong>, <strong>Y is inflation</strong> and <strong>Z is real growth</strong>. Growth above zero rises from the floor; growth below zero hangs beneath it, so Qatar, the UAE, Saudi Arabia and Ireland drop through. Because each footprint keeps its map-1 area, the US covers far more ground than it would on an ordinary map, where Russia, Canada and China all outsize it. Drag to turn the view, pinch or scroll to zoom, and tap a country for its figures. Eight preset viewpoints each use a different lens angle and magnification for comparison: long lenses (10–20°) flatten depth so a side view reads like a chart, wide lenses (60–90°) exaggerate depth up close. The lens slider changes the angle while holding the magnification; the magnification slider moves the camera nearer or farther. Magnification is measured against the overview. The compass turns with the view: each arrow points the way its axis increases, a faint arrow points away from you, and the compass moves to whichever corner is clear of the bars.</p>
<div class="ctrls">
 <span>GDP axis:</span><button id="xLin" aria-pressed="true">Linear</button><button id="xLog" aria-pressed="false">Log (spreads out smaller economies)</button>
 <span>Footprints:</span><button id="fpGdp" aria-pressed="true">Sized by GDP</button><button id="fpEq" aria-pressed="false">Same size</button>
 <button id="lbl" aria-pressed="false">Label every country</button>
</div>
<div class="legend"><span><i class="sw" style="background:rgba(43,43,43,.35);border:1.5px dotted #111"></i>Growth above zero</span><span><i class="sw" style="background:rgba(198,40,40,.4);border:1.5px dotted #8e1414"></i>Growth below zero</span><span><i class="sw excluded"></i>South Africa, not invited (pale, dashed)</span></div>
<div class="ctrls" role="group" aria-label="Liquidity heat map on the floor"><span>Liquidity on the floor:</span>
 <button data-liq="all" aria-pressed="true">All three, side by side</button><button data-liq="real" aria-pressed="false">Real interest rate</button><button data-liq="res" aria-pressed="false">Reserves</button><button data-liq="move" aria-pressed="false">Latest rate change</button><button data-liq="off" aria-pressed="false">Off</button></div>
<div class="liqkey"><div class="ramp"></div><div class="rampl"><span>Less liquidity</span><span>Neutral</span><span>More liquidity</span></div><p id="liqNote" class="hint"></p></div>
<div class="ctrls views" role="group" aria-label="Preset viewpoints"><span>Viewpoints:</span><span id="presets"></span></div>
<div class="ctrls lens">
 <label>Lens angle <input id="fov" type="range" min="10" max="90" step="1" value="40"> <output id="fovOut">40°</output></label>
 <label>Magnification <input id="mag" type="range" min="-2" max="2.6" step="0.01" value="0"> <output id="magOut">1.0×</output></label>
 <span class="hint" id="presetNote"></span>
</div>
<div id="stage"><svg id="compass" width="190" height="190" viewBox="-95 -95 190 190" aria-label="Compass showing the directions of the X, Y and Z axes"></svg><div id="tip">Tap or hover over a country.</div></div>
<p class="note">GDP appears twice here, as each shape's position along X and as the size of its footprint; growth is shown only by height. On the linear GDP axis most countries crowd together below US$3 tn; the log setting spreads them out, with each step on the axis three times the one before. The floor is drawn at zero growth.</p>

<h2>The figures</h2>
<div class="tw"><table><thead><tr><th>Country</th><th>Status in Miami</th><th class="n">GDP 2026, US$ tn</th><th class="n">Real growth 2026, %</th><th class="n">Inflation 2026, %</th><th class="n">Policy rate, %</th><th class="n">Real policy rate, %</th><th class="n">Reserves, % of GDP</th><th class="n">Latest rate change, points</th></tr></thead><tbody>{table}</tbody></table></div>

<footer>
<p><strong>Sources.</strong> GDP: IMF World Economic Outlook, Oct 2026, nominal GDP 2026 in current US dollars, as tabulated by <a href="https://ceoworld.biz/2026/11/05/global-gdp-2026-every-major-economy-ranked-by-the-imf/">CEOWORLD, 5 Nov 2026</a>. Growth and inflation: <a href="https://www.imf.org/-/media/files/publications/weo/2026/october/english/tablea.pdf">IMF WEO Oct 2026, Online Statistical Appendix, Tables A2, A4, A6, A7</a> (2026 projections; inflation is the annual average of consumer prices). Liquidity: central-bank policy rates (latest and previous decision), foreign-exchange reserves and exchange rates from Trading Economics country lists, read 16 Dec 2026 (<a href="https://tradingeconomics.com/country-list/interest-rate">interest rates</a>, <a href="https://tradingeconomics.com/country-list/foreign-exchange-reserves?continent=world">reserves</a>, <a href="https://tradingeconomics.com/currencies">currencies</a>); real rate = policy rate minus IMF 2026 inflation; reserves divided by IMF 2026 GDP. European Union and euro area: GDP is the sum of the members' IMF figures from the same table (27 and 21 states; Bulgaria joined the euro on 1 Jan 2026); growth and inflation are the IMF tables' European Union and euro area rows; reserves are the Eurosystem's foreign-currency reserves at end-November 2026, €307.1 bn (<a href="https://www.ecb.europa.eu/stats/balance_of_payments_and_external/international_reserves/templates/html/ecb.international_reserves_eur202611.en.html">ECB, 15 Dec 2026</a>), leaving out €1,163 bn of gold, which would raise the figure to 9.4% of GDP. African Union: GDP is the sum of the 52 members with IMF figures (Senegal, Eritrea and the Sahrawi Republic have none), and includes South Africa, which was not invited; growth and inflation are averages of those members' IMF figures weighted by GDP, worked out for this page, since the IMF publishes no African Union total; the AU has no shared currency or central bank, so the liquidity columns are empty. AU representation: <a href="https://www.africanews.com/2026/12/14/african-union-chair-expresses-regret-at-south-africas-exclusion-from-g20/">Africanews, 14 Dec 2026</a>. EU representation in Miami: <a href="https://euobserver.com/259044/this-week-eu-leaders-to-shun-russias-lavrov-at-g20-in-miami-and-eat-dinner-with-indias-modi-in-brussels-following-budget-fiasco/">EUobserver</a>. Singapore's figure is its overnight rate (SORA), as its central bank steers the exchange rate instead. Reserves are as each source reports them, mostly foreign currency only, and some exclude gold. Attendance: <a href="https://en.wikipedia.org/wiki/2026_G20_Miami_summit">2026 G20 Miami summit</a>; <a href="https://aa.com.tr/en/world/world-leaders-arrive-in-miami-for-21st-g20-summit-in-us/4157692">Anadolu, 13 Dec 2026</a>. Outlines: Natural Earth via <a href="https://github.com/topojson/world-atlas">world-atlas</a>; each outline drawn in a local equal-area projection; small islands and distant territories (Alaska, Hawaii, overseas departments) left out.</p>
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
/* camera presets are defined after the countries are built */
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
  const zr = []; for (let z = -15; z <= 10; z += 5) zr.push(V(X1, Y1, z), V(X1 - 0.6, Y1, z)); zr.push(V(X1, Y1, Z0), V(X1, Y1, Z1));   // growth ruler in the empty corner (large GDP, high inflation)
  add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(zr), new THREE.LineBasicMaterial({{ color: 0x8c897f }})));
  xt.forEach((g, i) => add(txt(xMode === "lin" ? "$" + g / 1000 + " tn" : (g >= 1000 ? "$" + g / 1000 + " tn" : "$" + g + " bn"), "tk", V(xs[i], -2.2))));
  for (let y = 0; y <= 35; y += 5) add(txt(y + "%", "tk", V(X1 + 1.4, y)));
  for (let z = -15; z <= 10; z += 5) add(txt((z > 0 ? "+" : "") + z + "%", "tk", V(X1 + 1.6, Y1, z)));
}}
// countries
const UP = 0x2b2b2b, DOWN = 0xc62828, UP_LINE = 0x111111, DOWN_LINE = 0x8e1414;   // growth above zero: translucent grey; below zero: translucent red
const meshes = [], labels = [];
const KEY = new Set(["United States","China","Germany","India","Japan","Türkiye","Argentina","Qatar","Saudi Arabia","UAE","Vietnam","Nigeria","Egypt","Ireland","Russia","Brazil"]);
function shapeFrom(rings, s) {{
  return rings.map(r => {{ const sh = new THREE.Shape(); r.forEach(([x, y], i) => i ? sh.lineTo(x * s, y * s) : sh.moveTo(x * s, y * s)); return sh; }});
}}
let build = function () {{
  axes();
  meshes.forEach(m => {{ scene.remove(m); m.geometry.dispose(); }}); meshes.length = 0;
  labels.forEach(l => scene.remove(l)); labels.length = 0;
  C.forEach((c, i) => {{
    const area = fpMode === "eq" ? 0.7 : (c.gdp / 1000) * 0.33;
    const h = Math.max(0.06, Math.abs(c.growth) * SZ);
    const geo = new THREE.ExtrudeGeometry(shapeFrom(c.rings, Math.sqrt(area)), {{ depth: h, bevelEnabled: false }});
    const ex = c.group === "excluded";
    const neg = c.growth < 0;
    const mat = new THREE.MeshLambertMaterial({{ color: neg ? DOWN : UP, transparent: true, opacity: ex ? 0.12 : (neg ? 0.38 : 0.3), depthWrite: false }});
    const m = new THREE.Mesh(geo, mat); m.position.copy(V(GX(c.gdp), c.cpi, c.growth < 0 ? c.growth : 0)); m.userData.i = i; scene.add(m); meshes.push(m);
    // dotted outline of the country's shape on the top and bottom faces
    const sc = Math.sqrt(area), lm = new THREE.LineDashedMaterial({{ color: neg ? DOWN_LINE : UP_LINE, dashSize: 0.07, gapSize: 0.06, transparent: true, opacity: ex ? 0.5 : 0.95 }});
    for (const r of c.rings) {{
      for (const z of [0, h]) {{
        const pts = r.map(([px, py]) => new THREE.Vector3(px * sc, py * sc, z)); pts.push(pts[0].clone());
        const ln = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), lm); ln.computeLineDistances(); m.add(ln);
      }}
    }}

    if (allLabels || KEY.has(c.label)) {{ const l = txt(c.label, "lab", V(GX(c.gdp), c.cpi, c.growth < 0 ? c.growth - 0.9 : c.growth + 0.7)); labels.push(l); }}
  }});
}};
// ---- liquidity heat map on the floor: warm = more liquidity, cool = less ----
let liqMode = "all"; const liqObjs = [];
const RAMP = [[0, 0x2f5d9a], [0.25, 0x9db8d6], [0.5, 0xefece4], [0.75, 0xf2b36b], [1, 0xe07b14]];
function rampCol(t) {{ t = Math.max(0, Math.min(1, t)); for (let k = 1; k < RAMP.length; k++) if (t <= RAMP[k][0]) {{ const [a, ca] = RAMP[k - 1], [b, cb] = RAMP[k]; return new THREE.Color(ca).lerp(new THREE.Color(cb), (t - a) / (b - a)); }} return new THREE.Color(RAMP[RAMP.length - 1][1]); }}
// each measure turned into a 0..1 "liquidity" score: 0.5 is neutral
const SCORE = {{
  real: c => 0.5 - c.real / 16,                                     // real rate −8 → 1 (cheap money), +8 → 0 (tight)
  res: c => c.res == null ? null : Math.min(1, Math.log(1 + c.res) / Math.log(1 + 15) * 0.5 + (c.res > 15 ? (c.res - 15) / 100 : 0)),   // 15% of GDP is neutral
  move: c => 0.5 - c.move / 1.0,                                    // a 0.5-point cut → 1, a 0.5-point hike → 0
}};
const LIQ_NOTE = {{
  all: "Three squares in front of each country, left to right: real interest rate, reserves, latest rate change. Grey = no comparable figure.",
  real: "Real interest rate = central-bank policy rate minus 2026 inflation. Below zero, money is cheap (warm); well above zero, it is tight (cool).",
  res: "Foreign-currency reserves as % of GDP: the buffer a country can draw on to pay for imports and defend its currency. Euro-area members share one pool of reserves, held by the ECB and their central banks, so they are shown grey; the euro area's own figure is in the table's EU rows. The US issues the main reserve currency, so its low figure means little.",
  move: "Latest central-bank decision: a cut adds liquidity (warm), a rise takes it away (cool), no change is neutral.",
  off: "",
}};
const glowTex = (() => {{ const cv = document.createElement("canvas"); cv.width = cv.height = 128; const g = cv.getContext("2d"); const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.6, "rgba(255,255,255,.95)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(cv); }})();
function footR(c) {{ const area = fpMode === "eq" ? 0.7 : (c.gdp / 1000) * 0.33; return Math.sqrt(area / Math.PI) * 1.25; }}
function liquidity() {{
  liqObjs.forEach(o => {{ scene.remove(o); o.geometry.dispose(); o.material.dispose(); }}); liqObjs.length = 0;
  document.getElementById("liqNote").textContent = LIQ_NOTE[liqMode];
  document.querySelector(".liqkey").style.display = liqMode === "off" ? "none" : "";
  if (liqMode === "off") return;
  C.forEach(c => {{
    const x = GX(c.gdp), y = c.cpi * SY;
    if (liqMode === "all") {{
      const s = 0.8, y0 = y - footR(c) - s * 0.7;
      ["real", "res", "move"].forEach((k, j) => {{
        const v = SCORE[k](c);
        const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), new THREE.MeshBasicMaterial({{ color: v == null ? 0xc9c6bd : rampCol(v), transparent: true, opacity: 0.95, side: THREE.DoubleSide, depthWrite: false }}));
        m.position.set(x + (j - 1) * (s + 0.06), y0, 0.02); scene.add(m); liqObjs.push(m);
      }});
    }} else {{
      const v = SCORE[liqMode](c); const r = footR(c) + 2.2;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(r * 2, r * 2), new THREE.MeshBasicMaterial({{ map: glowTex, color: v == null ? 0xc9c6bd : rampCol(v), transparent: true, opacity: 1, depthWrite: false, side: THREE.DoubleSide }}));
      m.position.set(x, y, 0.015); scene.add(m); liqObjs.push(m);
    }}
  }});
}}
const _build = build; build = function () {{ _build(); liquidity(); }};
document.querySelectorAll("[data-liq]").forEach(b => b.onclick = () => {{ liqMode = b.dataset.liq; document.querySelectorAll("[data-liq]").forEach(x => x.setAttribute("aria-pressed", x === b)); liquidity(); }});
build();
function press(on, off) {{ document.getElementById(on).setAttribute("aria-pressed", "true"); document.getElementById(off).setAttribute("aria-pressed", "false"); }}
document.getElementById("fpEq").onclick = () => {{ fpMode = "eq"; press("fpEq", "fpGdp"); build(); }};
document.getElementById("fpGdp").onclick = () => {{ fpMode = "gdp"; press("fpGdp", "fpEq"); build(); }};
document.getElementById("xLin").onclick = () => {{ xMode = "lin"; press("xLin", "xLog"); build(); goPreset(cur, true); }};
document.getElementById("xLog").onclick = () => {{ xMode = "log"; press("xLog", "xLin"); build(); goPreset(cur, true); }};
document.getElementById("lbl").onclick = e => {{ allLabels = !allLabels; e.target.setAttribute("aria-pressed", allLabels); build(); }};
// picking
const ray = new THREE.Raycaster(), mp = new THREE.Vector2(); let hot = null;
const fmt = g => g >= 1000 ? "US$" + (g / 1000).toFixed(2) + " tn" : "US$" + Math.round(g) + " bn";
const EA_RES = {EA_RES};
const GRP = {{ g20: "G20 member", guest: "Invited guest", excluded: "G20 member, not invited" }};
function pick(ev) {{
  const r = ren.domElement.getBoundingClientRect(); mp.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(mp, cam); const h = ray.intersectObjects(meshes, false)[0];
  if (hot) hot.material.emissive.setHex(0); hot = null;
  if (h) {{ hot = h.object; hot.material.emissive.setHex(0x333333); const c = C[hot.userData.i];
    tip.innerHTML = `<strong>${{c.label}}</strong> · ${{GRP[c.group]}}<br>GDP ${{fmt(c.gdp)}}<br>Growth ${{c.growth > 0 ? "+" : ""}}${{c.growth.toFixed(1)}}% · Inflation ${{c.cpi.toFixed(1)}}%<br>Policy rate ${{c.rate}}% (real ${{c.real > 0 ? "+" : ""}}${{c.real.toFixed(1)}}%) · last change ${{c.move > 0 ? "+" : ""}}${{c.move.toFixed(2)}}<br>Reserves ${{c.res == null ? "shared with the euro area (" + EA_RES + "% of euro-area GDP; see table)" : c.res.toFixed(1) + "% of GDP"}}`; }}
}}
ren.domElement.addEventListener("pointermove", pick); ren.domElement.addEventListener("pointerdown", pick);
function size() {{ const w = stage.clientWidth, h = stage.clientHeight; ren.setSize(w, h); lab.setSize(w, h); cam.aspect = w / h; cam.updateProjectionMatrix(); }}
addEventListener("resize", size); size();
// ---- eight preset viewpoints, each with its own lens angle and magnification ----
const pt = c => V(GX(c.gdp), c.cpi, c.growth / 2);
function boxOf(list) {{ const bb = new THREE.Box3(); list.forEach(c => {{ bb.expandByPoint(V(GX(c.gdp), c.cpi, 0)); bb.expandByPoint(V(GX(c.gdp), c.cpi, c.growth)); }}); return bb; }}
const asp = () => (stage.clientWidth || 1) / (stage.clientHeight || 1);
// distance at which a box of width w and height h fills the frame for a given lens angle
function fit(w, h, fov) {{ const t = Math.tan(fov * Math.PI / 360); return 1.1 * Math.max(h / 2 / t, w / 2 / (t * asp())); }}
function dirTo(az, el) {{ const a = az * Math.PI / 180, e = el * Math.PI / 180; return new THREE.Vector3(Math.cos(e) * Math.sin(a), -Math.cos(e) * Math.cos(a), Math.sin(e)); }}
function aim(list, az, el, fov, extra = 1) {{
  const bb = boxOf(list), tgt = bb.getCenter(new THREE.Vector3()), sz = bb.getSize(new THREE.Vector3());
  const d = dirTo(az, el), span = Math.max(sz.x, sz.y, sz.z);
  const w = Math.abs(d.y) > 0.7 ? sz.x : Math.abs(d.x) > 0.7 ? sz.y : span, h = d.z > 0.9 ? sz.y : Math.max(sz.z, span * 0.45);
  const dep = Math.abs(d.x) * sz.x + Math.abs(d.y) * sz.y + Math.abs(d.z) * sz.z;   // pull back by half the depth so the nearest shapes also fit
  return {{ tgt, pos: tgt.clone().add(d.multiplyScalar((fit(Math.max(w, 2) + 3, Math.max(h, 2) + 2, fov) + dep / 2) * extra)), fov }};
}}
const ALL = () => C, by = names => C.filter(c => names.includes(c.label));
const PRESETS = [
  {{ name: "Overview", note: "Standard 40° lens from above the front corner.", f: () => aim(ALL(), -32, 30, 40) }},
  {{ name: "Front: GDP and growth", note: "Long 15° lens from far away, looking along the inflation axis, so depth flattens and the view reads like a chart of GDP against growth.", f: () => aim(ALL(), 0, 0.5, 15) }},
  {{ name: "Side: inflation and growth", note: "Long 10° lens looking along the GDP axis from the small-economy end: inflation against growth.", f: () => aim(ALL(), -90, 0.5, 10) }},
  {{ name: "Top: GDP and inflation", note: "30° lens looking straight down: the footprints laid out by GDP and inflation, like a map.", f: () => aim(ALL(), 0, 89, 30) }},
  {{ name: "Below the floor: economies that shrank", note: "Wide 70° lens from under the floor, looking up at the countries with negative growth.", f: () => {{ const neg = C.filter(c => c.growth < 0); const v = aim(neg, -25, -28, 70, 0.75); return v; }} }},
  {{ name: "Close-up: US$1–5 trillion economies", note: "Long 18° lens, high magnification, on the crowded middle of the GDP range.", f: () => aim(C.filter(c => c.gdp >= 1000 && c.gdp <= 5500), -20, 22, 18) }},
  {{ name: "Close-up: United States and China", note: "35° lens close to the two largest economies.", f: () => aim(by(["United States", "China"]), -40, 24, 35) }},
  {{ name: "Close-up: high inflation", note: "25° lens on Argentina and Türkiye, the two countries with inflation above 30%.", f: () => aim(by(["Argentina", "Türkiye"]), -8, 38, 25, 1.9) }},
];
let cur = 0, refD = 1, tween = null;
const holder = document.getElementById("presets");
PRESETS.forEach((p, i) => {{ const b = document.createElement("button"); b.textContent = (i + 1) + ". " + p.name; b.title = p.note; b.onclick = () => goPreset(i); holder.appendChild(b); }});
function markPreset() {{ [...holder.children].forEach((b, i) => b.setAttribute("aria-pressed", i === cur)); document.getElementById("presetNote").textContent = PRESETS[cur].note; }}
const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
function goPreset(i, instant) {{
  cur = i; markPreset();
  const ov = PRESETS[0].f(); refD = ov.pos.distanceTo(ov.tgt) * Math.tan(ov.fov * Math.PI / 360);   // reference for 1.0× magnification
  const v = PRESETS[i].f();
  if (instant) {{ cam.position.copy(v.pos); ctl.target.copy(v.tgt); cam.fov = v.fov; cam.updateProjectionMatrix(); ctl.update(); readout(); return; }}
  tween = {{ t0: performance.now(), p0: cam.position.clone(), q0: ctl.target.clone(), f0: cam.fov, v }};
}}
function stepTween(now) {{
  if (!tween) return; const k = Math.min(1, (now - tween.t0) / 900), e = ease(k);
  cam.position.lerpVectors(tween.p0, tween.v.pos, e); ctl.target.lerpVectors(tween.q0, tween.v.tgt, e);
  cam.fov = tween.f0 + (tween.v.fov - tween.f0) * e; cam.updateProjectionMatrix(); readout();
  if (k === 1) tween = null;
}}
// magnification = how much larger things look than in the overview: depends on lens angle and distance
const magNow = () => refD / (cam.position.distanceTo(ctl.target) * Math.tan(cam.fov * Math.PI / 360));
const fovEl = document.getElementById("fov"), magEl = document.getElementById("mag");
function readout() {{
  const m = magNow();
  document.getElementById("fovOut").textContent = Math.round(cam.fov) + "°";
  document.getElementById("magOut").textContent = (m < 10 ? m.toFixed(1) : Math.round(m)) + "×";
  fovEl.value = Math.round(cam.fov); magEl.value = Math.log2(Math.max(0.25, Math.min(6, m)));
}}
// lens slider: change the angle but keep the same magnification by moving the camera (a "dolly zoom")
fovEl.oninput = () => {{ tween = null; const m = magNow(); cam.fov = +fovEl.value; cam.updateProjectionMatrix();
  const d = refD / (m * Math.tan(cam.fov * Math.PI / 360)); const dir = cam.position.clone().sub(ctl.target).normalize(); cam.position.copy(ctl.target).add(dir.multiplyScalar(d)); ctl.update(); readout(); }};
// magnification slider: move closer or farther along the line of sight, lens unchanged
magEl.oninput = () => {{ tween = null; const m = Math.pow(2, +magEl.value); const d = refD / (m * Math.tan(cam.fov * Math.PI / 360));
  const dir = cam.position.clone().sub(ctl.target).normalize(); cam.position.copy(ctl.target).add(dir.multiplyScalar(d)); ctl.update(); readout(); }};
ctl.addEventListener("change", () => {{ if (!tween) readout(); }});
ctl.addEventListener("start", () => {{ tween = null; }});
let lastW = stage.clientWidth; addEventListener("resize", () => {{ if (Math.abs(stage.clientWidth - lastW) > 40) {{ lastW = stage.clientWidth; goPreset(cur, true); }} }});
goPreset(0, true);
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
(function loop(t) {{ stepTween(performance.now()); ctl.update(); ren.render(scene, cam); lab.render(scene, cam); drawCompass(); parkCompass(t || 0); requestAnimationFrame(loop); }})();
</script>
</body>
</html>'''
open(os.path.join(HERE, "..", "..", "g20-gdp-maps.html"), "w").write(doc)
print(len(doc))
