"""Build suite/whiteboard-suite.html (v2.1) from suite/whiteboard-suite-v2.0.html.

Replaces Board 4 and its readiness-matrix script, adds three glossary terms, and relabels the
"Peer-Reviewed" / "3-PhD Audit" wording as a three-lens review.

    python3 suite/build_v2_1.py suite/whiteboard-suite-v2.0.html suite/whiteboard-suite.html
"""
import html
import re
import sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC, encoding="utf-8").read()

def src(label, url):
    return f'<a href="{url}" target="_blank" rel="noopener" class="underline decoration-dotted hover:text-slate-900">{label}</a>'

S = {
    "usmca": src("CUSMA text, Art. 19.4", "https://www.international.gc.ca/trade-commerce/trade-agreements-accords-commerciaux/agr-acc/cusma-aceum/text-texte/19.aspx?lang=eng"),
    "cincy": src("WVXU, Sept 2025", "https://www.wvxu.org/local-news/2025-09-16/cincinnati-southern-railway-trust-1-8-billion"),
    "cincy_city": src("City of Cincinnati", "https://cincinnati-oh.gov/cityofcincinnati/display-objects/banners/cincy-on-track-critical-infrastructure-plan"),
    "citizens": src("Citizens Energy history", "https://info.citizensenergygroup.com/company/history"),
    "qro": src("Context (Thomson Reuters Fdn)", "https://www.context.news/ai/data-centres-lured-to-mexico-can-avoid-environmental-reporting"),
    "lou": src("Spectrum News, Jul 2026", "https://spectrumnews1.com/ky/louisville/news/2026/07/28/planning-commission-meeting-on-proposed-data-center-regulations"),
    "nash": src("APCO", "https://www.apcointl.org/psc/nashville-christmas-bombing-lessons-learned/"),
    "nash2": src("WSMV, Dec 2025", "https://www.wsmv.com/2025/12/20/nashville-911-center-adds-backup-systems-after-2020-christmas-day-bombing-knocked-out-service/?outputType=amp"),
    "ixmaps": src("IXmaps / IETF Journal, 2014", "https://www.internetsociety.org/publications/ietf-journal-november-2014/experts-say-economics-and-politics-hamper-efficient-routing-internet-data"),
    "mx": src("Board 3 (MX)", "#board-3"),
}

