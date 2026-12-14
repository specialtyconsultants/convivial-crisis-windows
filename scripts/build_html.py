import json, html, re, math, sys
els = json.load(open(sys.argv[1]))
out = sys.argv[2]
BOARD = "https://claude.ai/artifact/NNvSHL619dq4dmh5jzxZjj"
LANGS = [("en","English","ltr"),("es","Español","ltr"),("fr","Français","ltr"),("ru","Русский","ltr"),
         ("zh","中文（普通话）","ltr"),("ja","日本語","ltr"),("ar","العربية","rtl"),("he","עברית","rtl")]
T = {  # page names
 "title": ["Convivial crisis windows","Ventanas de crisis para la convivencialidad","Fenêtres de crise pour la convivialité","Окна кризиса для конвивиальности","危机窗口与共生工具","コンヴィヴィアリティのための危機の窓","نوافذ الأزمات وأدوات التآنس","חלונות משבר וכלים לחיים משותפים"],
 "p1": ["Crisis windows","Ventanas de crisis","Fenêtres de crise","Окна кризиса","危机窗口","危機の窓","نوافذ الأزمات","חלונות משבר"],
 "p2": ["After technofeudalism","Después del tecnofeudalismo","Après le technoféodalisme","После технофеодализма","技术封建主义之后","テクノ封建制のあとで","ما بعد الإقطاع التقني","אחרי הטכנו-פאודליזם"],
 "p3": ["Israel 1: crisis windows","Israel 1: ventanas de crisis","Israël 1 : fenêtres de crise","Израиль 1: окна кризиса","以色列 1：危机窗口","イスラエル 1：危機の窓","إسرائيل 1: نوافذ الأزمات","ישראל 1: חלונות משבר"],
 "p4": ["Israel 2: common assets","Israel 2: bienes comunes","Israël 2 : biens communs","Израиль 2: общие активы","以色列 2：公共资产","イスラエル 2：共有資産","إسرائيل 2: الأصول المشتركة","ישראל 2: נכסים משותפים"],
 "p5": ["Iran 1: crisis windows","Irán 1: ventanas de crisis","Iran 1 : fenêtres de crise","Иран 1: окна кризиса","伊朗 1：危机窗口","イラン 1：危機の窓","إيران 1: نوافذ الأزمات","איראן 1: חלונות משבר"],
 "p6": ["Iran 2: common assets","Irán 2: bienes comunes","Iran 2 : biens communs","Иран 2: общие активы","伊朗 2：公共资产","イラン 2：共有資産","إيران 2: الأصول المشتركة","איראן 2: נכסים משותפים"],
 "p7": ["Saudi Arabia 1: crisis windows","Arabia Saudí 1: ventanas de crisis","Arabie saoudite 1 : fenêtres de crise","Саудовская Аравия 1: окна кризиса","沙特阿拉伯 1：危机窗口","サウジアラビア 1：危機の窓","السعودية 1: نوافذ الأزمات","ערב הסעודית 1: חלונות משבר"],
 "p8": ["Saudi Arabia 2: common assets","Arabia Saudí 2: bienes comunes","Arabie saoudite 2 : biens communs","Саудовская Аравия 2: общие активы","沙特阿拉伯 2：公共资产","サウジアラビア 2：共有資産","السعودية 2: الأصول المشتركة","ערב הסעודית 2: נכסים משותפים"],
}
GLOSS = [
 ("Convivial", ["convivencial","convivial ★","конвивиальный","共生的（convivial）","コンヴィヴィアル","تآنسي","קונביביאלי"],
  "Describes a tool or institution that widens what people can do for themselves, on their own terms, without making them depend on it.",
  "easily used, by anybody, as often or as seldom as desired", "Ivan Illich", "Tools for Conviviality (1973), ch. II", "https://www.monoskop.org/images/2/24/Illich_Ivan_Tools_for_Conviviality_1973.pdf"),
 ("Radical monopoly", ["monopolio radical","monopole radical","радикальная монополия","根本性垄断","根元的独占","الاحتكار الجذري","מונופול רדיקלי"],
  "Not one firm dominating a market, but one kind of product crowding out every other way of meeting a need, so people without it are shut out.",
  "Beyond a certain speed, motorized vehicles create remoteness which they alone can shrink.", "Ivan Illich", "Energy and Equity (1974), his transport example", "https://ecourses.uprm.edu/mod/resource/view.php?id=352"),
 ("Two watersheds", ["dos umbrales","deux seuils","два водораздела","两个分水岭","二つの分水嶺","العتبتان","שני קווי פרשת מים"],
  "Past the first threshold a tool solves real problems; past the second it starts producing the harms it was meant to cure and serves itself.",
  "medicine did become effective, just as cars did expand mobility", "David Cayley", "Ivan Illich: An Intellectual Journey (2021), on the first watershed", "https://thetedkarchive.com/library/david-cayley-illich-as-revolutionary"),
 ("Recovery of legal procedure", ["recuperación del procedimiento jurídico","reconquête de la procédure juridique","восстановление правовой процедуры","恢复法律程序","法的手続きの回復","استعادة الإجراء القانوني","השבת ההליך המשפטי"],
  "Formal rules that ordinary people can invoke themselves, without experts' permission. Illich counted law among the things a society must take back.",
  "three key cultural institutions that needed to be reclaimed", "Western New England University law faculty", "on Illich's science, language and law", "https://digitalcommons.wne.edu/facschol/248"),
 ("Commons", ["bienes comunes","communs","общее достояние (коммонс)","公地 / 共有资源","コモンズ","المشاعات","נחלת הכלל"],
  "Resources governed by the people who use them, through rules they make, rather than by a market or a state alone.",
  "for thousands of years people have self-organized to manage common-pool resources", "Elinor Ostrom et al.", "\u201cRevisiting the Commons,\u201d Science (1999)", "https://www.laits.utexas.edu/~mbs31415/Ostrom_etal.pdf"),
 ("Iatrogenesis", ["iatrogenia","iatrogenèse","ятрогения","医源性","医原病","الاعتلال علاجي المنشأ","יאטרוגניות"],
  "Harm caused by the healer: clinical (from treatment), social (medicine monopolizing health) and cultural (losing the ability to cope).",
  "The medical establishment has become a major threat to health.", "Ivan Illich", "Medical Nemesis (1975), first sentence", "https://archive.org/details/medicalnemesisex00illi"),
 ("Crisis window", ["ventana de crisis","fenêtre de crise","окно кризиса","危机窗口","危機の窓","نافذة الأزمة","חלון משבר"],
  "The short period when a crisis makes change possible. What happens depends on which alternatives already exist.",
  "Only a crisis \u2014 actual or perceived \u2014 produces real change.", "Milton Friedman", "Capitalism and Freedom (1982 preface)", "https://www.cato.org/commentary/defaming-milton-friedman.md"),
 ("Technofeudalism", ["tecnofeudalismo","technoféodalisme","технофеодализм","技术封建主义","テクノ封建制","الإقطاع التقني","טכנו-פאודליזם"],
  "Varoufakis's term for an economy where platforms collect rent for access (\u201ccloud rent\u201d) instead of earning profit in competitive markets.",
  "the thing that has killed capitalism is capital itself", "Yanis Varoufakis", "UnHerd (2023), introducing Technofeudalism", "https://unherd.com/2023/09/capitalism-is-dead-long-live-technofeudalism/"),
 ("Shock doctrine", ["doctrina del shock","stratégie du choc ★","доктрина шока","休克主义","ショック・ドクトリン ★","عقيدة الصدمة","דוקטרינת ההלם"],
  "Using the disorientation after a disaster to push through changes the public would otherwise reject. This project's guardrail is the convivial opposite.",
  "orchestrated raids on the public sphere in the wake of catastrophic events", "Naomi Klein", "The Shock Doctrine (2007), introduction", "https://archive.org/stream/fp_Naomi_Klein-The_Shock_Doctrine/Naomi_Klein-The_Shock_Doctrine_djvu.txt"),
]
REFS = [
 ("Primary texts", [
  ("en","Ivan Illich, Tools for Conviviality (Harper & Row, 1973). Chapters: Two Watersheds; The Multiple Balance; Recovery; Political Inversion.","https://www.monoskop.org/images/2/24/Illich_Ivan_Tools_for_Conviviality_1973.pdf"),
  ("ja","イヴァン・イリイチ『コンヴィヴィアリティのための道具』渡辺京二・渡辺梨佐訳（筑摩書房、2015年；初版 日本エディタースクール出版部、1989年）","https://cir.nii.ac.jp/crid/1130282269029099776?lang=en"),
  ("en","Ivan Illich, “Silence is a Commons” (Tokyo, 1982).","https://wiki.p2pfoundation.net/Silence_is_a_Commons"),
  ("en","Tools for Conviviality: overview and concepts (convivial tool, radical monopoly).","https://en.wikipedia.org/wiki/Tools_for_Conviviality"),
  ("en","On Illich’s three institutions to reclaim: science, language and law.","https://digitalcommons.wne.edu/facschol/248"),
 ]),
 ("Page 1: crisis windows (general cases)", [
  ("en","Community-owned solar microgrid in Adjuntas, Puerto Rico (Casa Pueblo).","https://www.renewableenergyworld.com/power-grid/microgrid/local-residents-in-puerto-rico-built-the-islands-first-community-owned-solar-microgrid/"),
  ("en","Casa Pueblo, ACESA and the Adjuntas microgrids (YES! Magazine).","https://www.yesmagazine.org/?p=111068"),
  ("en","Victory Gardens produced about 40% of US vegetables (National Park Service).","https://nps.gov/articles/victory-gardens-at-oak-ridge.htm"),
  ("en","Milton Friedman’s “only a crisis” and Naomi Klein’s critique (Cato).","https://www.cato.org/commentary/defaming-milton-friedman.md"),
 ]),
 ("Page 2: after technofeudalism", [
  ("en","Pix share of Brazil’s payments, H1 2026 (Rio Times, citing Banco Central do Brasil).","https://www.riotimesonline.com/brazil-pix-55-percent-payments-central-bank-2026/"),
  ("en","Pix as a US–Brazil trade flashpoint (Reuters via ARY News).","https://arynews.tv/pix-becomes-flashpoint-between-brazil-and-us"),
  ("en","Senators’ letter on automakers’ cybersecurity objections to right to repair.","https://www.warren.senate.gov/imo/media/doc/letter_to_automakers_re_right-to-repair_and_data_sharing.pdf"),
 ]),
 ("Israel", [
  ("en","Volunteer networks after October 7 (The Dispatch).","https://thedispatch.com/?p=51703"),
  ("en","Brothers and Sisters in Arms and the 2025 wildfire mobilization (eJewishPhilanthropy).","https://ejewishphilanthropy.com/?p=160435"),
  ("en","Clalit: founded 1911 by agricultural workers (Israel Ministry of Foreign Affairs).","https://embassies.gov.il/MFA/AboutIsrael/Israelat50/Pages/The%20Health%20Care%20System%20in%20Israel-%20An%20Historical%20Pe.aspx"),
  ("en","Haifa refinery strikes and the “electricity island” (Ynet).","https://www.ynetnews.com/article/bjlgn4c511g"),
  ("en","2026 defense budget and reservist costs (Ynet).","https://www.ynetnews.com/article/sknllpthze"),
  ("en","Israel’s 2026 budget and deficit (Israel Democracy Institute).","https://en.idi.org.il/articles/64481"),
  ("he","בחירות 2026 (המכון הישראלי לדמוקרטיה).","https://www.idi.org.il/policy/parties-and-elections/elections/2026-1/"),
  ("en","2026 election final results (Anadolu).","https://aa.com.tr/en/middle-east/factbox-with-all-votes-counted-how-israel-s-legislative-election-results-compare-with-previous-vote/4106721"),
  ("en","Digital shekel: Bank of Israel project page.","https://boi.org.il/en/economic-roles/payment-systems/future-payment-methods/digital-shekel-cbdc/"),
 ]),
 ("Iran", [
  ("en","Qanats: UNESCO World Heritage listing (multilingual description).","https://whc.unesco.org/en/list/1506"),
  ("en","Forty years of primary health care in Iran (Med J Islam Repub Iran, 2026).","https://repository.essex.ac.uk/43665/1/mjiri-v40n1p3-en.pdf"),
  ("en","Iran’s domestic payment rails and the war (Payment Expert).","https://paymentexpert.com/2026/04/07/iran-payments-collapse-war/"),
  ("en","Starlink crackdown and internet restrictions (Al Jazeera).","https://www.aljazeera.com/news/2026/10/14/iran-targets-starlink-as-tool-of-war-with-hints-at-internet-restrictions"),
  ("en","US Treasury on payment networks and the National Information Network.","https://home.treasury.gov/news/press-releases/sb0220"),
 ]),
 ("Saudi Arabia", [
  ("en","The Saudi economy after the Hormuz closure (Atlantic Council).","https://www.atlanticcouncil.org/wp-content/uploads/2026/10/the-saudi-economy-can-hold-out-through-years-end.pdf"),
  ("en","Q2 2026 contraction and Yanbu rerouting (Al-Monitor).","https://app.al-monitor.com/originals/2026/07/saudi-arabias-economy-shrinks-48-amid-iran-war-what-know"),
  ("en","2026 deficit and 2027 outlook (OilPrice).","https://oilprice.com/Latest-Energy-News/World-News/Saudi-Arabia-Sees-Smaller-Economic-Slump-as-More-Oil-Reaches-Market.amp.html"),
  ("en","Desalination dependence in the Gulf (Al Jazeera).","https://aljazeera.com/news/2026/3/8/how-targeting-of-desalination-plants-could-disrupt-water-supply-in-the-gulf"),
  ("en","Citizen’s Account extended through 2027 (Saudi Gazette).","https://saudigazette.com.sa/article/666535/saudi-arabia/king-salman-extends-citizen-account-program-and-additional-support-for-a-full-year"),
  ("en","Kafala reform and migrant workers (Walk Free).","https://www.walkfree.org/?p=35399"),
  ("en","E-payments 85% of retail payments in 2025 (Saudi Central Bank).","https://sama.gov.sa/en-US/MediaCenter/News/Pages/news-1139.aspx"),
  ("ar","«مدى» و«سريع»: أرقام المدفوعات الوطنية 2026 (عكاظ).","https://www.okaz.com.sa/economy/na/2266301"),
  ("en","HUMAIN: data-centre plans and VC fund (Semafor).","https://semafor.com/article/09/03/2026/saudi-ai-firm-humain-to-launch-giant-global-vc-fund-this-year"),
 ]),
]
RTL = {"ar","he"}
LINKS = {"e27":"ai","e28":"ai","e29":"ai"}
COL = {"gray":"#ECEAE4","green":"#CFE8C6","orange":"#F7D3A6","yellow":"#FBEFA8","blue":"#CFE0F5","pink":"#F6D3DE","purple":"#E1D6F3"}
SIZE = {"small":14,"body":16,"large":28,"title":48,"huge":96}

