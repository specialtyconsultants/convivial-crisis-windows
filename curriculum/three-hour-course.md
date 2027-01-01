# Convivial Crisis Windows: a three-hour course

**Status:** working draft for co-development with partner foreign ministries and international relations programmes. Comments and adaptations are welcome through issues and pull requests (see [CONTRIBUTING.md](../CONTRIBUTING.md)).

**For:** diplomats and civil servants in training, graduate students in international relations and public policy, city and community officials.

**Question of the course:** which crises open a window for convivial, rights-protecting institutions, what has to be built before the crisis so the window can be used, and who ends up holding the gains?

## Learning outcomes

By the end, participants can:

1. Read a crisis as before / window / after and say whether the gains held, faded or are unknown, citing sources.
2. Score a sector's pre-stack readiness and name the critical gaps a window would expose.
3. Test a proposed institution or AI system against Illich's convivial requirements and name each failure.
4. Explain Shock-Doctrine Symmetry and apply it to their own reform proposals.
5. Decide, for a given step, whether and how far an agentic tool may be used, and which controls it needs.

## Before the session (about 2 hours of reading)

- Illich, *Tools for Conviviality* (1973), chapters III (the multiple balance) and V (political inversion)
- Illich, *Deschooling Society* (1971), the chapters "Institutional Spectrum" and "Learning Webs"
- Illich, "Silence is a Commons" (1982)
- Klein, *The Shock Doctrine* (2007), introduction
- Varoufakis, *Technofeudalism* (2023), one chapter of the instructor's choice
- Farrell and Newman, "Weaponized Interdependence," *International Security* (2019)
- This repository's `CLAUDE.md` §1–§3 and the glossary (`docs/GLOSSARY.md`)

## Materials

- Printed or on-screen: `diplomatic.html` (country boards), `docs/GLOSSARY.md`, the readiness indicators (`ccw/data/readiness.json`)
- For each team, a project folder made with the SDK, for example:

```bash
ccw init --profile foreign_ministry team-1
```

- Case packs: `cases/diplomatic/brazil.json`, `india.json`, `south-africa.json`, `diplomatic-tier.json`
- No laptop? Every SDK output is Markdown and prints cleanly. The course runs on paper.

## Schedule

| Time | Block | Methodology stages | Activity |
|---|---|---|---|
| 0:00–0:20 | **Framing** | — | Conviviality, the two watersheds and radical monopoly; crisis windows; technofeudalism and chokepoints. Introduce the four phases. |
| 0:20–0:55 | **Module 1: Reading windows** | S1, S2 | Teams each take one country with the same template (payments or medicines), then swap boards to check evenhandedness. Concepts: Crisis-Window Capture, Vernacular Domain, Manipulative vs. Convivial Institutions. |
| 0:55–1:35 | **Module 2: The pre-stack audit** | S3 | Teams score 10 of the 26 readiness indicators for their sector with evidence from the case pack, then run `ccw assess`. Discuss the critical gaps. Concepts: Pre-Stack Readiness, Offline Resilience Parity, Cryptographic Separation of Powers. |
| 1:35–1:45 | Break | | |
| 1:45–2:20 | **Module 3: Convivial design and consent** | S4, S5 | Each team designs the institution its window should hand authority to, runs the eight requirements, and designs consent tiers and a participation budget. Concepts: Shadow Work, Disabling Professions, Consent Fatigue, Shock-Doctrine Symmetry, Maintenance Commons, Digital Serf-Exit Protocol. |
| 2:20–2:45 | **Module 4: The window opens** | S6, agentic tools | Timed tabletop exercise with three injects (a tariff, an outage, a supply cut). Teams decide which pre-positioned instruments to activate and which agentic uses are allowed, then check with `ccw agent-check`. |
| 2:45–3:00 | **Debrief: who holds the gains?** | S7, S8 | Each team names the institution holding the gains, its recurring funding, and its exit protocol. Compare the human-only and agent-assisted teams, if both ran. |

## Exercises in detail

### Module 1: the swap

1. Read your country's row for the sector with the before / window / after template.
2. Colour each cell: held, faded, unknown or proposal. Every held, faded or fact cell needs a source.
3. Swap with the next team. Check their board against yours: same template, same tone, same standard of evidence?

### Module 2: ten indicators