# (title, body, status, glossary terms, tag)  status: "solid" (observed / in force) or "dashed" (proposal)
LAYERS = [
    {
        "id": "legal", "title": "TOP · LAYER 3 — LEGAL &amp; TREATY STACK", "pill": "Sovereignty, Rights &amp; Enforcement",
        "border": "border-indigo-200", "bg": "bg-indigo-50/40", "bar": "bg-indigo-600", "pillbg": "bg-indigo-800/70",
        "card": "border-indigo-100", "strong": "text-indigo-950", "cols": "lg:grid-cols-4",
        "cards": [
            ("Objective-Trigger Statutes with Sunsets", "Emergency powers switch on when a published indicator crosses a line (a declared outage, a drought level) and expire on a fixed date, so no one improvises authority mid-crisis.", "dashed", ["Pre-Stack Readiness", "Shock-Doctrine Symmetry"], "New in v2.1"),
            ("Human Path Guarantee", "No right, benefit, appeal or medical decision is reachable only through an automated or AI system, and public services accept cash or offline payment.", "dashed", ["Radical Monopoly", "Offline Resilience Parity"], "New in v2.1"),
            ("Trade-Treaty Carve-Outs", f"In force: USMCA Art. 19.4(2) excludes subsidies and grants from the digital non-discrimination rule, leaving room for public compute and procurement ({S['usmca']}). Proposal: defensive tariff pooling among partners.", "solid", ["Digital Sovereignty", "Regulatory Retaliation"], ""),
            ("Statutory Firewalls on Funds &amp; Surpluses", f"Principal protected by law, earnings restricted to set purposes, no discretionary freezes. In force: Cincinnati's railway trust, where only investment earnings fund repair of existing infrastructure ({S['cincy_city']}).", "solid", ["Cryptographic Separation of Powers", "Sovereign Wealth Fund / Universal Dividend"], ""),
            ("Fiduciary Co-op, Trust &amp; Data-Trust Charters", f"Member or public-trust governance with portability mandates. In force: MIDATA (Swiss health-data co-op, 2015); Indianapolis utilities run as public charitable trusts \u201cfree from partisan political control or private interests\u201d ({S['citizens']}).", "solid", ["Manipulative vs. Convivial Institutions", "Maintenance Commons"], ""),
            ("Interoperability &amp; Right-to-Repair", "Open-API and repair statutes that break platform and dealer software lock-ins. In force: EU Digital Markets Act; FTC\u2013Deere settlement (Board 2).", "solid", ["Disabling Professions", "Digital Serf-Exit Protocol"], ""),
            ("Pre-Adopted Consent Tiers", "Consent tiers explained, adopted and trusted in ordinary time, so nothing that needs consent is decided under crisis cognitive load. (Renamed from \u201cPre-Ratified Emergency Consent\u201d.)", "dashed", ["Shock-Doctrine Symmetry", "Consent Fatigue / Participatory Burnout"], "Revised"),
            ("Watershed &amp; Energy Siting Rules", f"Water and power disclosure, caps and siting zones for hyperscale data centres, adopted before permits are filed. Gap: Querétaro exempts data centres in industrial parks from environmental-impact reports ({S['qro']}). In draft: Louisville Metro rules, 2026 ({S['lou']}).", "dashed", ["Watershed Rent", "Crisis-Window Capture"], "Revised"),
            ("Data-Broker Limits", "Shadow-profile leakage happens outside the vault, so the fix is legal as well as cryptographic: limits on resale, linkage and re-identification by brokers.", "dashed", ["Shadow-Profile Leakage"], "New in v2.1"),
            ("Platform Labor &amp; Algorithmic Due Process", f"Reclassification, deactivation appeals, privacy and severance rights. In force: Mexico's platform-worker reform, effective June 2025 ({S['mx']}).", "solid", ["Algorithmic Management / Governmentality"], ""),
        ],
    },
    {
        "id": "procedural", "title": "LAYER 2 — PROCEDURAL &amp; INSTITUTIONAL STACK", "pill": "HHS Audit · People, Retention &amp; O&amp;M",
        "border": "border-violet-200", "bg": "bg-violet-50/40", "bar": "bg-violet-600", "pillbg": "bg-violet-800/70",
        "card": "border-violet-100", "strong": "text-violet-950", "cols": "lg:grid-cols-3",
        "cards": [
            ("Dedicated Recurring O&amp;M Revenue", f"Fees, levies or endowment earnings for lifecycle upkeep, avoiding the Cochabamba fade. Model: Cincinnati's railway trust approved $58 million for the city's next year of infrastructure work ({S['cincy']}).", "solid", ["Operations & Maintenance (O&M) Deficit", "Maintenance Commons"], "Revised"),
            ("Tiered / Opt-Out Consent Architecture", "Preventing micro-consent fatigue and demographic skew in health co-ops.", "dashed", ["Consent Fatigue / Participatory Burnout"], ""),
            ("Compensated Rotating Citizen Juries", "Paid sortition oversight replacing unpaid volunteer burnout.", "dashed", ["Maintenance Commons"], ""),
            ("Utility-Tied Retention Loops", "Dividend rebates or care perks tied to a service members use every month, sustaining post-crisis participation.", "dashed", ["Maintenance Commons"], ""),
            ("Trained Local Cadre", "People trained before the shock: community health workers, repair technicians, microgrid operators. Iran's behvarz community health workers have delivered rural primary care since the 1980s; Casa Pueblo ran its solar systems for 18 years before Hurricane Maria (Board 1).", "solid", ["Vernacular Domain", "Learning Webs"], "New in v2.1"),
            ("Consent-Based Registries", "Who depends on powered medical devices, which pharmacies hold stock, where volunteers are: built with consent and privacy limits before the crisis.", "dashed", ["Pre-Stack Readiness", "Shadow-Profile Leakage"], "New in v2.1"),
            ("Failover, Procurement &amp; Comms Drills", f"Annual drills of switches to open stacks and backup communications. Lesson: the Dec 2020 Nashville bombing of an AT&amp;T facility disrupted 911 service across a multistate region ({S['nash']}); Metro Nashville 911 has since added backups ({S['nash2']}).", "solid", ["Pre-Stack Readiness"], "Revised"),
            ("Peacetime Compacts &amp; Rail Coalitions", "Mutual-aid compacts between cities; plurilateral payment links on published standards, where each member runs its own rail rather than routing through one country's system.", "dashed", ["Plurilateral Interoperability Link", "Weaponized Interdependence / Geo-Economic Chokepoint"], "Revised"),
            ("Agentic-Tool Drill Rule", "AI or agentic tools used during a window must be approved and drilled beforehand, with the human and offline path running alongside. Nothing new is introduced mid-crisis.", "dashed", ["Shock-Doctrine Symmetry", "Radical Monopoly"], "New in v2.1"),
        ],
    },
    {
        "id": "technical", "title": "LAYER 1 — TECHNICAL &amp; CRYPTOGRAPHIC STACK", "pill": "Cybersecurity Audit · Security by Design",
        "border": "border-cyan-200", "bg": "bg-cyan-50/40", "bar": "bg-cyan-700", "pillbg": "bg-cyan-900/70",
        "card": "border-cyan-100", "strong": "text-cyan-950", "cols": "lg:grid-cols-4",
        "cards": [
            ("Privacy-Preserving Analytics", "Zero-knowledge proofs and differential privacy limit what leaves the vault. They cannot stop leakage from outside telemetry, so pair them with data-broker limits (Layer 3).", "dashed", ["Shadow-Profile Leakage"], "Revised"),
            ("Offline Tokens &amp; Cash Parity", "Supporting unhoused, elderly and grid-down transactions at equal standing, without exclusion.", "dashed", ["Offline Resilience Parity"], ""),
            ("Multi-Party Custody &amp; Deterministic Code", "Auditable disbursement that no single official, vendor or operator can redirect alone.", "dashed", ["Cryptographic Separation of Powers"], ""),
            ("Signed Commands &amp; Bus Isolation", "Signed, logged safety-critical commands let repair stay open without opening the control bus. Weigh manufacturer security objections on their evidence.", "dashed", ["Diagnostic Attack Surface", "Disabling Professions"], "Revised"),
            ("Shared Patching &amp; Provenance Registries", "Municipal CERT consortia defending open AI weights against poisoning.", "dashed", ["Diagnostic Attack Surface"], ""),
            ("Federated, Non-Custodial Protocols", "No central point whose failure, DDoS or surveillance takes everyone down.", "dashed", ["Weaponized Interdependence / Geo-Economic Chokepoint"], ""),
            ("Portability Bundle", "Data, identity and payment links exportable on published standards, so people and cities can leave a provider without losing their livelihood.", "dashed", ["Digital Serf-Exit Protocol"], "New in v2.1"),
            ("Override &amp; Provenance Logs for AI", "Every AI-assisted decision records the model, version and inputs, and names the person who can reverse it.", "dashed", ["Human Path Guarantee"], "New in v2.1"),
        ],
    },
    {
        "id": "physical", "title": "FOUNDATION — PHYSICAL &amp; CIVIL INFRASTRUCTURE LAYER", "pill": "Civil Eng. Audit · Hardware &amp; Ecology",
        "border": "border-emerald-300", "bg": "bg-emerald-50/40", "bar": "bg-emerald-700", "pillbg": "bg-emerald-900/70",
        "card": "border-emerald-100", "strong": "text-emerald-950", "cols": "lg:grid-cols-3",
        "cards": [
            ("Islandable Microgrids &amp; Storage", "Keeping rails, clinics and nodes live during grid failure. In operation: Adjuntas microgrids run by ACESA (Board 1).", "solid", ["Offline Resilience Parity", "Vernacular Domain"], ""),
            ("Diverse Fiber &amp; Domestic IXPs", f"Ending boomerang routing and single-cable exposure. IXmaps researchers estimated about 25% of Canadian domestic traffic crossed the US ({S['ixmaps']}); re-measure before citing.", "dashed", ["Boomerang Routing", "Digital Sovereignty"], "Revised"),
            ("Water Disclosure &amp; Closed-Loop Cooling", "Metered, published water and power use where drought and data-centre growth coincide. Whether data centres drive local shortages is contested; the disclosure gap is not.", "dashed", ["Watershed Rent"], "Revised"),
            ("Edge-Caching &amp; Hardware Redundancy", "Local resilience for rural health clinics and payment continuity.", "dashed", ["Offline Resilience Parity"], ""),
            ("Diverse Emergency-Comms Paths", f"Generators, batteries and copper or radio fallbacks protected from the hazard itself. In Nashville, backup power failed after firefighting water froze ({S['nash']}).", "dashed", ["Pre-Stack Readiness"], "New in v2.1"),
            ("Physical Records &amp; Stock", "Paper records, offline copies and stock positioned where they will be needed when screens go dark.", "dashed", ["Offline Resilience Parity"], "New in v2.1"),
        ],
    },
]