def md(t):
    lines = t.split("\n"); res=[]; inlist=False
    for ln in lines:
        s = html.escape(ln, quote=False)
        def link(m):
            label, url = m.group(1), m.group(2)
            mm = re.search(r"#page-(p\d+)", url)
            label = label.lstrip("@")
            if mm: return f'<a href="#{mm.group(1)}">{label}</a>'
            return f'<a href="{html.escape(url)}" rel="noopener">{label}</a>'
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        if s.startswith("- "):
            if not inlist: res.append("<ul>"); inlist=True
            res.append("<li>"+s[2:]+"</li>")
        else:
            if inlist: res.append("</ul>"); inlist=False
            res.append(s+"<br>")
    if inlist: res.append("</ul>")
    out="".join(res)
    return re.sub(r"(<br>)+$","",out)

def text_box(d):
    sz = SIZE.get(d.get("size","body"),16)
    t = d.get("text","")
    if d.get("wrap"):
        w = d["wrap"]
        lines = sum(max(1, math.ceil(len(x)*sz*0.5/w)) for x in t.split("\n"))
    else:
        w = int(max(len(x) for x in t.split("\n") or [""])*sz*0.55)+10; lines = t.count("\n")+1
    return w, int(lines*sz*1.4)+8

pages = {}
for i,d in els.items():
    pages.setdefault(d.get("page","p1"), {})[i]=d

