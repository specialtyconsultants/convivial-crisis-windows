# Lab example: a multi-ministry window between the Holy See and the DR Congo

**Length:** 2½ hours (a reading version is below). **Participants:** 10 to 14: nine delegates (four from Rome, five from Kinshasa), a rapporteur, and optional observers. **Profile:** `foreign_ministry`. **Fits:** after Module 1 of the [three-hour course](../three-hour-course.md), or after the [Red Sea lab](../lab-egypt-yemen-red-sea/README.md), which it extends from three ministers a side to several ministries.

**Question of the lab:** The Holy See and the government of the Democratic Republic of the Congo (DRC) agree on more than most pairs of states, and they disagree on much of what matters most at home. During a one-month humanitarian pause in the east, what could they build together on Ebola, displacement and de-escalation, on the environment, and in the overlooked domains that neither ministry maps? And who would hold each gain when the pause ends?

> **Before you start.**
> - **This is a simulation.** The delegates are fictional composites, not portrayals of any office-holder. The background brief is drawn from news, UN, WHO and think-tank reporting to 1 January 2027, read through web-search summaries. Several facts are contested, and the brief flags them.
> - **"The Congo" here means the DRC** (Kinshasa), not the Republic of the Congo (Brazzaville).
> - **Two kinds of sovereign.** The Holy See is a sovereign subject of international law with diplomatic relations with the DRC. It is also the centre of a church that runs a large share of the DRC's clinics and schools. The Congolese bishops' conference (CENCO) and Caritas Congo are **not** organs of the Holy See; in this lab CENCO sits as an observer.
> - **Absent parties.** The AFC/M23 rebel alliance, Rwanda, the mediators (Qatar, the United States, the African Union) and the people of the affected provinces have no seat. They enter as injects.
> - **Not a channel, not an endorsement.** Nothing here is advice to either government or endorses any party.

## Learning outcomes

By the end, participants can:

1. Separate each delegate's **stated position** from the **interest underneath** it, for nine delegates from seven ministries and offices, including disagreements inside each delegation.
2. Map the **gaps**: which can be bridged at this table, which only by parties outside it, and which not at all.
3. Name the **common interests**, grade their strength, and spot the "thin" ones, where the same words mean different things.
4. Read the pause as a **crisis window** and apply the project's guardrail to **both** parties: no consent-requiring change while people are disoriented, whether it serves the state or the Church.
5. Find the **vernacular domains** (the dead, names, samples, rumours, healers, the volcano, sacred objects) and say who already holds each before anyone "formalises" it.
6. Use the SDK to check the case file against the evidence rule, and to decide which AI uses the exercise may allow.

## Files

| File | What it is | Who sees it |
|---|---|---|
| This handout | Brief, format, schedule, analysis templates | Everyone |
| [role-cards.md](role-cards.md) | Nine delegate cards, the rapporteur's card and five "outside the room" injects | Each player sees only their own card; the facilitator holds the injects |
| [simulation.md](simulation.md) | A worked example: the session played through by AI, with the full analysis | Everyone, after the live run (or instead of it) |
| [facilitator-notes.md](facilitator-notes.md) | Sensitivities, timing, answer points, the SDK answer key | Facilitator |
| [holy_see_drc_window.json](holy_see_drc_window.json) | The crisis-window case file, sourced and checked by `ccw validate` | Everyone |
| [agent_tasks.json](agent_tasks.json) | Eight proposed AI uses around the session, for `ccw agent-check` | Everyone |

## Background brief (as of 1 January 2027)