def card(c, layer):
    title, body, status, terms, tag = c
    box = "card-dashed rounded-xl p-3" if status == "dashed" else f"bg-white rounded-xl p-3 border {layer['card']} shadow-xs"
    status_label = ("<span class=\"text-[10px] font-semibold text-slate-500\">Proposal</span>" if status == "dashed"
                    else "<span class=\"text-[10px] font-semibold text-slate-700\">In force / observed</span>")
    tag_html = f'<span class="ml-auto text-[10px] font-bold px-1.5 py-0.5 rounded bg-amber-100 text-amber-900 border border-amber-200">{tag}</span>' if tag else ""
    chips = "".join(f'<span class="px-1.5 py-0.5 rounded bg-slate-100 text-slate-600 text-[10px] font-medium">{html.escape(t)}</span>' for t in terms)
    return (f'<div class="{box} flex flex-col gap-1.5">'
            f'<div class="flex items-center gap-1.5">{status_label}{tag_html}</div>'
            f'<strong class="{layer["strong"]} block">{title}</strong>'
            f'<p class="text-slate-700 leading-relaxed">{body}</p>'
            f'<div class="flex flex-wrap gap-1 pt-1 mt-auto">{chips}</div></div>')

def layer_html(L):
    cards = "\n              ".join(card(c, L) for c in L["cards"])
    return f'''
          <div class="rounded-2xl border-2 {L["border"]} {L["bg"]} overflow-hidden">
            <div class="{L["bar"]} text-white px-5 py-2.5 flex flex-wrap items-center justify-between gap-2">
              <h3 class="text-sm font-bold tracking-wide">{L["title"]}</h3>
              <span class="text-[11px] {L["pillbg"]} px-2 py-0.5 rounded font-medium">{L["pill"]}</span>
            </div>
            <div class="p-4 grid grid-cols-1 sm:grid-cols-2 {L["cols"]} gap-3 text-xs">
              {cards}
            </div>
          </div>'''