Score these with evidence: trigger statute, commons charter, human path in law, O&M budget, local cadre, drills, multi-party custody, offline parity, islandable power, consent architecture. A level 3 needs a drill or event report.

### Module 3: the eight requirements

For the AI or digital component of your design, answer each requirement yes or no. A single "no" makes it a manipulative tool. Write down the mitigation, or the reason you accept it.

### Module 4: injects

| Inject | Prompt |
|---|---|
| 1. Tariff | A major market announces duties citing your payment system. Which standing instruments switch on? |
| 2. Outage | The grid fails for 72 hours in the capital. Who can still pay, get medicine, appeal a decision? |
| 3. Supply cut | A sea route carrying a third of your fertiliser closes. What did you price in physical units? |

For each inject, list one agentic use you would want and run it through the policy. Expect most to come back at A1, because untested tools are not introduced mid-crisis.

## Lab: red-team an AI expert panel (optional, 90 minutes)

[The lab](lab-hyperinflation-preparedness/README.md) uses the project's [white paper on preparing for a US high-inflation or hyperinflation crisis](../docs/white-papers/hyperinflation-preparedness/WHITE_PAPER.md), drafted by an AI expert panel and revised after a red-team review. Teams take expert lenses and work through three parts:

1. Find where the first draft's details break its own rules.
2. Predict and check automation ceilings with `ccw agent-check`, including a task file with misleading flags.
3. Adapt one of the paper's tools to their own city.

It follows Module 3 or Module 4, or runs on its own; a 45-minute version and a semester version are included. The [facilitator notes](lab-hyperinflation-preparedness/facilitator-notes.md) hold the answer key.

## Lab example: a diplomatic window in the Red Sea (optional, 2 hours)

[The lab](lab-egypt-yemen-red-sea/README.md) applies Module 1's reading of windows to a live case: Egypt and the Ansar Allah authorities in Sanaa, as of 31 December 2026. Six participants play three ministers from each side, with opposing positions between the delegations and inside each one. A neutral chair runs an indirect session in four rounds: positions, interests, instruments, and what the room can carry. Groups then map the gaps and common interests, and test each instrument for who would hold it. A [worked example](lab-egypt-yemen-red-sea/simulation.md), role cards, a sourced case file and facilitator notes are included. Use the `foreign_ministry` profile.

## Lab example: a multi-ministry window between the Holy See and the DR Congo (optional, 2½ hours)

[The lab](lab-holy-see-drc/README.md) extends the Red Sea lab from three ministers a side to several ministries, as of 1 January 2027. Four delegates from Rome (the Secretariat of State, the development dicastery, the nuncio, and the Congolese bishops as observers) meet five from Kinshasa (Foreign Affairs, Health, Humanitarian Affairs, Hydrocarbons and Environment) during a month-long humanitarian pause in the east. They work through Ebola, displacement, de-escalation and the environment, then name the overlooked domains no ministry maps: the dead, names and papers, pathogen samples, rumours, the volcano, sacred objects. Groups apply the project's guardrail to both parties and find who already holds each vernacular domain. A [worked example](lab-holy-see-drc/simulation.md), role cards, a sourced case file and facilitator notes are included. Use the `foreign_ministry` profile.

## Assessment (optional)

| Criterion | Evidence |
|---|---|
| Sourcing and evenhandedness | Case file passes `ccw validate`; swap partner's review |
| Readiness reasoning | Scores justified with evidence; critical gaps owned |
| Convivial design | Each failed requirement named and handled |
| Guardrails | No consent-requiring change introduced during the window |
| Agentic judgement | Ceilings and controls explained, not just reported |

## Adapting the course

| Audience | Change |
|---|---|
| Foreign ministry academy | Use `foreign_ministry` and `multilateral` profiles; Module 1 on the diplomatic-tier board; Module 4 injects at forum level (waiver deadlines, presidency handovers) |
| City or community | Use `domestic_municipal`; replace country boards with a local case; run the offline-parity walk-through in Module 2 |
| Semester course | Expand each module into a week; teams build a full case pack and a 12-month pre-positioning plan |

## Partner contributions wanted

- Case packs from partner countries, using the same template and evidence rule
- Translations of the glossary and course materials
- Injects drawn from your region's recent crises
- Evaluation results: what did participants learn, and what did the SDK get wrong?