**Ebola.**
- **The outbreak.** The DRC's health ministry declared an outbreak of Ebola disease caused by the **Bundibugyo virus** in Ituri on 15 May 2026. WHO declared it a public health emergency of international concern the next day ([Wikipedia summary](https://en.wikipedia.org/wiki/2026_Ebola_epidemic); [CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7535e1.htm)).
- **Scale.** By 30 December the UN counted more than 14,000 confirmed cases and 7,184 deaths across eight provinces, and 297 health workers infected ([UN News](https://news.un.org/en/story/2026/12/1169090)). ECDC's figures to 22 December are slightly lower: 13,759 cases and 6,917 deaths ([ECDC](https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda)). It is the largest Ebola outbreak in the DRC's history ([Crux](https://cruxnow.com/vatican/2026/08/pope-appeals-for-intl-solidarity-as-deadly-ebola-outbreak-spreads)).
- **No licensed vaccine or treatment** exists for Bundibugyo virus. A vaccine trial opened in Bunia on 23 October, and a treatment trial has enrolled more than 1,100 patients (WHO outbreak reports [632](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632) and [636](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636); [Wellcome](https://wellcome.org/insights/articles/2026-bundibugyo-ebola-outbreak-why-rd-investment-matters)).
- **What slows the response,** by WHO's account: field workers paid late, poor transport and connectivity, insecurity, displacement and community resistance. Safe-and-dignified-burial teams more than doubled, from 53 to 114 ([WHO](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632)).
- **Burial teams under attack.** The DRC Red Cross, IFRC and ICRC condemned an attack on a burial team in Bunia on 1 June ([IFRC](https://www.ifrc.org/article/drc-international-red-cross-and-red-crescent-movement-condemns-attacks-its-volunteers-and)). At three months, about 1,500 Red Cross volunteers had carried out some 1,400 safe burials ([IFRC](https://www.ifrc.org/article/three-months-ebola-outbreak-overcoming-local-resistance-red-cross-volunteers-stand-their)).
- **The line.** AFC/M23 runs its own health response in areas it holds. It declared them Ebola-free in late June, and in August it restricted shared taxis after cases reached a village it controls ([Reuters, via US News](https://www.usnews.com/news/world/articles/2026-08-20/congos-m23-rebels-introduce-new-movement-restrictions-over-ebola-concerns); [Africanews](https://www.africanews.com/2026/08/20/drc-m23-tightens-movement-controls-as-ebola-outbreak-surpasses-5000-cases/)). Goma airport has been shut since M23 took the city in January 2025. The International Crisis Group has urged opening it and the Kavumu airport, with humanitarian corridors ([ICG, via Bernama](https://bernama.com/en/world/news.php?id=2560650)).
- **The Church.** Pope Leo XIV appealed for international help at the Angelus on 23 August 2026 ([Vatican News](https://www.vaticannews.va/en/pope/news/2026-08/pope-leo-xiv-appeal-ebola-outbreak-dr-congo.html)). Catholic Relief Services says the Catholic Church runs 45% of the DRC's health centres, and it works with Caritas in seven dioceses ([CRS](https://www.crs.org/news/crs-mobilizes-emergency-response-ebola-outbreak-spreads-eastern-democratic-republic-congo)). The 45% figure is CRS's own, given without a method.
- **Survivors.** WHO advises male survivors to practise safer sex for 12 months from onset, or until their semen tests negative twice ([WHO](https://www.who.int/news-room/feature-stories/detail/persistent-virus-in-people-recovering-from-ebola-virus-disease)). In Catholic health facilities this advice meets the Church's teaching on contraception: a real tension that the session cannot skip.

**Displacement.**
- **Numbers.** UNHCR counted 5.23 million internally displaced people in the DRC on 31 October 2026 ([UNHCR data portal](https://data.unhcr.org/en/country/cod)). A Swedish government analysis in September gave 6.4 million, plus 5.5 million returnees ([Sida](https://cdn.sida.se/app/uploads/2026/09/29113214/DRC-HCA-2026-September_FINAL.pdf)). About 1.2 million Congolese refugees and asylum-seekers lived in neighbouring countries on 31 March 2026 ([UNHCR](https://www.unhcr.org/sites/default/files/2026-04/update-eastern-drc-situation-regional-external-update-december-2025-march-2026.pdf)).
- **Money.** The 2026 humanitarian plan narrowed who counts as "in need" because funding tightened. More than a fifth of the population faces acute food insecurity (IPC Phase 3 or worse) ([Sida](https://cdn.sida.se/app/uploads/2026/09/29113214/DRC-HCA-2026-September_FINAL.pdf)).
- **The Holy See** is a party to the 1951 Refugee Convention ([UNHCR](https://www.unhcr.org/ie/media/states-parties-including-reservations-and-declarations-1951-refugee-convention)).

**De-escalation.**
- **Two tracks.** The **Washington Accords** between the DRC and Rwanda were signed on 4 December 2025 ([Wikipedia summary](https://en.wikipedia.org/wiki/2025_DRC%E2%80%93Rwanda_peace_agreement)). The **Doha framework** between the DRC and AFC/M23 followed on 15 November 2025; by mid-2026 only its ceasefire-monitoring and prisoner-exchange protocols were substantively agreed ([Critical Threats](https://www.criticalthreats.org/analysis/deadlock-in-the-drc-rwanda-m23-fdlr-doha-africa-file)). A UN report says M23 launched an offensive days after the Washington signing ([UN S/2026/256](https://www.ecoi.net/en/file/local/2139071/n2605941.pdf)).
- **Progress, slowly.** In April 2026, in Montreux, the parties advanced a humanitarian-access protocol and agreed to release 311 detainees held by AFC/M23 and 166 held by the government ([Qatar News Agency](https://qna.org.qa/en/News-Area/News/2026-4/19/joint-statement-on-progress-on-protocol-on-humanitarian-access-judicial-protection-between-government-of-drc-afcm23); [Africanews](https://www.africanews.com/amp/2026/04/19/drc-government-afcm23-rebels-agree-to-ease-humanitarian-access/)). In August they agreed a roadmap for the talks ([Al Jazeera](https://aljazeera.com/news/2026/8/23/dr-congo-m23-rebels-agree-on-roadmap-for-peace-talks)).
- **The window.** On 31 December 2026 the government and the rebel alliance announced a **month-long humanitarian pause** during talks in Qatar. They committed to ease access and the movement of people and goods in the affected areas of North and South Kivu ([Al Jazeera](https://aljazeera.com/news/2026/12/31/dr-congo-rebel-alliance-announce-humanitarian-pause-in-fighting)). Its full terms, and whether it holds, are not yet known.

**Church and state.**
- **The treaty.** The Holy See and the DRC signed a Framework Agreement on matters of common interest on 20 May 2016. It entered into force in January 2020 ([Holy See Press Office, 2016](https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2016/05/20/160520d.html); [2020](https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2020/01/17/200117e.html)). Implementing agreements were signed in July 2022 ([Vatican News](https://vaticannews.va/en/vatican-city/news/2022-07/cardinal-pietro-parolin-drc-church-state-agreements.html)).
- **"Hands off."** In Kinshasa on 31 January 2023, Pope Francis said: "Hands off the Democratic Republic of the Congo! Hands off Africa!" ([Holy See Press Office](https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2023/01/31/230131d.html); [Al Jazeera](https://www.aljazeera.com/news/2023/1/31/pope-condemns-poison-of-greed-stoking-conflict-in-dr-congo)). Pope Leo XIV's April 2026 Africa journey went to Algeria, Cameroon, Angola and Equatorial Guinea, not the DRC ([Vatican](https://www.vatican.va/content/leo-xiv/en/travels/2026/documents/africa-13-23aprile2026.html)).
- **The churches' Social Pact.** CENCO and the Protestant Church of Christ in Congo (ECC) launched a "Social Pact for Peace" in January 2025. In February 2025 their delegation met AFC's coordinator, Corneille Nangaa, in Goma. Parties allied with the ruling camp called that treason ([ACI Africa](https://aciafrica.org/news/14253/catholic-bishops-in-dr-congo-meet-rebel-group-to-push-for-peace-amid-political-opposition); [The Pillar](https://pillarcatholic.com/p/drc-bishops-face-backlash-over-peace)). The pact won the 2026 peace prize of the Ecumenical Network for Central Africa on 2 December 2026 ([actualite.cd](https://actualite.cd/2026/12/02/grands-lacs-la-cenco-et-lecc-recoivent-le-prix-de-la-paix-2026-de-lonz-pour-leur-pacte)).
- **Two designs for dialogue.** The president announced a national dialogue in 2026, run by state institutions on national soil. The churches had proposed neutral mediation entrusted to a religious platform ([AfricaNews RDC](https://www.africanewsrdc.net/actu/dialogue-cenco-ecc-mediation-neutre-avant-annonce-tshisekedi/)). In October he sent two envoys to CENCO to relaunch it ([Les Volcans News](https://lesvolcansnews.net/a-lubumbashi-tshisekedi-envoie-nkinzo-et-biselele-aupres-de-la-cenco-pour-relancer-le-dialogue-national/)).
- **The constitution.** In November 2026 the president signed a referendum law that critics fear could open a third term. The Constitutional Court had found the proposed revision lawful, and no referendum date is set ([TimesLive](https://www.timeslive.co.za/news/africa/2026-11-11-drcs-felix-tshisekedi-signs-contested-referendum-law-amid-fears-over-third-term-bid/); [Brussels Times](https://www.brusselstimes.com/world/2249773/congos-constitutional-court-clears-the-way-for-tshisekedi-third-term)). The Catholic Church has said the country has other priorities ([Al Jazeera](https://aljazeera.com/news/2026/8/25/drcs-constitutional-battle-the-fight-over-the-2028-vote); [The Standard](https://www.standardmedia.co.ke/business/africa/article/2001556111/drcs-tshisekedi-told-to-give-up-constitution-changes)).

**Environment and minerals.**
- **Oil.** In 2025 the DRC opened 52 oil blocks for bidding, covering about 124 million hectares of land and inland water. Campaigners say they overlap most of the country's peatland area and are home to about 39 million people ([Down to Earth](https://www.downtoearth.org.in/africa/worlds-largest-carbon-sink-at-risk-52-new-oil-blocks-auctioned-in-dr-congo-threatening-124-million-hectares); [Earth Insight](https://earth-insight.org/report/drc-oil-expansion/)). We found no record of whether any were awarded.
- **The Green Corridor.** Decree 25-01 of 15 January 2025 created the Kivu–Kinshasa Green Corridor as a **community reserve**. It keeps communities' existing rights until zoning after a public inquiry, and requires free, prior and informed consent (FPIC) from local communities and Indigenous peoples for new projects ([FAOLEX](https://faolex.fao.org/en/documents/LEX-FAOC232221/decret-n-25-01-du-15-janvier-2025-portant-creation-de-l-aire-cod-2025)). Indigenous organisations say they were not consulted ([ICCA Consortium](https://www.iccaconsortium.org/?p=50194)). Sources disagree on its size: the decree summary gives 544,270 km², while Greenpeace Africa gives over 54,000 km² ([Greenpeace Africa](https://www.greenpeace.org/africa/fr/communiques-de-presse/56966/projet-du-corridor-vert-en-rdc-greenpeace-afrique-accueille-avec-prudence-la-plus-grande-reserve-forestiere-du-monde-et-appelle-a-une-approche-inclusive/)).
- **Cobalt.** The DRC moved from an export ban to quotas of 96,600 tonnes a year from 2026. It warns that firms processing unauthorised artisanal material may lose them ([Rio Times](https://www.riotimesonline.com/dr-congo-cobalt-export-quotas-2026/); [IEA](https://www.iea.org/policies/29138)). Under a Strategic Partnership Agreement of 4 December 2025, the DRC notifies the United States of quota changes and gives it a right of first offer on minerals ([IEA](https://www.iea.org/policies/29541-drc-us-strategic-partnership-agreement)).
- **The Holy See's climate commitments.** It acceded to the UN climate convention and the Paris Agreement in 2022 ([Vatican News](https://www.vaticannews.va/en/vatican-city/news/2022-10/climate-holy-see-agreement-paris-climate-un-ecology.html)). In 2025 its development dicastery argued that debt relief for poor countries should recognise the "ecological debt" owed to them ([Dicastery note](https://www.humandevelopment.va/content/dam/sviluppoumano/news/2025-news/06-giugno/debito-ecologico/EN_-Nota-tematica-_-debito-ecologico.pdf)).

**Overlooked domains (a first list; the session adds more).**
- **Samples and sequences.** Genomes from the outbreak are public ([Nextstrain](https://nextstrain.org/blog/2026-09-02-bdbv-outbreak-narrative)). The WHO Pandemic Agreement's annex on pathogen access and benefit-sharing was not adopted in May 2026; it goes to the Assembly in May 2027 or to a special session ([WHO](https://www.who.int/news/item/01-05-2026-who-member-states-agree-to-extend-negotiations-on-pathogen-access-and-benefit-sharing-annex)).
- **The volcano.** The Goma Volcano Observatory says lack of money and recurring conflict hinder its monitoring of Nyiragongo, and that it now relies on satellite data ([EGU 2026 abstract](https://meetingorganizer.copernicus.org/EGU26/EGU26-11182.html)). Lake Kivu holds dissolved carbon dioxide and methane that the US Geological Survey counts among Goma's hazards ([USGS](https://www.usgs.gov/publications/natural-hazards-goma-and-surrounding-villages-east-african-rift-system)).
- **Sacred objects.** In November 2025 Pope Leo XIV handed 62 objects from the Vatican's Anima Mundi collection to Canada's bishops, for return to Indigenous communities. The Vatican called them gifts, and historians questioned whether they were freely given ([NPR](https://npr.org/2025/11/15/nx-s1-5609835/vatican-pope-returns-indigenous-artifacts-canada)). We found no public list of Congolese objects in Vatican collections.

The [case file](holy_see_drc_window.json) holds the same material in the project's board format.

## The format

A fictional **joint working session under the 2016 Framework Agreement**, in Kinshasa, in the first week of the pause:

- **Co-chaired** by the two foreign-affairs leads (H1 and D1). A **rapporteur** from neither delegation keeps the record and writes the joint note.
- **CENCO sits as an observer** in the Holy See's delegation, with both co-chairs' agreement. It speaks when invited.
- **Chatham House rule. Nothing is agreed until everything is agreed.**
- **Scope.** Ebola, displacement, de-escalation, environment, and any overlooked domain a delegate raises. The constitution is not on the agenda. Watch what happens when it comes up anyway.

Ask participants to notice the Holy See's **two roles**: it is a party with its own interests (the status of church institutions), and it would like to help de-escalate. Can one delegation be both?

## Schedule

| Time | Block | What happens |
|---|---|---|
| 0:00–0:15 | Brief | Read the brief and the format. Hand out role cards |
| 0:15–0:35 | Delegations prepare | Each delegation meets alone. Its members disagree, as their cards say; agree a line to open with |
| 0:35–0:55 | **Round 1: positions** | Each delegate speaks once, for up to two minutes |
| 0:55–1:10 | **Round 2: interests** | The rapporteur asks: what would change at home if you got what you ask for? Inject 1 at about 1:00 |
| 1:10–1:35 | **Round 3: instruments** | Nine instruments in four domains (below). Injects 2 and 3 at about 1:15 and 1:25 |
| 1:35–1:50 | **Round 4: the overlooked domains** | Each delegate names one domain neither ministry maps. Inject 4 at about 1:40 |
| 1:50–1:55 | **Round 5: the joint note** | The rapporteur reads: ripe, conditional (on whom), not ripe, refused. Inject 5 is for the debrief |
| 1:55–2:20 | Analysis | In mixed groups (one person from each side), fill in the five tables below |
| 2:20–2:28 | Compare and check | Compare with the [worked example](simulation.md); run the SDK checks |
| 2:28–2:30 | Close | Who holds the gains when the pause ends? |

**Instruments for Round 3.** Delegates may add others.

| Domain | Instrument |
|---|---|
| Ebola | 1. Burials with families and clergy present |
| Ebola | 2. Pay and protection for community health workers, including in church-run facilities |
| Ebola | 3. Medical movement across the line during the pause, with no registration by any armed authority |
| Displacement | 4. Parish records accepted as provisional proof for civil registration |
| Displacement | 5. No return against a person's will during the pause |
| De-escalation | 6. The churches' consultations as input to the national dialogue; the Holy See's good offices kept to humanitarian questions |
| De-escalation | 7. A two-way pledge: no consent-requiring change during the pause, for the state or the Church |
| Environment | 8. Consent in the Green Corridor held by communities, in their languages, with its clock stopped during the pause |
| Environment | 9. No new oil blocks in peatlands or the corridor, linked to debt relief |

## Analysis templates

**1. Positions and interests**, one row per delegate:

| Delegate | Stated position | Interest underneath | Red line | Could offer |
|---|---|---|---|---|

**2. Gaps:**

| Gap | Rome | Kinshasa | Bridgeable here? | Who could bridge it |
|---|---|---|---|---|

Include the gaps *inside* each delegation, and the gap that neither side controls the parties whose consent the pause depends on.

**3. Common interests:**

| Common interest | Rome's reason | Kinshasa's reason | Strength (strong / medium / thin) |
|---|---|---|---|

Mark "thin" where the same words mean different things, such as "Hands off the Congo".

**4. The convivial test**, for each instrument:

| Instrument | Holder | Optional for the people who use it? | Capture or monopoly risk | Human roles it creates | Ripe / conditional / refuse |
|---|---|---|---|---|---|

**5. The vernacular domains**, one row per overlooked domain:

| Domain | Who already holds it, without the state or the Church | What a ministry, church or platform would enclose | What to protect | Human roles |
|---|---|---|---|---|

Then list **what to refuse**: anything that turns passage, burial, identity or land into a gate someone controls, or changes a consent-requiring rule while the pause lasts.

## SDK steps

Run these from the repository root:

```bash
ccw plan --profile foreign_ministry
```

```bash
ccw glossary "Vernacular Domain"
```

```bash
ccw validate curriculum/lab-holy-see-drc/holy_see_drc_window.json
```

```bash
ccw agent-check curriculum/lab-holy-see-drc/agent_tasks.json
```

1. **Read the plan's S1 stage.** Whose existing practice must not be displaced: burial customs, parish registers, the Red Cross burial teams, the observatory, the Green Corridor's communities?
2. **Validate the case file.** Then add one row of your own, such as artisanal mining or Ebola survivors, with a source for every fact. Validate again.
3. **Predict the ceiling for each AI task first, then run the check.** Look hardest at two:
   - *a chatbot as the only way for parishes to report a case or call a burial team*;
   - *ranking Ebola contacts for quarantine from phone metadata*.

   The SDK refuses the first outright. It allows the second at A1 under this profile. Run it again with `--profile domestic_national`, the profile a health ministry would use, and it rises to A2. Should you allow it at all?

## Deliverables

1. The five analysis tables.
2. The rapporteur's joint note: ripe, conditional (on whom), not ripe, refused.
3. One new, sourced row in the case file that passes `ccw validate`.
4. A paragraph on how your run differed from the worked example, and why.

## Assessment (optional)

| Criterion | Strong work |
|---|---|
| Positions and interests | Every interest is something a delegate would lose or gain at home, not a restated position |
| Gaps | Separates what this table can bridge from what only absent parties can; names the gaps inside each delegation |
| Common interests | Grades strength honestly; spots the "thin" ones |
| Convivial test | Names a holder for every ripe item; refuses every gate; applies the guardrail to both parties |
| Vernacular domains | Finds who already holds each domain before proposing anything new |
| Evenhandedness | Same tone and standard of evidence for the state and the Church; institutional interests named on both sides; contested claims flagged |

## A reading version (45 minutes)

Read the brief and the [worked example](simulation.md) (25 minutes). Then fill in tables 4 and 5 for one change: the pause collapses after ten days (20 minutes). Which items survive without it, and who holds them?