CHANGES = [
    ("Readiness now means tested.", "The matrix uses five levels (Unknown, Absent, Drafted, Adopted, Tested). v2.0's \u201cPre-Built\u201d became Adopted and \u201cPartial\u201d became Drafted; no cell is marked Tested because no drill report was cited."),
    ("Every card says whether it is in force or a proposal.", "v2.0 drew every card solid, against the suite's own legend. Proposals are now dashed, and in-force cards name an example and a source."),
    ("Seven missing pre-stack items added.", "Objective-trigger statutes with sunsets, a human path guarantee, data-broker limits, a trained local cadre, consent-based registries, an agentic-tool drill rule, diverse emergency-comms paths (plus portability, override logs and physical stock)."),
    ("Querétaro claim corrected.", "\u201cPreventing Querétaro-style aquifer depletion\u201d implied data centres caused the depletion, which local officials and firms dispute. The board now cites the documented gap: data centres in industrial parks are exempt from environmental-impact reports."),
    ("Cryptography no longer oversold.", "Zero-knowledge proofs and differential privacy protect data inside the vault; shadow-profile leakage happens outside it. A legal card (data-broker limits) now carries that load."),
    ("Repair framed on evidence.", "\u201cPreventing ransomware on open right-to-repair\u201d implied repair causes ransomware. Signed commands are now presented as what lets repair stay open safely."),
    ("Real municipal models added.", "Cincinnati's railway trust (statutory firewall and recurring O&amp;M) and Indianapolis's public-charitable-trust utilities (fiduciary charter), each sourced."),
    ("Review labels made accurate.", "\u201cPeer-Reviewed\u201d and \u201c3-PhD Audit\u201d are now \u201cthree-lens review\u201d: the suite was checked through cybersecurity, health and human services, and civil engineering lenses, not by named external reviewers."),
    ("Checked and kept.", "USMCA Art. 19.4(2) does exclude subsidies and grants; the US declined to renew USMCA on 1 July 2026, triggering annual reviews. The boomerang-routing figure is dated (2014\u201315 IXmaps research) and is now labelled as such."),
]