def render_page(pid):
    E = pages[pid]; minx=miny=1e9; maxx=maxy=-1e9; geo={}
    for i,d in E.items():
        if d["type"]=="shape": x,y,w,h=d["x"],d["y"],d["w"],d["h"]
        elif d["type"]=="text":
            w,h=text_box(d); x,y=d["x"],d["y"]
            if i=="e264": h=110
        else: continue
        geo[i]=(x,y,w,h); minx=min(minx,x); miny=min(miny,y); maxx=max(maxx,x+w); maxy=max(maxy,y+h)
    pad=24; ox=-minx+pad; oy=-miny+pad; W=int(maxx-minx+2*pad); H=int(maxy-miny+2*pad)
    svg=[f'<svg class="arrows" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true"><defs><marker id="ah-{pid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3a3a38"/></marker></defs>']
    for i,d in E.items():
        if d["type"]!="arrow": continue
        a=geo.get(d["from"]); b=geo.get(d["to"])
        if not a or not b: continue
        x1=a[0]+a[2]+ox; y1=a[1]+a[3]/2+oy; x2=b[0]+ox; y2=b[1]+b[3]/2+oy
        dash=' stroke-dasharray="7 6"' if d.get("dash") else ""
        svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2-2}" y2="{y2}" stroke="#3a3a38" stroke-width="2"{dash} marker-end="url(#ah-{pid})"/>')
    svg.append("</svg>")
    divs=[]; hits=[]
    for i,d in E.items():
        if i=="e264":
            x,y,w,h=geo[i]
            chips="".join(f'<a class="chip" href="#{p}">{html.escape(T[p][0])}</a>' for p in ["p3","p4","p5","p6","p7","p8"])
            divs.append(f'<div class="t hub" style="left:{x+ox}px;top:{y+oy}px;width:{d["wrap"]}px;font-size:16px"><strong>Country pages</strong><div class="chips">{chips}</div></div>')
            continue
        if d["type"]=="shape":
            x,y,w,h=geo[i]; hollow=d.get("hollow")
            if i in LINKS:
                hits.append(f'<a class="hit" href="#{LINKS[i]}" aria-label="Open {html.escape(NAMES[LINKS[i]])}" style="left:{x+ox}px;top:{y+oy}px;width:{w}px;height:{h}px"></a>')
            bg="transparent" if hollow else COL.get(d.get("color","green"),"#CFE8C6")
            border="2px solid #3a3a38" if hollow else "1px solid rgba(0,0,0,.08)"
            al=d.get("textAlign","center"); sz=SIZE.get(d.get("size"),15)
            divs.append(f'<div class="shape{" hollow" if hollow else ""}" style="left:{x+ox}px;top:{y+oy}px;width:{w}px;min-height:{h}px;background:{bg};border:{border};text-align:{al};font-size:{sz}px;justify-content:{ {"left":"flex-start","right":"flex-end"}.get(al,"center") }"><div>{md(d.get("text",""))}</div></div>')
        elif d["type"]=="text":
            x,y,w,h=geo[i]; sz=SIZE.get(d.get("size","body"),16)
            cls="t" + (" big" if sz>=28 else "")
            wcss=f"width:{d['wrap']}px;" if d.get("wrap") else "white-space:nowrap;"
            divs.append(f'<div class="{cls}" style="left:{x+ox}px;top:{y+oy}px;{wcss}font-size:{sz}px">{md(d.get("text",""))}</div>')
    return W,H,"".join(svg)+"".join(divs)+"".join(hits)

