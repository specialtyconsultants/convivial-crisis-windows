// Builds the data for g20-gdp-maps.html: a GDP-area cartogram (2D SVG) and normalised outlines for the 3D view.
const fs = require("fs");
const d3 = require("d3-geo");
const tc = require("topojson-client");
const t50 = require("world-atlas/countries-50m.json"), t110 = require("world-atlas/countries-110m.json");
const C50 = tc.feature(t50, t50.objects.countries).features;
const C110 = tc.feature(t110, t110.objects.countries).features;

// IMF WEO Oct 2026: nominal GDP 2026 (US$ bn), real GDP growth 2026 (%), CPI inflation 2026 (annual avg %)
const D = [
 ["United States of America","United States","g20",32642.37,2.3,3.6],
 ["China","China","g20",21546.40,4.5,1.0],
 ["Germany","Germany","g20",5471.30,1.3,2.7],
 ["Japan","Japan","g20",4341.99,0.7,2.0],
 ["United Kingdom","United Kingdom","g20",4268.45,1.3,3.3],
 ["India","India","g20",4060.21,7.0,5.0],
 ["France","France","g20",3554.16,0.4,2.4],
 ["Russia","Russia","g20",2861.16,0.9,6.1],
 ["Italy","Italy","g20",2701.74,0.8,3.3],
 ["Brazil","Brazil","g20",2654.76,2.2,4.4],
 ["Canada","Canada","g20",2490.26,1.1,2.8],
 ["South Korea","South Korea","g20",2245.85,3.3,2.7],
 ["Mexico","Mexico","g20",2176.24,1.5,3.8],
 ["Australia","Australia","g20",2110.66,1.9,3.9],
 ["Turkey","Türkiye","g20",1817.99,2.7,31.2],
 ["Indonesia","Indonesia","g20",1479.95,5.1,3.3],
 ["Saudi Arabia","Saudi Arabia","g20",1343.35,-3.3,1.9],
 ["Argentina","Argentina","g20",768.21,2.1,32.5],
 ["Spain","Spain","guest",2085.28,2.5,3.7],
 ["Netherlands","Netherlands","guest",1423.86,1.5,2.9],
 ["Poland","Poland","guest",1133.09,3.4,3.2],
 ["Ireland","Ireland","guest",709.97,-1.0,3.4],
 ["Singapore","Singapore","guest",667.89,5.0,2.3],
 ["United Arab Emirates","UAE","guest",661.02,-3.9,4.5],
 ["Norway","Norway","guest",651.71,1.5,3.2],
 ["Vietnam","Vietnam","guest",542.13,8.4,4.7],
 ["Egypt","Egypt","guest",442.89,5.1,13.3],
 ["Kazakhstan","Kazakhstan","guest",397.92,4.4,10.3],
 ["Nigeria","Nigeria","guest",386.67,4.2,15.6],
 ["Finland","Finland","guest",338.56,1.7,2.4],
 ["Qatar","Qatar","guest",203.04,-15.6,3.6],
 ["Uzbekistan","Uzbekistan","guest",178.17,7.8,6.9],
 ["Kenya","Kenya","guest",151.15,4.5,6.0],
 ["Azerbaijan","Azerbaijan","guest",89.18,1.7,5.8],
 ["Armenia","Armenia","guest",32.97,5.5,4.6],
 ["South Africa","South Africa","excluded",489.08,1.0,4.4],
];

// Keep a country's main landmass and nearby polygons; drop distant territories (Alaska, Hawaii, French Guiana...).
function mainland(f) {
  const polys = f.geometry.type === "Polygon" ? [f.geometry.coordinates] : f.geometry.coordinates;
  const items = polys.map(p => { const g = { type: "Polygon", coordinates: p }; return { p, a: d3.geoArea(g), c: d3.geoCentroid(g) }; });
  items.sort((a, b) => b.a - a.a);
  const main = items[0];
  const keep = items.filter(it => d3.geoDistance(it.c, main.c) < 0.33 && it.a >= main.a * 0.004);
  return { type: "Feature", geometry: { type: "MultiPolygon", coordinates: keep.map(it => it.p) } };
}