changes_html = "\n".join(f'<li><strong class="text-slate-900">{a}</strong> {b}</li>' for a, b in CHANGES)

BOARD4 = f'''      <!-- BOARD 4: PRE-STACK REQUIREMENTS (REVISED v2.1)                     -->
      <!-- =================================================================== -->
      <section id="board-4" class="board-section hidden bg-white border border-slate-200 rounded-2xl shadow-sm p-5 sm:p-7">
        <div class="pb-5 border-b border-slate-200">
          <span class="inline-block px-2 py-0.5 rounded text-[11px] font-bold bg-slate-900 text-white mb-2">BOARD 4 · REVISED v2.1</span>
          <h2 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight">4 · Pre-Stack Requirements (Legal · Procedural · Technical · Physical)</h2>
          <p class="text-sm text-slate-600 mt-1 max-w-4xl">
            A crisis does not create capacity; it moves authority to whatever is ready. Read the stack bottom-up: <strong>Physical Foundation &rarr; Technical &rarr; Procedural &rarr; Legal &amp; Treaty</strong>. Each layer is only as strong as the one beneath it: a legal right to offline payment fails without offline tokens, and offline tokens fail without islandable power.
          </p>
          <div class="mt-3 flex flex-wrap items-center gap-2 text-[11px]">
            <span class="px-2 py-0.5 rounded-md bg-white border border-slate-300 text-slate-800 font-medium">Solid card = in force or observed, with an example</span>
            <span class="px-2 py-0.5 rounded-md card-dashed text-slate-700 font-medium">Dashed card = proposal</span>
            <span class="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 font-medium">Grey chips = Board 5 glossary terms</span>
          </div>
        </div>

        <div class="mt-6 space-y-4">{"".join(layer_html(L) for L in LAYERS)}
        </div>

        <!-- Readiness Matrix (revised scale) -->
        <div class="mt-8 pt-6 border-t border-slate-200">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-3">
            <div>
              <h3 class="text-base font-bold text-slate-900">Illustrative Pre-Stack Readiness Matrix</h3>
              <p class="text-xs text-slate-600 max-w-3xl"><em>Assessor's judgment, not a finding.</em> Levels: Absent &rarr; Drafted (on paper) &rarr; Adopted (in force, funded or signed) &rarr; Tested (exercised in a drill or real event, with a report). Click a cell to stress-test; any real change should cite evidence.</p>
            </div>
            <div class="flex flex-wrap items-center gap-2 text-xs font-bold">
              <span class="px-2.5 py-1 rounded-lg bg-emerald-100 text-emerald-900 border border-emerald-400">Tested: <span id="countTested">0</span></span>
              <span class="px-2.5 py-1 rounded-lg bg-emerald-50 text-emerald-800 border border-emerald-300">Adopted: <span id="countAdopted">0</span></span>
              <span class="px-2.5 py-1 rounded-lg bg-amber-50 text-amber-800 border border-amber-300">Drafted: <span id="countDrafted">0</span></span>
              <span class="px-2.5 py-1 rounded-lg bg-rose-50 text-rose-800 border border-rose-300">Absent: <span id="countAbsent">0</span></span>
              <span class="px-2.5 py-1 rounded-lg bg-slate-100 text-slate-700 border border-slate-300">Unknown: <span id="countUnknown">0</span></span>
            </div>
          </div>

          <div class="board-scroll overflow-x-auto rounded-xl border border-slate-200">
            <table class="w-full min-w-[720px] text-left text-xs">
              <thead class="bg-slate-100 text-slate-700 uppercase tracking-wider">
                <tr>
                  <th class="px-4 py-3 font-bold">Mechanism (Board 2)</th>
                  <th class="px-4 py-3 font-bold text-center">Legal</th>
                  <th class="px-4 py-3 font-bold text-center">Procedural</th>
                  <th class="px-4 py-3 font-bold text-center">Technical</th>
                  <th class="px-4 py-3 font-bold text-center">Physical</th>
                </tr>
              </thead>
              <tbody id="readinessMatrixBody" class="divide-y divide-slate-200 bg-white"></tbody>
            </table>
          </div>
          <p class="text-[11px] text-slate-500 mt-2">No cell is marked Tested because no drill or event report has been cited. To score a real programme, use the 26-indicator scorecard in the <a class="underline" href="https://github.com/specialtyconsultants/convivial-crisis-windows" target="_blank" rel="noopener">ccw SDK</a> (<code>ccw assess</code>).</p>
        </div>

        <!-- Revision notes -->
        <details class="mt-6 rounded-xl border border-amber-200 bg-amber-50/60 p-4 text-xs text-slate-700">
          <summary class="cursor-pointer font-bold text-amber-900 uppercase tracking-wider text-[11px]">What changed in v2.1 and why</summary>
          <ul class="mt-3 space-y-2 leading-relaxed list-disc pl-5">
            {changes_html}
          </ul>
        </details>
      </section>
'''