def tags(key, cls="tags"):
    vals=T[key]
    return f'<ul class="{cls}" aria-label="Translations">' + "".join(
        f'<li lang="{c}" dir="{dr}" data-lang="{c}"><span class="code">{c}</span> {html.escape(v)}</li>' for (c,_,dr),v in zip(LANGS,vals)) + "</ul>"

order=["p1","p2","p3","p4","p5","p6","p7","p8"]
SEQ=["p1","p2","ai","p3","p4","p5","p6","p7","p8","glossary","references"]
NAMES={p:T[p][0] for p in order}; NAMES.update({"ai":"AI as a convivial tool","glossary":"Glossary","references":"References"})
def pager(p):
    n=SEQ.index(p); prev=SEQ[n-1] if n>0 else None; nxt=SEQ[n+1] if n<len(SEQ)-1 else None
    a=(f'<a href="#{prev}">\u2190 {html.escape(NAMES[prev])}</a>' if prev else '<span></span>')
    b=(f'<a href="#{nxt}">{html.escape(NAMES[nxt])} \u2192</a>' if nxt else '<span></span>')
    return f'<nav class="pager">{a}{b}</nav>'

nav="".join(f'<a href="#{p}">{html.escape(NAMES[p])}</a>' for p in SEQ)
langbtns='<button data-show="all" class="on">All</button>'+"".join(f'<button data-show="{c}" lang="{c}">{n}</button>' for c,n,_ in LANGS)
sections=[]
for n,p in enumerate(order):
    W,H,inner=render_page(p)
    back = '' if p=="p1" else '<a class="back" href="#p1">\u2190 Crisis windows</a>'
    hint = ('<a class="aibanner" href="#ai"><strong>Can AI be a convivial tool?</strong> Eight requirements \u2192</a>'
            '<p class="hint">Tap a country, the AI row or \u201cAfter technofeudalism\u201d to open that page.</p>') if p=="p1" else ''
    sections.append(f'''<section id="{p}" class="page">{back}{hint}
<div class="frame" data-w="{W}" data-h="{H}"><div class="board" style="width:{W}px;height:{H}px">{inner}</div></div>
{pager(p)}
<details class="tr"><summary>Page name in other languages</summary>{tags(p)}</details></section>''')
AI_REQ = [
 ("Anyone can use it", "Runs on affordable hardware, works offline, and needs no account or subscription."),
 ("The user sets the purpose", "No engagement, upsell or state goals built in. The user can stop at any time."),
 ("It stays optional", "The task can still be done without it. If it can't, it has become a radical monopoly."),
 ("A human path stays open", "No right, benefit, appeal or medical decision is reachable only through AI. This is Illich's recovery of legal procedure, applied to automation, and it is non-negotiable."),
 ("It builds competence", "It leaves people more capable, instead of training them to phrase things for the machine."),
 ("It is held in common", "Open weights, data and code, or member or public governance. No single firm or state controls it."),
 ("It can be inspected", "Training data and code are open to audit, as with the Swiss public model Apertus."),
 ("It amplifies no one by default", "Whoever controls the model must not decide whose voice is heard. Silence stays a commons."),
]
AI_TABLE = [
 ("Who can use it?","Anyone, offline-capable, cheap hardware","Account, subscription and connectivity required"),
 ("Whose purpose?","The user's; they can stop any time","Engagement, upsell or state goals built in"),
 ("Radical monopoly?","The task can still be done without it","Forms, appeals or care triage only work through it"),
 ("Overprogramming?","Builds the user's own competence","Users learn to phrase things for the machine"),
 ("Polarization?","Weights, data and governance open or member-held","A few firms or one state control the model"),
 ("Inspectable?","Training data and code open","Black box"),
]
def ai_section():
    req="".join(f'<li><strong>{html.escape(a)}.</strong> {html.escape(b)}</li>' for a,b in AI_REQ)
    rows="".join(f'<tr><th scope="row">{html.escape(a)}</th><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>' for a,b,c in AI_TABLE)
    return f'''<section id="ai" class="page"><a class="back" href="#p1">← Crisis windows</a>
<h2>Is AI a convivial tool?</h2>
<p class="lede"><strong>Not by nature.</strong> The same model can widen people's autonomy or enclose it, depending on who holds it, where it runs and whether using it is optional. So judge each deployment, not the technology.</p>
<blockquote class="pull"><p>“what fences did to pastures and cars did to streets”</p><footer>— Ivan Illich on computers and communication, <a href="https://wiki.p2pfoundation.net/Silence_is_a_Commons" rel="noopener"><cite>Silence is a Commons</cite></a> (Tokyo, 1982)</footer></blockquote>
<h3>Eight requirements for AI to count as convivial</h3>
<ol class="req">{req}</ol>
<h3>Where today's AI sits</h3>
<div class="poles">
<div class="pole bad"><h4>Past the second watershed</h4><p>Frontier cloud AI by default: centralized, metered and opaque, and moving toward a radical monopoly over writing, search and paperwork. In Varoufakis's terms, cloud capital that collects rent.</p></div>
<div class="pole mid"><h4>In between</h4><p>Public AI utilities such as Apertus: commons-like if governed openly and funded for upkeep, resource-like if they become a state monopoly. State-owned, as with Saudi Arabia's Humain, is not the same as publicly held.</p></div>
<div class="pole good"><h4>Can be convivial</h4><p>Small open models running on a device the user owns, working offline, with no one required to use them.</p></div>
</div>
<h3>A quick test for any deployment</h3>
<div class="tablewrap"><table class="test"><thead><tr><th>Test</th><th>Convivial pole</th><th>Manipulative pole</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">A conflict of interest, stated plainly: these pages were drafted with Claude, itself a centrally run model of the kind this test scrutinizes.<a href="#fn1" class="fnref">1</a> For who could hold AI's gains in common, see <a href="#p2">After technofeudalism</a>.</p>
{pager("ai")}</section>'''

