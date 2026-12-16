// Renders map specs (spec.json) to SVG strings (svgs.json) with d3-geo + Natural Earth outlines (world-atlas).
const fs = require("fs");
const d3 = require("d3-geo");
const tc = require("topojson-client");
const t50 = require("world-atlas/countries-50m.json"), t110 = require("world-atlas/countries-110m.json");
const C50 = tc.feature(t50, t50.objects.countries).features, C110 = tc.feature(t110, t110.objects.countries).features;
const specs = JSON.parse(fs.readFileSync("spec.json", "utf8"));

const FILL = { green: "#CFE8C6", orange: "#F7D3A6", gray: "#DEDBD2", hollow: "#FFFFFF" };
const DOT = { green: "#5E9A50", orange: "#D98A2B", gray: "#8C897F", hollow: "#FFFFFF" };
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const r1 = n => Math.round(n * 10) / 10;

function render(s) {
  const W = s.w || 1000, H = s.h || 560;
  let proj;
  if (s.kind === "world") {
    const pts = []; for (let lon = -170; lon <= 190; lon += 10) { pts.push([lon, -56]); pts.push([lon, 78]); } for (let lat = -56; lat <= 78; lat += 4) { pts.push([-169.9, lat]); pts.push([189.9, lat]); }
    const frame = { type: "MultiPoint", coordinates: pts };
    proj = d3.geoNaturalEarth1().rotate([-10, 0]).fitExtent([[8, 8], [W - 8, H - 8]], frame);
  } else {
    const [[x0, y0], [x1, y1]] = s.bbox;
    const frame = { type: "MultiPoint", coordinates: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]] };
    proj = d3.geoMercator().fitExtent([[8, 8], [W - 8, H - 8]], frame);
  }
  const path = d3.geoPath(proj).digits(1);
  const P = ll => proj(ll).map(r1);
  let o = [`<svg class="map" viewBox="0 0 ${W} ${H}" role="img" aria-labelledby="${s.id}-t"><title id="${s.id}-t">${esc(s.title)}</title>`];
  o.push(`<defs><marker id="${s.id}-ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3a3a38"/></marker><clipPath id="${s.id}-c"><rect width="${W}" height="${H}" rx="10"/></clipPath></defs>`);
  o.push(`<rect width="${W}" height="${H}" fill="#F7FAFC" rx="10"/><g clip-path="url(#${s.id}-c)">`);
  if (s.kind === "world") o.push(`<path d="${path({ type: "Sphere" })}" fill="#EEF3F7" stroke="none"/>`);
  const fills = s.fills || {};
  let countries = s.kind === "world" ? C110 : C50;
  if (s.kind !== "world") {
    const [[x0, y0], [x1, y1]] = s.bbox, m = 4;
    countries = countries.filter(f => { const [[a, b], [c, d]] = d3.geoBounds(f); return !(c < x0 - m || a > x1 + m || d < y0 - m || b > y1 + m) || a > c; });
  }
  for (const f of countries) {
    const n = f.properties.name; const c = fills[n];
    const focus = s.focus === n;
    let fill = c ? FILL[c] : (focus ? "#F3F1EA" : "#FBFAF7");
    let stroke = c === "hollow" ? "#3a3a38" : (focus ? "#8C897F" : "#CFCBC1");
    let sw = c === "hollow" ? 1.6 : (focus ? 1.4 : 0.5);
    const d = path(f); if (!d) continue;
    o.push(`<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"><title>${esc(n)}</title></path>`);
  }
  o.push(`</g>`);
  // arrows
  for (const a of s.arrows || []) {
    const [x1, y1] = P(a.from), [x2, y2] = P(a.to);
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2, dx = x2 - x1, dy = y2 - y1;
    const b = a.bend === undefined ? 0.2 : a.bend;
    const cx = r1(mx - dy * b), cy = r1(my + dx * b);
    const col = a.colour === "orange" ? "#C4721E" : a.colour === "green" ? "#4F8A42" : "#3a3a38";
    const dash = a.dash ? ' stroke-dasharray="6 5"' : "";
    o.push(`<path d="M${x1},${y1} Q${cx},${cy} ${x2},${y2}" fill="none" stroke="${col}" stroke-width="${a.width || 2}"${dash} marker-end="url(#${s.id}-ah)" opacity=".9"/>`);
    if (a.label) {
      const bx = a.lpos === "start" ? x1 : 0.25 * x1 + 0.5 * cx + 0.25 * x2, by = a.lpos === "start" ? y1 : 0.25 * y1 + 0.5 * cy + 0.25 * y2;
      const lx = r1(bx + (a.ldx || 0)), ly = r1(by + (a.ldy || 0));
      o.push(`<text x="${lx}" y="${ly}" class="al" text-anchor="${a.anchor || "middle"}">${esc(a.label)}</text>`);
    }
  }
  // small unnumbered dots
  for (const d of s.dots || []) {
    const [x, y] = P(d.ll);
    o.push(`<circle cx="${x}" cy="${y}" r="${d.r || 4.5}" fill="${DOT[d.colour || "gray"]}" stroke="#3a3a38" stroke-width="1"/>`);
    if (d.label) o.push(`<text x="${r1(x + (d.dx || 7))}" y="${r1(y + (d.dy || 4))}" class="dl" text-anchor="${d.anchor || "start"}">${esc(d.label)}</text>`);
  }
  // numbered points
  for (const p of s.points || []) {
    const [x, y] = P(p.ll);
    const hollow = p.colour === "hollow";
    o.push(`<g class="pt"><circle cx="${x}" cy="${y}" r="12" fill="${hollow ? "#fff" : FILL[p.colour]}" stroke="#3a3a38" stroke-width="${hollow ? 2 : 1.3}"/>`
      + `<text x="${x}" y="${r1(y + 4.5)}" class="pn" text-anchor="middle">${p.n}</text></g>`);
    if (p.label) {
      const anchor = p.anchor || "start";
      const lx = r1(x + (p.dx !== undefined ? p.dx : 17)), ly = r1(y + (p.dy !== undefined ? p.dy : 5));
      o.push(`<text x="${lx}" y="${ly}" class="pl" text-anchor="${anchor}">${esc(p.label)}</text>`);
    }
  }
  for (const t of s.texts || []) {
    const [x, y] = P(t.ll);
    o.push(`<text x="${x}" y="${y}" class="${t.cls || "rl"}" text-anchor="${t.anchor || "middle"}">${esc(t.text)}</text>`);
  }
  o.push(`</svg>`);
  return o.join("");
}
const out = {};
for (const s of specs) out[s.id] = render(s);
fs.writeFileSync("svgs.json", JSON.stringify(out));
console.log(Object.keys(out).map(k => k + ":" + out[k].length).join(" "));