# ---- replace Board 4 section --------------------------------------------------------------------
start = s.index("      <!-- BOARD 4: PRE-STACK REQUIREMENTS")
end = s.index("</section>", s.index('<section id="board-4"')) + len("</section>\n")
s = s[:start] + BOARD4 + s[end:]

# ---- replace matrix data ------------------------------------------------------------------------
m_start = s.index("    const matrixMechanisms = [")
m_end = s.index("];", m_start) + 2
MATRIX = '''    const matrixMechanisms = [
      { name: "Health Data Co-op (MIDATA)", basis: "Swiss co-op in force since 2015; consent tiers and O&M not assessed here.", states: ["adopted", "drafted", "drafted", "unknown"] },
      { name: "Public AI Utility (Apertus)", basis: "Open model released; no islandable power or refresh budget identified.", states: ["drafted", "drafted", "adopted", "absent"] },
      { name: "Collective Licensing ($1.5B)", basis: "Settlement precedent, not a standing registry or distribution body.", states: ["drafted", "absent", "drafted", "unknown"] },
      { name: "Interoperability Rules (DMA)", basis: "EU law in force; enforcement capacity varies by member state.", states: ["adopted", "drafted", "drafted", "unknown"] },
      { name: "Right to Repair (FTC\u2013Deere)", basis: "Settlement in force; signed-command standards not yet specified.", states: ["adopted", "drafted", "absent", "adopted"] },
      { name: "Sovereign AI Fund (proposal)", basis: "Proposal only; nothing adopted in any layer.", states: ["absent", "absent", "absent", "unknown"] },
      { name: "Public Payment Rails (Pix)", basis: "Central-bank rail in force; offline mode and islandable settlement not confirmed.", states: ["adopted", "adopted", "drafted", "drafted"] }
    ];'''