def gcard(g):
    en,vals,defn,q,who,work,url=g
    tr="".join(f'<li lang="{c}" dir="{dr}" data-lang="{c}"><span class="code">{c}</span> {html.escape(v)}</li>' for (c,_,dr),v in zip(LANGS[1:],vals))
    return (f'<article class="term"><h3 lang="en">{html.escape(en)}</h3><p class="def">{html.escape(defn)}</p>'
            f'<blockquote><p>\u201c{html.escape(q)}\u201d</p><footer>\u2014 {html.escape(who)}, <a href="{html.escape(url)}" rel="noopener"><cite>{html.escape(work)}</cite></a></footer></blockquote>'
            f'<ul class="tags">{tr}</ul></article>')
gl_cards="".join(gcard(g) for g in GLOSS)
refs="".join(f'<h3>{html.escape(g)}</h3><ol>'+"".join(f'<li lang="{l}" dir="{"rtl" if l in RTL else "ltr"}"><span class="code">{l}</span> <a href="{html.escape(u)}" rel="noopener">{html.escape(t)}</a></li>' for l,t,u in items)+"</ol>" for g,items in REFS)
kw = ", ".join(["Ivan Illich","conviviality","Tools for Conviviality","radical monopoly","commons","technofeudalism","crisis preparedness","Israel","Iran","Saudi Arabia"]+[g[1][i] for g in GLOSS[:2] for i in range(7)])