// Local equal-area outline, normalised to area 1, centred on its centroid; outer rings only, decimated.
function outline(f) {
  const c = d3.geoCentroid(f);
  const proj = d3.geoAzimuthalEqualArea().rotate([-c[0], -c[1]]).scale(1000).translate([0, 0]);
  const path = d3.geoPath(proj);
  const area = path.area(f);
  const s = 1 / Math.sqrt(area);
  const rings = [];
  for (const poly of f.geometry.coordinates) {
    const ring = poly[0].map(pt => proj(pt)).filter(Boolean).map(([x, y]) => [x * s, -y * s]);
    const ra = Math.abs(ring.reduce((acc, p, i) => { const q = ring[(i + 1) % ring.length]; return acc + p[0] * q[1] - q[0] * p[1]; }, 0) / 2);
    if (ra < 0.012) continue;
    const step = Math.max(1, Math.floor(ring.length / 180));
    const r = ring.filter((_, i) => i % step === 0).map(([x, y]) => [Math.round(x * 1e4) / 1e4, Math.round(y * 1e4) / 1e4]);
    if (r.length >= 4) rings.push(r);
  }
  return { centroid: c, rings };
}

const byName = new Map(C50.map(f => [f.properties.name, f]));
const out = D.map(([wa, label, group, gdp, growth, cpi]) => {
  const f = mainland(byName.get(wa));
  const o = outline(f);
  return { label, group, gdp, growth, cpi, centroid: o.centroid, rings: o.rings };
});