s = s[:m_start] + MATRIX + s[m_end:]

# ---- replace matrix states + renderer ------------------------------------------------------------
r_start = s.index("    const stateMeta = {")
r_end = s.index("    let activeGlossaryCat")
RENDER = '''    const stateMeta = {
      tested: { label: "Tested", cls: "bg-emerald-200 text-emerald-950 border-emerald-500" },
      adopted: { label: "Adopted", cls: "bg-emerald-50 text-emerald-900 border-emerald-300" },
      drafted: { label: "Drafted", cls: "bg-amber-100 text-amber-900 border-amber-300" },
      absent: { label: "Absent", cls: "bg-rose-100 text-rose-900 border-rose-300" },
      unknown: { label: "Unknown", cls: "bg-slate-100 text-slate-700 border-slate-300" }
    };
    const stateOrder = ["unknown", "absent", "drafted", "adopted", "tested"];
    const countIds = { tested: "countTested", adopted: "countAdopted", drafted: "countDrafted", absent: "countAbsent", unknown: "countUnknown" };

    function renderReadinessMatrix() {
      const tbody = document.getElementById("readinessMatrixBody");
      const counts = { tested: 0, adopted: 0, drafted: 0, absent: 0, unknown: 0 };

      tbody.innerHTML = matrixMechanisms.map((row, rIdx) => {
        const cells = row.states.map((st, cIdx) => {
          counts[st]++;
          const m = stateMeta[st];
          return `
            <td class="px-3 py-2.5 text-center">
              <button data-r="${rIdx}" data-c="${cIdx}" aria-label="${row.name}: ${m.label}. Click to change." class="matrix-cell w-full max-w-[120px] px-2.5 py-1.5 rounded-lg border text-[11px] font-bold transition hover:opacity-85 ${m.cls}">
                ${m.label}
              </button>
            </td>`;
        }).join("");
        return `
          <tr class="hover:bg-slate-50">
            <td class="px-4 py-2.5">
              <div class="font-semibold text-slate-900">${row.name}</div>
              <div class="text-[10.5px] text-slate-500 leading-snug mt-0.5">${row.basis}</div>
            </td>
            ${cells}
          </tr>`;
      }).join("");

      Object.keys(counts).forEach(k => { document.getElementById(countIds[k]).textContent = counts[k]; });

      tbody.querySelectorAll(".matrix-cell").forEach(btn => {
        btn.addEventListener("click", () => {
          const r = Number(btn.dataset.r);
          const c = Number(btn.dataset.c);
          const current = matrixMechanisms[r].states[c];
          matrixMechanisms[r].states[c] = stateOrder[(stateOrder.indexOf(current) + 1) % stateOrder.length];
          renderReadinessMatrix();
        });
      });
    }

'''
s = s[:r_start] + RENDER + s[r_end:]