doc=f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Convivial crisis windows</title>
<meta name="description" content="Ivan Illich's conviviality applied to crisis preparation: which crises open windows for convivial, rights-protecting institutions, who holds common assets after technofeudalism, and country pages for Israel, Iran and Saudi Arabia.">
<meta name="keywords" content="{html.escape(kw)}">
<meta name="generator" content="Claude (Anthropic)">
<meta property="og:title" content="Convivial crisis windows">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="es_ES"><meta property="og:locale:alternate" content="fr_FR"><meta property="og:locale:alternate" content="ru_RU"><meta property="og:locale:alternate" content="zh_CN"><meta property="og:locale:alternate" content="ja_JP"><meta property="og:locale:alternate" content="ar_AR"><meta property="og:locale:alternate" content="he_IL">
<style>
:root{{--ink:#2b2b29;--muted:#6b6a65;--line:#dcd9d0;--bg:#faf9f6}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:system-ui,-apple-system,"Segoe UI","Noto Sans","Noto Sans SC","Noto Sans JP","Noto Sans Arabic","Noto Sans Hebrew",sans-serif;color:var(--ink);background:var(--bg);line-height:1.45}}
header{{padding:28px 20px 8px;max-width:1200px;margin:0 auto}}
h1{{font-size:clamp(28px,5vw,44px);margin:0 0 8px}}
h2{{font-size:clamp(22px,3.5vw,30px);margin:0 0 8px}}
main{{max-width:1200px;margin:0 auto;padding:0 20px 40px}}
nav.toc{{display:flex;flex-wrap:wrap;gap:6px 14px;margin:12px 0;font-size:15px}}
nav.toc a,ol a{{color:#1f5f8b}} nav.toc a.cur{{font-weight:650;text-decoration:none}}
.langbar{{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 18px}}
.langbar button{{border:1px solid var(--line);background:#fff;border-radius:999px;padding:4px 12px;font:inherit;font-size:14px;cursor:pointer}}
.langbar button.on{{background:var(--ink);color:#fff;border-color:var(--ink)}}
ul.tags{{list-style:none;padding:0;margin:0 0 14px;display:flex;flex-wrap:wrap;gap:6px}}
ul.tags li{{background:#fff;border:1px solid var(--line);border-radius:6px;padding:3px 9px;font-size:14px}}
.code{{font:600 11px ui-monospace,monospace;color:var(--muted);text-transform:uppercase;margin-inline-end:4px}}
body.filter [data-lang]{{display:none}} body.filter [data-lang].show{{display:revert}}
.page{{padding:26px 0;border-top:1px solid var(--line)}}
.frame{{position:relative;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:10px}}
.board{{position:absolute;left:0;top:0;transform-origin:0 0}}
.arrows{{position:absolute;left:0;top:0}}
.shape{{position:absolute;display:flex;align-items:center;padding:10px 14px;border-radius:12px;line-height:1.3;color:var(--ink)}}
.shape.hollow{{background:transparent}}
.t{{position:absolute;line-height:1.35}}
.t.big{{font-weight:650;line-height:1.15}}
.t ul,.shape ul{{margin:4px 0;padding-left:20px}}
.open{{font-size:14px;margin:8px 0 0}}
.legend{{display:flex;flex-wrap:wrap;gap:14px;font-size:14px;color:var(--muted);margin:6px 0 0}}
.legend i{{display:inline-block;width:16px;height:12px;border-radius:3px;vertical-align:-1px;margin-inline-end:5px}}
table{{border-collapse:collapse;width:100%;font-size:14px;background:#fff}}
.tablewrap{{overflow-x:auto;border:1px solid var(--line);border-radius:10px}}
th,td{{min-width:140px;border-bottom:1px solid var(--line);padding:7px 10px;text-align:start;vertical-align:top}}
th{{background:#f2f0ea;font-weight:600}}
ol{{padding-inline-start:22px}} ol li{{margin:4px 0}}
footer{{max-width:1200px;margin:0 auto;padding:20px 20px 40px;color:var(--muted);font-size:13px;border-top:1px solid var(--line)}}
.page{{display:none}} .page.active{{display:block}}
.lede{{max-width:820px;color:#45443f}}
.fnref{{font-size:11px;vertical-align:super;text-decoration:none;margin-inline-start:1px}}
.fn{{padding-inline-start:18px}} .fn code{{font-size:12px}}
details.tr{{margin-top:14px;font-size:13px;color:var(--muted)}} details.tr summary{{cursor:pointer}} details.tr ul.tags{{margin-top:8px}}
.back{{display:inline-block;margin:0 0 10px;font-size:15px;color:#1f5f8b;text-decoration:none}}
.hint{{margin:0 0 10px;font-size:14px;color:var(--muted)}}
.pager{{display:flex;justify-content:space-between;gap:12px;margin:12px 0 0;font-size:15px}} .pager a{{color:#1f5f8b;text-decoration:none}}
a.hit{{position:absolute;border-radius:12px;outline:2px solid transparent;transition:outline-color .15s,background .15s}} a.hit:hover,a.hit:focus{{outline-color:#1f5f8b;background:rgba(31,95,139,.06)}}
.hub .chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}}
.chip{{display:inline-block;padding:7px 14px;border-radius:999px;background:#1f5f8b;color:#fff !important;text-decoration:none;font-size:15px}} .chip:hover{{background:#174a6d}}
.board a{{color:#1f5f8b}}
.aibanner{{display:block;margin:0 0 12px;padding:12px 16px;border-radius:10px;background:#1f5f8b;color:#fff;text-decoration:none;font-size:16px}} .aibanner:hover{{background:#174a6d}}
#ai h3{{font-size:20px;margin:26px 0 10px}}
blockquote{{margin:0;padding:0}} blockquote p{{margin:0}} blockquote footer{{border:0;padding:0;max-width:none;margin:6px 0 0}}
blockquote.pull{{margin:18px 0;padding:14px 18px;border-inline-start:4px solid #1f5f8b;background:#fff;border-radius:0 8px 8px 0;font-size:19px}} blockquote.pull footer{{font-size:14px;color:var(--muted);margin-top:6px}}
ol.req{{counter-reset:r;list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}
ol.req li{{counter-increment:r;background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px 12px 52px;position:relative;font-size:15px}}
ol.req li::before{{content:counter(r);position:absolute;left:14px;top:12px;width:26px;height:26px;border-radius:50%;background:#1f5f8b;color:#fff;font-weight:650;display:flex;align-items:center;justify-content:center;font-size:14px}}
ol.req li:nth-child(4){{border:2px solid #1f5f8b}}
.poles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}}
.pole{{border-radius:10px;padding:12px 14px;font-size:15px}} .pole h4{{margin:0 0 6px;font-size:16px}} .pole p{{margin:0}}
.pole.bad{{background:#F7D3A6}} .pole.mid{{background:#fff;border:2px solid #3a3a38}} .pole.good{{background:#CFE8C6}}
table.test th[scope=row]{{background:#f7f6f2}}
.note{{font-size:14px;color:var(--muted);margin-top:16px}}
.terms{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px}}
.term{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px}}
.term h3{{margin:0 0 6px;font-size:19px}} .term .def{{margin:0 0 10px;font-size:15px}}
.term blockquote{{border-inline-start:3px solid #1f5f8b;padding:2px 0 2px 12px;margin:0 0 12px;font-size:16px}} .term blockquote footer{{font-size:13px;color:var(--muted);margin-top:4px}}
.term ul.tags{{margin:0}} .term ul.tags li{{font-size:13px;padding:2px 7px}}
nav.toc{{font-size:14px;flex-wrap:nowrap;overflow-x:auto;white-space:nowrap;padding-bottom:4px;scrollbar-width:thin}}
</style>
</head>
<body>
<header>
<h1>{html.escape(T["title"][0])}</h1>
<p class="lede">Ivan Illich's idea of conviviality applied to crises: which crises open a window for convivial, rights-protecting institutions, what must be built before the crisis, and who holds the gains afterwards. Prepared with Claude<a href="#fn1" class="fnref" id="r1">1</a>, December 2026.</p>
<div class="legend"><span><i style="background:#CFE8C6"></i>Gains held</span><span><i style="background:#F7D3A6"></i>Gains faded</span><span><i style="border:2px solid #3a3a38"></i>Unknown, guess or proposal</span><span><i style="background:#ECEAE4"></i>Fact</span></div>
<nav class="toc" aria-label="Pages">{nav}<a href="#glossary">Glossary</a><a href="#references">References</a></nav>
</header>
<main>
{"".join(sections)}
{ai_section()}
<section id="glossary" class="page"><h2>Glossary · Glosario · Glossaire · Глоссарий · 术语表 · 用語集 · مسرد · מילון מונחים</h2>
<div class="langbar" role="group" aria-label="Show glossary in">{langbtns}</div>
<p>Each term with a plain definition, a short passage from Illich or another theorist, and its name in seven more languages. \u2605 marks an equivalent used in a published translation; the others are working translations to be checked by a native speaker before citation.</p>
<div class="terms">{gl_cards}</div>{pager("glossary")}</section>
<section id="references" class="page"><h2>References · Referencias · Références · Источники · 参考文献 · 参考文献 · المراجع · מקורות</h2>
<p>Figures are dated; wars, currencies and budgets in these pages change monthly. Each entry carries the language of the source.</p>
{refs}{pager("references")}</section>
</main>
<footer><details class="tr"><summary>Title in other languages</summary>{tags("title")}</details>
<p>Hollow boxes are proposals or unknowns, not findings.</p>
<ol class="fn"><li id="fn1">These pages, the glossary\u2019s working translations and the companion CLAUDE.md were drafted by <strong>Claude Opus 5.5</strong> (model ID <code>claude-opus-5-5</code>), a large language model made by Anthropic, working with the author. The model\u2019s built-in knowledge ends in June 2026; everything later comes from web searches run 10\u201314 December 2026, listed under References. Claude can make mistakes, so check figures against the sources. It is also a centrally run model of the kind CLAUDE.md asks readers to scrutinize. <a href="#r1" aria-label="Back to text">\u21a9</a></li></ol></footer>
<script>
function fit(){{document.querySelectorAll('.frame').forEach(function(f){{var W=+f.dataset.w,H=+f.dataset.h,s=Math.min(1,f.clientWidth/W);var b=f.firstElementChild;b.style.transform='scale('+s+')';f.style.height=(H*s)+'px';}});}}
function route(){{var id=(location.hash||'#p1').slice(1);var t=document.getElementById(id);if(!t||!t.classList.contains('page')){{var cur=document.querySelector('.page.active');if(cur){{if(t)t.scrollIntoView();return;}}t=document.getElementById('p1');}}
 document.querySelectorAll('.page').forEach(function(s){{s.classList.toggle('active',s===t)}});
 document.querySelectorAll('nav.toc a').forEach(function(a){{a.classList.toggle('cur',a.getAttribute('href')==='#'+t.id)}});
 fit(); if(location.hash && location.hash!=='#fn1' && location.hash!=='#r1') window.scrollTo(0,0);}}
window.addEventListener('hashchange',route);window.addEventListener('resize',fit);window.addEventListener('load',route);route();
document.querySelectorAll('.langbar button').forEach(function(b){{b.addEventListener('click',function(){{
 document.querySelectorAll('.langbar button').forEach(function(x){{x.classList.toggle('on',x===b)}});
 var l=b.dataset.show;document.body.classList.toggle('filter',l!=='all');
 document.querySelectorAll('[data-lang]').forEach(function(e){{e.classList.toggle('show',l==='all'||e.dataset.lang===l||e.dataset.lang==='en')}});
}})}});
</script>
</body>
</html>'''
open(out,"w").write(doc)
print(len(doc))
