import html, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "maps")]
from dip_content import *
import json
from maps_spec import COUNTRY_MAPS, SECTOR_MAPS
SVG = json.load(open(os.path.join(HERE, "maps", "svgs.json")))

out = sys.argv[1] if len(sys.argv) > 1 else "diplomatic.html"
E = html.escape
RTL = {"ar", "he"}
FILL = {"gray": "#ECEAE4", "green": "#CFE8C6", "orange": "#F7D3A6", "hollow": "transparent"}
LABEL = {"gray": "Fact", "green": "Gains held", "orange": "Faded or did not hold", "hollow": "Unknown or proposal"}

def md(t):
    s = E(t, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

ARROW = '<div class="arr" aria-hidden="true"><svg width="40" height="14" viewBox="0 0 40 14"><line x1="2" y1="7" x2="31" y2="7" stroke="#3a3a38" stroke-width="2"/><path d="M30,1 L39,7 L30,13 z" fill="#3a3a38"/></svg></div>'

def box(colour, text, col):
    cls = "box hollow" if colour == "hollow" else "box"
    return (f'<div class="{cls}" data-col="{E(col)}" style="background:{FILL[colour]}">'
            f'<span class="sr">{LABEL[colour]}: </span>{md(text)}</div>')

def board(rows, cols, notes=None, title=None, pid=""):
    n = len(cols)
    tmpl = "160px " + " 40px ".join(["300px"] * n)
    head = '<div class="rl"></div>' + "".join(
        (f'<div class="ch"><strong>{E(c)}</strong>' + (f'<span>{E(notes[i])}</span>' if notes else "") + "</div>")
        + ('<div></div>' if i < n - 1 else "") for i, c in enumerate(cols))
    body = ""
    for label, cells in rows:
        body += f'<div class="rl"><strong>{E(label)}</strong></div>'
        for i, (c, t) in enumerate(cells):
            body += box(c, t, cols[i]) + (ARROW if i < n - 1 else "")
    w = 160 + n * 300 + (n - 1) * 40 + 48
    t = f'<div class="bt">{E(title)}</div>' if title else ""
    return (f'<div class="frame" data-w="{w}"><button class="zoom" type="button">Zoom to read</button>'
            f'<div class="board" style="width:{w}px">{t}<div class="grid" style="grid-template-columns:{tmpl}">{head}{body}</div></div></div>')

def overview():
    cols = ["Brazil", "India", "South Africa"]; ids = ["brazil", "india", "safrica"]
    tmpl = "200px 300px 300px 300px"
    head = '<div class="rl"></div>' + "".join(f'<a class="ch link" href="#{i}"><strong>{E(c)} →</strong><span>open country board</span></a>' for c, i in zip(cols, ids))
    body = ""
    SM = ["map-pay", "map-med", "map-data", "map-energy", "map-food"]
    for k, (sector, cells) in enumerate(OVERVIEW):
        body += f'<div class="rl"><strong>{E(sector)}</strong><a class="ml" href="#{SM[k]}">map \u2192</a></div>'
        for (c, t), i, cn in zip(cells, ids, cols):
            cls = "box mini hollow" if c == "hollow" else "box mini"
            body += f'<a class="{cls}" href="#{i}" data-col="{E(cn)}" style="background:{FILL[c]}"><span class="sr">{LABEL[c]}: </span>{E(t)}</a>'
    w = 200 + 3 * 300 + 48 + 40
    down = '<div class="downs" aria-hidden="true">' + "".join('<svg width="14" height="40" viewBox="0 0 14 40"><line x1="7" y1="2" x2="7" y2="31" stroke="#3a3a38" stroke-width="2"/><path d="M1,30 L7,39 L13,30 z" fill="#3a3a38"/></svg>' for _ in range(3)) + "</div>"
    tier = ('<a class="box tierbox hollow" href="#tier"><strong>The diplomatic tier →</strong> Where the three meet: US trade pressure, IBSA, BRICS, the G20, the WTO, the WHO and climate finance. '
            'The question at this tier: can three states that each built a public tool at home share those tools without one of them gaining the power to cut the others off?</a>')
    scale = ('<a class="box tierbox top" href="#scale" style="background:#ECEAE4"><strong>Start here: tools, assets and benefits at state scale →</strong> '
             'How Illich’s tests for a single tool change when the user is a state.</a>')
    maps = ('<div class="box tierbox top mapsbox" style="background:#E3EEF6"><strong>Maps \u2192</strong> '
            '<a class="chip" href="#maps3">3 country maps</a> <a class="chip" href="#maps5">5 sector maps</a> '
            '<span class="mapsnote">Where each country\u2019s capacity sits, and the flows and chokepoints behind each sector.</span></div>')
    return (f'<div class="frame" data-w="{w}"><button class="zoom" type="button">Zoom to read</button><div class="board" style="width:{w}px">{scale}{maps}'
            f'<div class="grid ov" style="grid-template-columns:{tmpl}">{head}{body}</div>{down}{tier}</div></div>')

SEQ = ["overview", "scale", "brazil", "india", "safrica", "tier", "maps3", "maps5", "glossary", "references"]
NAMES = {k: T[k][0] for k in SEQ}

def pager(p):
    n = SEQ.index(p); a = SEQ[n - 1] if n else None; b = SEQ[n + 1] if n < len(SEQ) - 1 else None
    l = f'<a href="#{a}">← {E(NAMES[a])}</a>' if a else "<span></span>"
    r = f'<a href="#{b}">{E(NAMES[b])} →</a>' if b else "<span></span>"
    return f'<nav class="pager">{l}{r}</nav>'

def tags(key):
    return ('<details class="tr"><summary>Page name in other languages</summary><ul class="tags">' +
            "".join(f'<li lang="{c}" dir="{d}"><span class="code">{c}</span> {E(v)}</li>' for (c, _, d), v in zip(LANGS[1:], T[key][1:])) +
            "</ul></details>")

LEGEND = ('<div class="legend"><span><i style="background:#CFE8C6"></i>Gains held</span><span><i style="background:#F7D3A6"></i>Faded or did not hold</span>'
          '<span><i style="border:2px solid #3a3a38"></i>Unknown or proposal</span><span><i style="background:#ECEAE4"></i>Fact</span><a href="#glossary">Terms and abbreviations explained \u2192</a></div>')

def section(pid, inner, back=True):
    b = '<a class="back" href="#overview">← Overview</a>' if back else ""
    return f'<section id="{pid}" class="page">{b}{inner}{pager(pid)}{tags(pid)}</section>'

COUNTRY_LEDE = {
 "brazil": "What Brazil had built in advance is mostly public: a central-bank payment system, public laboratories and a universal health system. Its weak spot is physical: the fertiliser its farms import. Under US tariff pressure in 2026, the public payment system held.",
 "india": "India built the template others now copy: digital public infrastructure at continental scale. Its gaps are upstream, in drug ingredients bought from China and cooking gas shipped through Hormuz, and in the question of who could switch its digital systems off.",
 "safrica": "South Africa\u2019s changes in payments and AI in 2025\u201326 were reforms rather than responses to a crisis; electricity and fertiliser were the real crises. Its mRNA vaccine hub is the only institution on these pages set up specifically to teach other countries to make a product themselves. Of the three countries, it faced the most US pressure: tariffs, removal from a trade scheme and exclusion from the G20.",
}

THEORY = [
 ("Ivan Illich", "Outwitting the ‘Developed’ Countries (1969)", "https://www.nybooks.com/articles/1969/11/06/outwitting-the-developed-countries/",
  "The rich export outdated versions of their standard models.",
  "Illich's first argument at the scale of states: poor countries are sold industrial tools (schools, hospitals, cars) that make them dependent on the seller. The convivial alternative is to build tools that fit local needs and that people can run themselves."),
 ("Susan Strange", "States and Markets (1988)", "https://ora.ox.ac.uk/objects/uuid:34a4e706-a758-4a78-8d10-8a03cf4e6d63/files/md30a774793d5e7253acce82d37904379",
  "the power to shape and determine the structures of the global political economy",
  "Strange called this structural power and located it in four structures: security, production, finance and knowledge. Whoever designs a payment system, a patent rule or a cloud service sets the terms for everyone who uses it, so each is a small example of structural power. Whoever designs it sets the terms for everyone who uses it."),
 ("Henry Farrell & Abraham Newman", "Weaponized Interdependence (2019)", "https://cyberlaw.stanford.edu/publications/weaponized-interdependence-how-global-economic-networks-shape-state-coercion/",
  "deny network access to adversaries",
  "States at the hubs of global networks can watch traffic through them (the panopticon effect) or cut others off (the chokepoint effect), as the US and Europe did through SWIFT against Iranian banks in 2012. Illich called this 'radical monopoly': one kind of tool crowds out every other way of meeting a need, so the task can no longer be done without it."),
 ("G20 digital ministers", "Bengaluru outcome document (19 Aug 2023)", "https://carnegieendowment.org/india/research/2023/09/decoding-the-g20-consensus-on-digital-public-infrastructure-a-key-outcome-of-indias-presidency",
  "a set of shared digital systems that should be secure and interoperable",
  "The first multilateral description of digital public infrastructure, drafted under India's presidency. It is close to a convivial standard on interoperability, and silent on the harder tests: whether use is optional, and who can switch the system off."),
]
THEORY_NOTE = [
 ("Albert Hirschman", "National Power and the Structure of Foreign Trade (1945)",
  "Paraphrase: a large economy gains influence over small partners by making their trade depend on it, because they lose more than it does if trade stops. The US tariffs of 2025–26 on all three countries are this mechanism in use."),
 ("John Kingdon", "policy windows",
  "Paraphrase: change happens when a problem, a ready solution and political will line up. India's 2016 cash crunch is the textbook case: UPI already existed, and the crisis supplied the will. This is the page's ‘pre-stack’."),
 ("Yanis Varoufakis", "technofeudalism",
  "Paraphrase: platform owners now collect rent for access instead of earning profit in open markets. At state scale, card schemes, hyperscaler clouds and licensors collect that rent from whole countries."),
]

def scale_section():
    cards = "".join(f'<article class="term"><h3>{E(w)}</h3><blockquote><p>“{E(q)}”</p><footer>— <a href="{E(u)}" rel="noopener"><cite>{E(t)}</cite></a></footer></blockquote><p class="def">{E(d)}</p></article>' for w, t, u, q, d in THEORY)
    notes = "".join(f'<article class="term"><h3>{E(w)}</h3><p class="sub">{E(t)}</p><p class="def">{E(d)}</p></article>' for w, t, d in THEORY_NOTE)
    terms = ('<dl class="defs">'
      '<dt>Crisis window</dt><dd>A short period when a shock (a war, a tariff, a shortage, a pandemic) makes change possible that ordinary politics would block. Illich expected industrial institutions to break down; what follows depends on what people already understand.</dd>'
      '<dt>Pre-stack</dt><dd>Everything already in place when the window opens: the law, the institution, the physical systems, the trained people and the recurring money. Named after India’s “India Stack”, it is the state-scale version of the finding in the first set of pages: a crisis does not create capacity, it moves authority to whoever is ready.</dd>'
      '<dt>Outcome</dt><dd>What happened to the gains: held, faded, or not yet known. Each outcome names an institution.</dd>'
      '<dt>Post-technofeudal objective</dt><dd>A proposal, always shown hollow: what the sector would look like if no private or foreign rent-collector stood between citizens and the need, and if no one state could switch its partners off.</dd></dl>')
    inner = (f'<h2>{E(T["scale"][0])}</h2>'
             '<p class="lede">Illich tested tools one user at a time: can anybody use it, as often or as seldom as they like, for their own purpose? Lifted to international relations, the user is a state, and the same tests become questions about chokepoints, rent and who can say no.</p>'
             + board(SCALE["rows"], SCALE["cols"], title="Tool → Asset → Benefit") +
             '<h3>Four terms used on every board</h3>' + terms +
             '<h3>Theory behind the boards</h3><div class="terms">' + cards + '</div>'
             '<h3>Also drawn on, in paraphrase</h3><div class="terms">' + notes + '</div>'
             '<p class="note">A conflict of interest, stated plainly: these boards were drafted with Claude, a centrally run model built by a US company. On questions of US leverage over Brazil, India and South Africa, and on whether foreign clouds are chokepoints, that is a conflict worth weighing.<a href="#fn1" class="fnref">1</a></p>')
    return section("scale", inner)

def country(pid, rows):
    mid = {"brazil": "map-br", "india": "map-in", "safrica": "map-za"}[pid]
    inner = (f'<h2>{E(T[pid][0])}: five sectors</h2><p class="lede">{E(COUNTRY_LEDE[pid])} <a href="#{mid}">See it on the map \u2192</a></p>' + LEGEND +
             board(rows, COLS, COL_NOTE))
    return section(pid, inner)

def tier_section():
    inner = (f'<h2>{E(T["tier"][0])}</h2><p class="lede">The same four columns, applied to the forums where Brazil, India and South Africa act together, and to the pressure all three faced from Washington in 2025–26. Washington’s stated reasons are given in its own terms, beside what happened to each partner.</p>'
             + LEGEND + board(TIER, COLS, COL_NOTE) +
             '<h3>Reading across the tier</h3><ul class="read">'
             '<li><strong>Every public system that held was built before its crisis.</strong> Pix (2020), UPI (2016) and Afrigen’s platform (2021) were ready when tariffs, a cash crunch or a pandemic arrived. Brazil’s fertiliser plan (2022) and India’s LPG buffer were not, and those gaps showed.</li>'
             '<li><strong>The three states are each other’s best source of convivial tools.</strong> Afrigen trained Brazilian and Indian partners; UPI’s operator is helping African and South American states build their own payment systems; Brazil’s compulsory licence relied on Indian generics. IBSA is the only forum on this board that the three run alone.</li>'
             '<li><strong>The risk is that one of them becomes the new controller.</strong> A BRICS payment system run from one capital, or UPI offered as a service others pay to use, would recreate the chokepoint these systems were meant to avoid. The test from the first pages still applies: the task must still be possible without it.</li>'
             '<li><strong>Benefit-sharing that is voluntary has not paid.</strong> The Cali Fund for genetic data stayed almost empty in its first year; the pandemic benefit-sharing annex is unfinished. Binding terms, written before the next crisis, are the pre-stack.</li></ul>')
    return section("tier", inner)

SW = {"green": "#CFE8C6", "orange": "#F7D3A6", "gray": "#DEDBD2", "hollow": "#fff"}
def mapfig(m, link):
    items = "".join(f'<li><span class="num" style="background:{SW[c]};{"border:2px solid #3a3a38" if c=="hollow" else ""}">{i}</span><span><span class="sr">{LABEL[c]}: </span>{E(t)}</span></li>' for i, (c, t) in enumerate(m["key"], 1))
    return (f'<figure id="{m["id"]}" class="mapfig"><h3>{E(m["title"])}</h3><p class="lede">{E(m["lede"])}</p>'
            f'<div class="mapwrap">{SVG[m["id"]]}</div><ol class="mkey">{items}</ol>{link}</figure>')
SECTOR_BOARD_ROW = {"map-pay": "Money & payments", "map-med": "Medicines", "map-data": "Data, compute & AI", "map-energy": "Energy", "map-food": "Food"}
def maps3_section():
    chips = "".join(f'<a class="chip" href="#{m["id"]}">{i}. {E(T[m["board"]][0])}</a>' for i, m in enumerate(COUNTRY_MAPS, 1))
    figs = "".join(mapfig(m, f'<p class="maplink"><a href="#{m["board"]}">Open the {E(T[m["board"]][0])} board \u2192</a> \u00b7 <a href="#maps5">Same sectors at world scale \u2192</a></p>') for m in COUNTRY_MAPS)
    inner = (f'<h2>{E(T["maps3"][0])}</h2><p class="lede">One map per country, at national scale: where each pre-stack physically sits, which places held, and where pressure arrives from outside. Numbers match the key under each map; colours match the boards.</p>'
             + LEGEND + f'<nav class="chips" aria-label="Maps in this series">{chips}</nav>' + figs)
    return section("maps3", inner)
def maps5_section():
    chips = "".join(f'<a class="chip" href="#{m["id"]}">{E(m["title"].split(":")[0])}</a>' for m in SECTOR_MAPS)
    figs = "".join(mapfig(m, '<p class="maplink"><a href="#brazil">Brazil</a> \u00b7 <a href="#india">India</a> \u00b7 <a href="#safrica">South Africa</a> boards \u00b7 <a href="#maps3">Country maps \u2192</a></p>') for m in SECTOR_MAPS)
    inner = (f'<h2>{E(T["maps5"][0])}</h2><p class="lede">One map per sector, at world scale: the flows, chokepoints and partners behind each row of the boards. Each country is coloured by its outcome in that sector.</p>'
             + LEGEND + f'<nav class="chips" aria-label="Maps in this series">{chips}</nav>' + figs)
    return section("maps5", inner)

def glossary_section():
    t = "".join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in TERMS)
    a = "".join(f'<dt>{E(x)}</dt><dd>{E(y)}</dd>' for x, y in ABBR)
    inner = (f'<h2>{E(T["glossary"][0])}</h2><p class="lede">Every specialised term and abbreviation used on these pages, in plain words.</p>'
             f'<h3>Terms</h3><dl class="defs gl">{t}</dl><h3>Abbreviations</h3><dl class="defs gl">{a}</dl>')
    return section("glossary", inner)