# ---- glossary additions (Board 4 terms) ----------------------------------------------------------
anchor = '      { term: "Digital Serf-Exit Protocol"'
line_end = s.index("\n", s.index(anchor))
ADD = ''',
      { term: "Human Path Guarantee", cat: "New / Synthesized", origin: "New / Framework Term, after Illich (1973)", def: "Legal rule that no right, benefit, appeal or medical decision is reachable only through an automated or AI system; Illich's recovery of legal procedure applied to automation.", where: "Board 4" },
      { term: "Objective-Trigger Statute", cat: "New / Synthesized", origin: "New / Framework Term", def: "Emergency law that switches on when a published indicator crosses a set line and expires on a fixed date, so authority is not improvised mid-crisis.", where: "Board 4" },
      { term: "Readiness Level (Absent → Tested)", cat: "New / Synthesized", origin: "New / Framework Term", def: "Four-step scale for pre-stack items: absent, drafted, adopted (in force, funded or signed), tested (exercised in a drill or real event, with a report).", where: "Board 4" }'''
s = s[:line_end] + ADD + s[line_end:]
s = s.replace('// NEW / SYNTHESIZED TERMS (11)', '// NEW / SYNTHESIZED TERMS (14)')

# ---- version strings -----------------------------------------------------------------------------
RELABEL = [
    ("v2.0 · Peer-Reviewed Dec 2026", "v2.1 · Three-lens review, Dec 2026 · Board 4 revised"),
    ("3-PhD Audit:</span>", "Three-lens review:</span>"),
    ("Guardrail (Klein + HHS Audit)", "Guardrail (Klein + HHS lens)"),
    ("(Asset Stack &amp; 3-PhD Audit)", "(Asset Stack &amp; Three-Lens Review)"),
    ("Includes toggleable 3-PhD audit overlays (Cybersecurity, HHS, Civil Engineering).",
     "Includes toggleable three-lens review overlays (cybersecurity, health and human services, civil engineering)."),
    ("<!-- 3-PhD Audit Toggle Pills -->", "<!-- Three-lens review toggle pills -->"),
    (">Audit Strip:</span>", ">Review lens:</span>"),
    ("3-PhD Audit Overlay", "Three-Lens Review"),
    ("+ Show 3-PhD architectural hypothesis", "+ Show three-lens hypothesis"),
    ("+ Show 3-PhD structural hypothesis", "+ Show three-lens hypothesis"),
    ("− Hide 3-PhD hypothesis", "− Hide hypothesis"),
    ("HHS Audit · People, Retention &amp; O&amp;M", "HHS lens · People, Retention &amp; O&amp;M"),
    ("Cybersecurity Audit · Security by Design", "Cybersecurity lens · Security by Design"),
    ("Civil Eng. Audit · Hardware &amp; Ecology", "Civil engineering lens · Hardware &amp; Ecology"),
    ("coined or synthesized in this peer-reviewed revision.", "coined or synthesized in this revision."),
    ("Solid cards represent observed / in-force statutes, rulings, and precedents; hollow dashed boxes mark proposals, hypotheses, or pairings to test.",
     "Solid cards represent observed / in-force statutes, rulings, and precedents; hollow dashed boxes mark proposals, hypotheses, or pairings to test. "
     "Three-lens review: each board was checked through cybersecurity, health and human services, and civil engineering lenses; these are review perspectives, not named external reviewers."),
]
for old_txt, new_txt in RELABEL:
    n = s.count(old_txt)
    if n == 0:
        raise SystemExit(f"relabel target not found: {old_txt!r}")
    s = s.replace(old_txt, new_txt)
s = s.replace("v2.0 · Single-file responsive whiteboard suite", "v2.1 · Single-file responsive whiteboard suite")
s = s.replace("<title>Convivial Crisis Windows — Revised Whiteboard Suite (Dec 2026)</title>",
              "<title>Convivial Crisis Windows — Revised Whiteboard Suite v2.1 (Dec 2026)</title>")

open(DST, "w", encoding="utf-8").write(s)
print("ok", len(s))