// ---------- 2D cartogram ----------
const W = 1200, H = 620;
const proj = d3.geoEqualEarth().fitExtent([[10, 34], [W - 10, H - 10]], { type: "Sphere" });
const bg = d3.geoPath(proj).digits(1);
const A = 0.95; // px² per US$ bn
const nodes = out.map((c, i) => {
  const [x, y] = proj(c.centroid);
  const area = c.gdp * A, k = Math.sqrt(area);
  // bounding radius of the scaled outline
  let rmax = 0; for (const r of c.rings) for (const [px, py] of r) rmax = Math.max(rmax, Math.hypot(px, py));
  return { i, x, y, x0: x, y0: y, k, r: Math.max(rmax * k * 0.78, 3) + 2, rb: rmax * k * 0.95 + 2 };
});
for (let it = 0; it < 600; it++) {
  for (let a = 0; a < nodes.length; a++) for (let b = a + 1; b < nodes.length; b++) {
    const A1 = nodes[a], B1 = nodes[b];
    let dx = B1.x - A1.x, dy = B1.y - A1.y, d = Math.hypot(dx, dy) || 0.01;
    const min = A1.r + B1.r;
    if (d < min) {
      const push = (min - d) / 2, ux = dx / d, uy = dy / d;
      const wa = B1.r / (A1.r + B1.r), wb = A1.r / (A1.r + B1.r);
      A1.x -= ux * push * wa * 2; A1.y -= uy * push * wa * 2; B1.x += ux * push * wb * 2; B1.y += uy * push * wb * 2;
    }
  }
  for (const n of nodes) { n.x += (n.x0 - n.x) * 0.012; n.y += (n.y0 - n.y) * 0.012; n.x = Math.min(W - n.rb, Math.max(n.rb, n.x)); n.y = Math.min(H - n.rb, Math.max(n.rb, n.y)); }
}
const COL = { g20: "#3E6FA3", guest: "#D9822B", excluded: "none" };
let svg = [`<svg id="carto" viewBox="0 0 ${W} ${H}" role="img" aria-label="Cartogram: each attending country drawn with area proportional to its 2026 GDP">`];
svg.push(`<path d="${bg({ type: "Sphere" })}" fill="#EEF3F7"/>`);
for (const f of C110) { const d = bg(f); if (d) svg.push(`<path d="${d}" fill="#F7F6F2" stroke="#DAD6CC" stroke-width=".5"/>`); }
// leader lines from true position to displaced shape
nodes.forEach(n => { if (Math.hypot(n.x - n.x0, n.y - n.y0) > 14) svg.push(`<line x1="${n.x0.toFixed(1)}" y1="${n.y0.toFixed(1)}" x2="${n.x.toFixed(1)}" y2="${n.y.toFixed(1)}" stroke="#8C897F" stroke-width=".8" stroke-dasharray="2 2"/><circle cx="${n.x0.toFixed(1)}" cy="${n.y0.toFixed(1)}" r="1.6" fill="#8C897F"/>`); });
nodes.forEach(n => {
  const c = out[n.i];
  const d = c.rings.map(r => "M" + r.map(([px, py]) => `${(n.x + px * n.k).toFixed(1)},${(n.y - py * n.k).toFixed(1)}`).join("L") + "Z").join("");
  const ex = c.group === "excluded";
  svg.push(`<path class="cty" data-i="${n.i}" d="${d}" fill="${ex ? "#fff" : COL[c.group]}" fill-opacity="${ex ? 1 : 0.88}" stroke="${ex ? "#3a3a38" : "#fff"}" stroke-width="${ex ? 1.6 : 0.8}"${ex ? ' stroke-dasharray="4 3"' : ""}><title>${c.label}: US$${(c.gdp / 1000).toFixed(2)} tn</title></path>`);
});
// labels: big shapes labelled in the middle; small ones beside, moved to avoid overlaps
const boxes = [];
const hit = b => boxes.some(o => !(b.x2 < o.x1 || b.x1 > o.x2 || b.y2 < o.y1 || b.y1 > o.y2));
const order = nodes.slice().sort((a, b) => out[b.i].gdp - out[a.i].gdp);
for (const n of order) {
  const c = out[n.i]; const big = c.gdp >= 1300;
  const val = c.gdp >= 1000 ? `$${(c.gdp / 1000).toFixed(1)} tn` : `$${Math.round(c.gdp)} bn`;
  if (big) {
    const w = Math.max(c.label.length * 7.6, val.length * 6.6);
    boxes.push({ x1: n.x - w / 2, x2: n.x + w / 2, y1: n.y - 15, y2: n.y + 17 });
    svg.push(`<text x="${n.x.toFixed(1)}" y="${(n.y - 2).toFixed(1)}" class="cl big" text-anchor="middle">${c.label}</text><text x="${n.x.toFixed(1)}" y="${(n.y + 13).toFixed(1)}" class="cv" text-anchor="middle">${val}</text>`);
    continue;
  }
  const text = `${c.label} ${val}`, w = c.label.length * 6.9 + val.length * 5.9 + 4, h = 13, g = n.r * 0.7 + 4;
  const cands = [[g, 4, "start"], [-g, 4, "end"], [0, -g - 2, "middle"], [0, g + 11, "middle"], [g, -10, "start"], [g, 18, "start"], [-g, -10, "end"], [-g, 18, "end"], [g + 14, 30, "start"], [-g - 14, 30, "end"], [g + 14, -24, "start"]];
  let pick = null;
  for (const [dx, dy, a] of cands) {
    const x = n.x + dx, y = n.y + dy;
    const x1 = a === "start" ? x : a === "end" ? x - w : x - w / 2;
    const b = { x1, x2: x1 + w, y1: y - 11, y2: y + 3 };
    if (b.x1 < 2 || b.x2 > W - 2 || b.y1 < 2 || b.y2 > H - 2) continue;
    if (!hit(b)) { pick = { x, y, a, b }; break; }
  }
  if (!pick) { const a = "start", x = n.x + g, y = n.y + 4; pick = { x, y, a, b: { x1: x, x2: x + w, y1: y - 11, y2: y + 3 } }; }
  boxes.push(pick.b);
  const lead = Math.hypot(pick.x - n.x, pick.y - n.y) > g + 6 ? `<line x1="${n.x.toFixed(1)}" y1="${n.y.toFixed(1)}" x2="${pick.x.toFixed(1)}" y2="${(pick.y - 4).toFixed(1)}" stroke="#2b2b29" stroke-width=".6"/>` : "";
  svg.push(`${lead}<text x="${pick.x.toFixed(1)}" y="${pick.y.toFixed(1)}" class="cl" text-anchor="${pick.a}">${c.label} <tspan class="cv">${val}</tspan></text>`);
}
svg.push(`</svg>`);
fs.writeFileSync("g20_data.json", JSON.stringify({ svg: svg.join(""), countries: out.map(({ label, group, gdp, growth, cpi, rings }) => ({ label, group, gdp, growth, cpi, rings })) }));
console.log("ok", svg.join("").length);
