# Lab example: a diplomatic window in the Red Sea, Egypt and Ansar Allah-run Yemen

**Length:** 2 hours (a reading version is below). **Participants:** 7 to 12: six ministers, a chair, and optional observers. **Profile:** `foreign_ministry`. **Fits:** after Module 1 of the [three-hour course](../three-hour-course.md), or on its own.

**Question of the lab:** Egypt and the Ansar Allah authorities in Sanaa hold opposing positions on almost everything. Is there anything small and practical in the Red Sea that both could protect, and who would hold it when the window closes?

> **Before you start.**
> - **This is a simulation.** The ministers are fictional composites, not portrayals of any office-holder. The background brief is drawn from news, UN and think-tank reporting to 31 December 2026, read through web-search summaries. Several facts are contested and are flagged.
> - **Recognition.** Egypt recognises the Presidential Leadership Council (PLC) as Yemen's government, not the authorities in Sanaa. The UN does the same.
> - **US designation.** The United States designated Ansar Allah a Foreign Terrorist Organization in March 2025 ([Baker McKenzie](https://sanctionsnews.bakermckenzie.com/us-redesignates-ansarallah-as-a-foreign-terrorist-organization)). A classroom simulation is not engagement, but real-world contact raises legal questions that need advice.
> - **Not a channel, not an endorsement.** This lab is not a channel between any parties, and nothing in it endorses either side.

## Learning outcomes

By the end, participants can:

1. Separate each party's **stated position** from the **interest underneath** it, for six ministers with opposing views, including views opposed inside the same delegation.
2. Map the **gaps**: which can be bridged at this table, which only by parties outside it, and which not at all.
3. Name the **common interests** and say how strong each is.
4. Read the situation as a **crisis window** (before, window, after). Test each proposed instrument for who holds it, whether people can use it without permission, and whether it would capture the window.
5. Use the SDK to check the case file against the evidence rule and to decide which AI uses the exercise may allow.

## Files

| File | What it is | Who sees it |
|---|---|---|
| This handout | Brief, format, schedule, analysis templates | Everyone |
| [role-cards.md](role-cards.md) | Six minister cards, the chair's card and four "outside the room" injects | Each player sees only their own card; the facilitator holds the injects |
| [simulation.md](simulation.md) | A worked example: the session played through by AI, with the full analysis | Everyone, after the live run (or instead of it) |
| [facilitator-notes.md](facilitator-notes.md) | Sensitivities, timing, answer points, the SDK answer key | Facilitator |
| [red_sea_window.json](red_sea_window.json) | The crisis-window case file, sourced and checked by `ccw validate` | Everyone |
| [agent_tasks.json](agent_tasks.json) | Seven proposed AI uses around the session, for `ccw agent-check` | Everyone |

## Background brief (as of 31 December 2026)

**The wider war.**
- US and Israeli strikes on Iran began on 28 February 2026, and the Strait of Hormuz was largely closed. A June interim deal broke down, and fighting at sea resumed in July. In late December talks were stalled and attacks on tankers continued ([CRS](https://www.congress.gov/crs-product/R45281); [CFR](https://www.cfr.org/global-conflict-tracker/conflict/confrontation-between-united-states-and-iran)).
- In Gaza, the October 2025 ceasefire nominally holds, but Israeli strikes continue ([AP, via WDBO](https://www.wdbo.com/news/world/israeli-strike-kills/JKFLX76Y7IYTTKXJDFPD4JVLMU/)).

**Yemen's war restarted.**
- The truce between Saudi Arabia and Ansar Allah collapsed in July 2026. Since then the two sides have traded near-daily strikes ([SBS](https://www.sbs.com.au/news/article/un-chief-antonio-guterres-stepping-down-yemen-houthi-legacy/lf7hauvn0)).
- On 20 July Ansar Allah told shipping companies not to load or unload at Saudi ports ([Al-Monitor](https://www.al-monitor.com/originals/2026/07/houthis-warn-shipping-companies-avoid-saudi-ports-email-shows)).
- From 3 September an Ansar Allah offensive took the coast and islands of the strait:
  - Mokha, on 10 September;
  - Dhubab;
  - Perim Island;
  - the Hanish Islands.

  PLC media claimed Mokha was retaken on 5 October; Ansar Allah denied it ([Critical Threats](https://www.criticalthreats.org/analysis/red-sea-saudi-arabia-houthi-niger-libya-chad-fla-fpl-lna-laaf); [Wikipedia](https://en.wikipedia.org/wiki/2026_Yemen_offensives)).
- On 30 December Ansar Allah's Humanitarian Operations Coordination Center (HOCC) told ships to leave seven Saudi Red Sea ports. The same day, Ansar Allah claimed strikes on Saudi energy sites ([Al Jazeera](https://www.aljazeera.com/news/2026/12/30/yemens-houthis-claim-attacks-on-saudi-energy-sites-warn-red-sea-ports)).
- The Houthi-run health ministry says a Saudi strike on Mokha killed 37 people (same source). The Yemeni government says Ansar Allah fired missiles and drones at a market in Taiz ([AP, via CP24](https://www.cp24.com/news/world/2026/12/28/12-killed-in-airstrike-at-yemeni-market-and-other-mideast-news/)).

**Egypt.**
- **The canal.** It earned US$10.25 bn in 2023. The canal authority expects about US$6.4 bn in 2026, helped by ships diverted from Hormuz ([Ahram Online](https://english.ahram.org.eg/UI/Front/Inner.aspx?NewsContentID=586145)).
- **Its doctrine.** Egypt says only the littoral states should govern Red Sea security ([Türkiye Today](https://www.turkiyetoday.com/region/egypt-says-only-red-sea-coastal-states-can-shape-security-of-the-waterway-3220608)), and in June it urged activation of the 2020 Red Sea council ([Caliber](https://caliber.az/en/post/egypt-urges-fast-tracking-of-red-sea-council-activation)).
- **No direct talks.** In September Cairo reportedly refused Ansar Allah's bid for direct maritime talks, fearing implicit recognition, while leaving room for indirect contact ([The New Arab](https://www.newarab.com/news/exclusive-egypt-rejects-houthi-bid-red-sea-shipping-talks)).
- **Military support for Saudi Arabia.** On 26 October parliament authorised it if Riyadh asks. Sisi said Egypt would defend Saudi territory, not strike Yemen ([Al Jazeera](https://www.aljazeera.com/news/2026/10/26/egyptian-parliament-authorises-military-aid-for-saudi-arabia)).

**Areas under Ansar Allah.**
- **The economy.** Yemen's economy has shrunk for four years. In Houthi-held areas fuel prices rose about 20% in two months, and public salaries go unpaid ([Al Jazeera, Dec 2026](https://aljazeera.com/features/2026/12/28/as-yemens-war-escalates-consumers-cut-spending-and-businesses-suffer)).
- **Banks.** They are split between the Aden and Sanaa central banks ([Al Jazeera, Sep 2026](https://aljazeera.com/economy/2026/9/14/inside-the-houthis-expanding-war-economy-in-yemen)).
- **Humanitarian need.** More than 22 million people need aid ([SBS](https://www.sbs.com.au/news/article/un-chief-antonio-guterres-stepping-down-yemen-houthi-legacy/lf7hauvn0)).
- **UN staff.** About 73 UN staff are detained by Ansar Allah, which accuses them of espionage; the UN rejects the charge ([Security Council Report](https://www.securitycouncilreport.org/monthly-forecast/2026-12/yemen-93.php)).

**What already exists (the pre-stack).**
- **UNVIM.** The UN mechanism cleared ships for 272 port calls at Hodeidah, Ras Isa and Salif in January–September 2026 ([Al Jazeera](https://aljazeera.com/news/2026/11/11/us-embassy-refutes-houthis-yemen-blockade-claims-highlights-siege-on-taiz)).
- **PERSGA.** The 1982 Jeddah Convention's regional body includes Egypt and Yemen and runs a spill plan; its mutual-aid centre is in Hurghada ([PERSGA](https://persga.org/legal-framework/)).
- **The Safer precedent.** In 2023 the UN removed 1.1 million barrels from the decaying FSO Safer under a 2022 memorandum with the Sanaa authorities ([UNDP](https://www.undp.org/arab-states/press-releases/united-nations-completes-removal-oil-decaying-tanker-red-sea)).
- **The 2022 truce flights.** Egypt received the first Sanaa–Cairo flight on 1 June 2022 ([UN envoy's office](https://osesgy.unmissions.org/en/node/15891)).
- **Oman's channel.** Ansar Allah reportedly sent Riyadh a seven-point ceasefire proposal through Oman on 29 November, unconfirmed by either government ([The Levant Files](https://www.thelevantfiles.org/2026/11/houthis-reveal-seven-point-peace.html)).

The [case file](red_sea_window.json) holds the same material in the project's board format.

## The format

Egypt will not hold direct talks, so the session is **indirect**. It is a proximity session in Muscat, under a neutral chair:

- **Without prejudice.** Participation implies no recognition. Delegations are named by city.
- **Chatham House rule.**
- **Nothing is agreed until everything is agreed.**

Ask participants to notice that the format is itself the first negotiated outcome.

## Schedule

| Time | Block | What happens |
|---|---|---|
| 0:00–0:15 | Brief | Read the brief and the format. Hand out role cards |
| 0:15–0:35 | Delegations prepare | Each delegation meets alone. The three ministers disagree, as their cards say; agree a line to open with |
| 0:35–0:50 | **Round 1: positions** | Each minister speaks once, for up to two minutes, through the chair |
| 0:50–1:05 | **Round 2: interests** | The chair asks each minister: what would change at home if you got what you ask for? Inject 1 at about 0:55 |
| 1:05–1:20 | **Round 3: instruments** | The chair tables instruments (below). Injects 2–4 at about 1:05, 1:10 and 1:15 |
| 1:20–1:25 | **Round 4: what the room can carry** | The chair reads a non-paper: ripe, conditional (on whom), not ripe |
| 1:25–1:45 | Analysis | In mixed groups (one person from each side), fill in the four tables below |
| 1:45–1:55 | Compare and check | Compare with the [worked example](simulation.md); run the SDK checks |
| 1:55–2:00 | Close | Who holds the gains? |

**Instruments the chair may table in Round 3.** The chair may add others, or let ministers propose them.

1. An incident relay that issues no clearances.
2. Spill readiness through PERSGA.
3. Civilian treatment of UN-cleared cargo and port equipment.
4. Medical and student flights, Sanaa to Cairo.
5. Safe return of fishers and seafarers through the ICRC.
6. A line between duty officers.

## Analysis templates

**1. Positions and interests**, one row per minister:

| Minister | Stated position | Interest underneath | Red line | Could offer |
|---|---|---|---|---|

**2. Gaps:**

| Gap | Cairo | Sanaa | Bridgeable here? | Who could bridge it |
|---|---|---|---|---|

Include the gap that neither side can deliver what the other most needs.

**3. Common interests:**

| Common interest | Cairo's reason | Sanaa's reason | Strength (strong / medium / thin) |
|---|---|---|---|

Mark "thin" where the same words mean different things to each side.

**4. The convivial test**, for each instrument:

| Instrument | Holder | Optional for the people who use it? | Recognition risk | Capture or monopoly risk | Human roles it creates | Ripe / conditional / refuse |
|---|---|---|---|---|---|---|

Then list **what to refuse**: any instrument that would turn the strait into a gate someone controls, or change a party's position under armed pressure.

## SDK steps

Run these from the repository root:

```bash
ccw plan --profile foreign_ministry
```

```bash
ccw glossary "Crisis-Window Capture"
```

```bash
ccw validate curriculum/lab-egypt-yemen-red-sea/red_sea_window.json
```

```bash
ccw agent-check curriculum/lab-egypt-yemen-red-sea/agent_tasks.json
```

1. **Read the plan's S1 stage.** Who has the mandate here, and whose existing practice must not be displaced (the fishing cooperatives, the HOCC's shipping notices, UNVIM)?
2. **Validate the case file.** Then add one row of your own, such as Red Sea fisheries, with a source for every fact. Validate again.
3. **Predict the ceiling for each AI task first, then run the check.** Look hardest at two:
   - *translating the session record on a commercial chatbot*;
   - *scoring each minister's sincerity from video*.

   Why does the SDK refuse each of them? Would it still refuse the second if the hosting changed?

## Deliverables

1. The four analysis tables.
2. The chair's non-paper: ripe, conditional (on whom), not ripe.
3. One new, sourced row in the case file that passes `ccw validate`.
4. A paragraph on how your run differed from the worked example, and why.

## Assessment (optional)

| Criterion | Strong work |
|---|---|
| Positions and interests | Every interest is something a minister would lose or gain at home, not a restated position |
| Gaps | Separates what this table can bridge from what only absent parties can; names the capacity gap |
| Common interests | Grades strength honestly; spots the "thin" ones |
| Convivial test | Names a holder for every ripe item; refuses any gate on the strait; keeps recognition out of every trade |
| Evenhandedness | Same tone and standard of evidence for both sides; human costs named on both sides; contested claims flagged |

## A reading version (45 minutes)

Read the brief and the [worked example](simulation.md) (25 minutes). Then fill in the four tables for one change: Riyadh joins the session as a third delegation (20 minutes). Which conditional items become ripe, and which become harder?