def refs_section():
    body = "".join(f'<h3>{E(g)}</h3><ol>' + "".join(f'<li lang="{l}" dir="{"rtl" if l in RTL else "ltr"}"><span class="code">{l}</span> <a href="{E(u)}" rel="noopener">{E(t)}</a></li>' for l, t, u in items) + "</ol>" for g, items in REFS)
    inner = ('<h2>References · Referências · संदर्भ · Referencias · Références · Источники · 参考文献 · المراجع · מקורות</h2>'
             '<p>Figures carry their dates. Tariffs, wars and budgets on these pages changed month by month in 2026; check the newest source before citing. Each entry carries the language of the source.</p>' + body)
    return section("references", inner)

nav = "".join(f'<a href="#{p}">{E(NAMES[p])}</a>' for p in SEQ)
overview_sec = section("overview",
    '<p class="hint">Tap a country, a cell, or the boxes above and below the grid to open that board.</p>' + LEGEND + overview(), back=False)

doc = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(T["title"][0])}</title>
<meta name="description" content="Illich's conviviality at the scale of states: tools, assets and benefits, and five sectors (payments, medicines, data and AI, energy, food) in Brazil, India and South Africa, analysed by crisis window, pre-stack, outcome and post-technofeudal objective, with the diplomatic tier where the three meet.">
<meta name="keywords" content="Ivan Illich, conviviality, international relations, Brazil, India, South Africa, IBSA, BRICS, G20, Pix, UPI, PayShap, TRIPS waiver, mRNA hub, weaponized interdependence, structural power, technofeudalism, Brasil, Índia, África do Sul, भारत, ब्राज़ील, दक्षिण अफ़्रीका">
<meta name="generator" content="Claude (Anthropic)">
<meta property="og:title" content="{E(T["title"][0])}">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="pt_BR"><meta property="og:locale:alternate" content="hi_IN"><meta property="og:locale:alternate" content="es_ES"><meta property="og:locale:alternate" content="fr_FR"><meta property="og:locale:alternate" content="ru_RU"><meta property="og:locale:alternate" content="zh_CN"><meta property="og:locale:alternate" content="ja_JP"><meta property="og:locale:alternate" content="ar_AR"><meta property="og:locale:alternate" content="he_IL">
<style>
:root{{--ink:#2b2b29;--muted:#6b6a65;--line:#dcd9d0;--bg:#faf9f6;--link:#1f5f8b}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:system-ui,-apple-system,"Segoe UI","Noto Sans","Noto Sans Devanagari","Noto Sans SC","Noto Sans JP","Noto Sans Arabic","Noto Sans Hebrew",sans-serif;color:var(--ink);background:var(--bg);line-height:1.45}}
header{{padding:28px 20px 8px;max-width:1240px;margin:0 auto}}
h1{{font-size:clamp(26px,4.6vw,42px);margin:0 0 8px;line-height:1.15}}
h2{{font-size:clamp(22px,3.4vw,30px);margin:0 0 8px}}
h3{{font-size:19px;margin:26px 0 10px}}
main{{max-width:1240px;margin:0 auto;padding:0 20px 40px}}
a{{color:var(--link)}}
nav.toc{{display:flex;flex-wrap:wrap;gap:6px 16px;margin:12px 0;font-size:14px}}
nav.toc a.cur{{font-weight:650;text-decoration:none}}
.lede{{max-width:860px;color:#45443f}}
.legend{{display:flex;flex-wrap:wrap;gap:14px;font-size:14px;color:var(--muted);margin:8px 0 12px}}
.legend i{{display:inline-block;width:16px;height:12px;border-radius:3px;vertical-align:-1px;margin-inline-end:5px}}
.page{{display:none;padding:22px 0;border-top:1px solid var(--line)}} .page.active{{display:block}}
.back{{display:inline-block;margin:0 0 10px;font-size:15px;text-decoration:none}}
.hint{{margin:0 0 6px;font-size:14px;color:var(--muted)}}
.pager{{display:flex;justify-content:space-between;gap:12px;margin:14px 0 0;font-size:15px}} .pager a{{text-decoration:none}}
.frame{{position:relative;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:10px}}
.board{{position:absolute;left:0;top:0;transform-origin:0 0;padding:24px}}
.frame.zoomed{{overflow-x:auto}} .frame.zoomed .board{{position:relative;transform:none !important}}
.zoom{{position:absolute;right:10px;top:10px;z-index:3;border:1px solid var(--line);background:#fff;border-radius:999px;padding:4px 12px;font:inherit;font-size:13px;cursor:pointer}}
.frame.zoomed .zoom{{position:sticky;left:calc(100% - 120px);float:right;margin:10px}}
.bt{{font-size:28px;font-weight:650;margin:0 0 16px}}
.grid{{display:grid;column-gap:0;row-gap:18px;align-items:stretch}}
.ch{{font-size:17px;padding:0 2px 4px;display:flex;flex-direction:column;justify-content:flex-end}} .ch span{{font-size:13px;color:var(--muted);font-weight:400}}
a.ch{{text-decoration:none}} a.ch strong{{color:var(--link)}}
.rl{{font-size:16px;padding:10px 12px 0 0;line-height:1.25}}
.box{{border-radius:12px;padding:12px 14px;font-size:14px;line-height:1.38;border:1px solid rgba(0,0,0,.07);color:var(--ink)}}
.box.hollow{{border:2px solid #3a3a38}}
.arr{{display:flex;align-items:center;justify-content:center}}
a.box{{text-decoration:none;display:block}} a.box:hover{{outline:2px solid var(--link);outline-offset:1px}}
.grid.ov{{column-gap:14px;row-gap:14px}}
.box.mini{{font-size:16px;min-height:62px;display:flex;align-items:center}}
.tierbox{{margin:0 0 0 214px;width:928px;font-size:16px}}
.tierbox.top{{margin-bottom:20px}}
.downs{{display:flex;justify-content:space-around;margin:4px 0 4px 214px;width:928px}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
.terms{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px}}
.term{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px}}
.term h3{{margin:0 0 6px;font-size:18px}} .term .def{{margin:8px 0 0;font-size:15px}} .term .sub{{margin:0;color:var(--muted);font-size:14px}}
blockquote{{margin:0;border-inline-start:3px solid var(--link);padding:2px 0 2px 12px;font-size:17px}} blockquote p{{margin:0}} blockquote footer{{font-size:13px;color:var(--muted);margin-top:4px}}
dl.defs{{display:grid;grid-template-columns:minmax(150px,220px) 1fr;gap:8px 18px;max-width:980px;margin:0}} dl.defs dt{{font-weight:650}} dl.defs dd{{margin:0}}
ul.read li{{margin:8px 0;max-width:900px}}
.note{{font-size:14px;color:var(--muted);margin-top:18px;max-width:900px}}
.fnref{{font-size:11px;vertical-align:super;text-decoration:none;margin-inline-start:1px}}
details.tr{{margin-top:14px;font-size:13px;color:var(--muted)}} details.tr summary{{cursor:pointer}}
ul.tags{{list-style:none;padding:0;margin:8px 0 0;display:flex;flex-wrap:wrap;gap:6px}} ul.tags li{{background:#fff;border:1px solid var(--line);border-radius:6px;padding:3px 9px;font-size:13px}}
.code{{font:600 11px ui-monospace,monospace;color:var(--muted);text-transform:uppercase;margin-inline-end:4px}}
ol{{padding-inline-start:22px}} ol li{{margin:4px 0;font-size:14px}}
footer.site{{max-width:1240px;margin:0 auto;padding:20px 20px 40px;color:var(--muted);font-size:13px;border-top:1px solid var(--line)}}
.fn{{padding-inline-start:18px}} .fn code{{font-size:12px}}
a.ml{{display:block;font-size:13px;font-weight:400;margin-top:4px;text-decoration:none}}
nav.chips{{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 10px}} .chip{{display:inline-block;padding:6px 13px;border-radius:999px;background:var(--link);color:#fff;text-decoration:none;font-size:14px}}
.mapfig{{margin:22px 0 0;padding:18px 0 0;border-top:1px dashed var(--line);scroll-margin-top:10px}} .mapfig h3{{margin:0 0 4px;font-size:21px}}
.mapwrap{{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}}
svg.map{{display:block;width:100%;height:auto}}
svg.map .pl{{font:600 15px system-ui,sans-serif;fill:#2b2b29;paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}}
svg.map .pn{{font:700 13px system-ui,sans-serif;fill:#2b2b29}}
svg.map .al{{font:italic 600 14px system-ui,sans-serif;fill:#3a3a38;paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}}
svg.map .dl{{font:12px system-ui,sans-serif;fill:#45443f;paint-order:stroke;stroke:#fff;stroke-width:3px}}
svg.map .sea{{font:italic 14px system-ui,sans-serif;fill:#8aa3b5;letter-spacing:.5px}}
ol.mkey{{list-style:none;padding:0;margin:12px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:8px 18px}}
ol.mkey li{{display:flex;gap:10px;align-items:flex-start;font-size:14px;margin:0}}
.num{{flex:0 0 26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;border:1px solid #3a3a38}}
.maplink{{font-size:14px;margin:10px 0 0}}
.mapsbox .chip{{margin:4px 6px 4px 0;font-size:15px}} .mapsnote{{display:block;margin-top:4px;font-size:14px;color:#45443f}}
a.ml{{font-size:14px !important}}
/* narrow screens: the whiteboard reflows into cards */
body.stack .frame{{overflow:visible;background:transparent;border:0;height:auto !important}}
body.stack .board{{position:static;transform:none !important;width:auto !important;padding:0}}
body.stack .zoom,body.stack .arr,body.stack .downs,body.stack .grid>div.rl:empty,body.stack .ch:not(.link){{display:none}}
body.stack .grid{{display:block}}
body.stack .grid>div:not(:empty)+div{{}}
body.stack .rl{{font-size:18px;padding:18px 0 6px;border-top:1px solid var(--line);margin-top:8px}}
body.stack .box{{margin:0 0 8px}}
body.stack .box[data-col]::before{{content:attr(data-col);display:block;font:600 11px ui-monospace,monospace;text-transform:uppercase;color:var(--muted);margin-bottom:3px}}
body.stack .grid.ov .box[data-col]::before{{display:inline;margin:0 8px 0 0}}
body.stack .tierbox{{margin:10px 0;width:auto}}
body.stack a.ch.link{{display:inline-block;margin:0 10px 6px 0;padding:6px 12px;border-radius:999px;background:var(--link)}} body.stack a.ch.link strong{{color:#fff}} body.stack a.ch.link span{{display:none}}
body.stack .bt{{font-size:20px}}
body.stack dl.defs{{grid-template-columns:1fr}}
</style>
</head>
<body>
<header>
<h1>{E(T["title"][0])}</h1>
<p class="lede">Illich's conviviality at the scale of states. What counts as a tool, an asset and a benefit when the user is a country, and how five sectors in Brazil, India and South Africa fared in their crisis windows of 2025–26. A sequel to <a href="convivial.html">Convivial crisis windows</a>. Prepared with Claude<a href="#fn1" class="fnref" id="r1">1</a>, December 2026.</p>
<nav class="toc" aria-label="Pages">{nav}</nav>
</header>
<main>
{overview_sec}
{scale_section()}
{country("brazil", BRAZIL)}
{country("india", INDIA)}
{country("safrica", SAFRICA)}
{tier_section()}
{maps3_section()}
{maps5_section()}
{glossary_section()}
{refs_section()}
</main>
<footer class="site">{tags("title").replace("Page name","Title")}
<p>Hollow boxes are proposals or unknowns, not findings. Translations of page names are working translations, to be checked by a native speaker before citation.</p>
<ol class="fn"><li id="fn1">These boards were drafted by <strong>Claude Opus 5.5</strong> (model ID <code>claude-opus-5-5</code>), a large language model made by Anthropic, working with the author. The model’s built-in knowledge ends in June 2026; later events come from web searches run on 15 December 2026, listed under References. Claude can make mistakes, so check figures against the sources. It is also a centrally run model of the kind these pages ask readers to scrutinize, and it is built in the United States, whose trade pressure appears on several boards. <a href="#r1" aria-label="Back to text">↩</a></li></ol></footer>
<script>
function narrow(){{return window.innerWidth<760}}
function fit(){{document.body.classList.toggle('stack',narrow());
 document.querySelectorAll('.page.active .frame').forEach(function(f){{var b=f.querySelector('.board');
  if(narrow()){{f.style.height='';return}}
  if(f.classList.contains('zoomed')){{f.style.height=(b.offsetHeight+4)+'px';return}}
  var W=+f.dataset.w,s=Math.min(1,f.clientWidth/W);b.style.transform='scale('+s+')';f.style.height=(b.offsetHeight*s)+'px';}});}}
function route(){{var id=(location.hash||'#overview').slice(1);var t=document.getElementById(id);
 var inner=null;if(t&&!t.classList.contains('page')){{var pg=t.closest('.page');if(pg){{inner=t;t=pg}}else if(document.querySelector('.page.active')){{t.scrollIntoView();return}}}}if(!t)t=document.getElementById('overview');
 document.querySelectorAll('.page').forEach(function(s){{s.classList.toggle('active',s===t)}});
 document.querySelectorAll('nav.toc a').forEach(function(a){{a.classList.toggle('cur',a.getAttribute('href')==='#'+t.id)}});
 fit(); if(inner){{inner.scrollIntoView();return}} if(location.hash&&location.hash!=='#fn1'&&location.hash!=='#r1')window.scrollTo(0,0);}}
document.querySelectorAll('.zoom').forEach(function(z){{z.addEventListener('click',function(){{var f=z.closest('.frame');var on=f.classList.toggle('zoomed');z.textContent=on?'Fit to screen':'Zoom to read';f.querySelector('.board').style.transform=on?'none':'';fit();}})}});
window.addEventListener('hashchange',route);window.addEventListener('resize',fit);window.addEventListener('load',route);route();
</script>
</body>
</html>'''
open(out, "w").write(doc)
print(out, len(doc))
