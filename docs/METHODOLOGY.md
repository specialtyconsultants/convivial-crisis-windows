# The methodology

**Purpose.** To help a foreign ministry, a national agency, a city or a community prepare institutions that a crisis can hand authority to, so that when a window opens the gains go to people and commons rather than to whoever was already positioned to extract them.

**The finding it rests on** (CLAUDE.md §3): gains last only where an institution already existed or was founded during the crisis, and where it had recurring funding. A crisis does not create capacity. It moves authority to whoever is ready.

**The guardrail it never breaks:** a convivial agenda builds alternatives beforehand and lets people choose them. It never pushes change through while the public is disoriented (Shock-Doctrine Symmetry).

The machine-readable version is `ccw/data/methodology.json`; the full stage-by-stage reference is [METHODOLOGY_REFERENCE.md](METHODOLOGY_REFERENCE.md). This page explains how to use and adapt it.

## Four phases, eight stages

| Phase | Stage | Key question | Window 4 concepts it uses | Main output | Gate |
|---|---|---|---|---|---|
| **A. Before: understand** | S1 Mandate and convening | Who has the authority to act, and whose existing practice already meets this need? | Manipulative vs. Convivial Institutions; Disabling Professions; Vernacular Domain | Mandate note; vernacular map | Authority confirmed |
| | S2 Window mapping | Which crises could open a window here, and who is ready to take authority? | Crisis-Window Capture; Watershed Rent | Window register; validated case files | Evidence standard met |
| **B. Before: build** | S3 Pre-stack audit | If the window opened tomorrow, what would a crisis hand authority to? | Pre-Stack Readiness; Offline Resilience Parity; Cryptographic Separation of Powers; Diagnostic Attack Surface; Shadow-Profile Leakage | Readiness scorecard; ranked gaps | Gaps owned |
| | S4 Convivial design | Would this leave people more able to act for themselves, and could they manage without it? | Learning Webs; Vernacular Domain; Shadow Work; Disabling Professions; Digital Serf-Exit Protocol | Design brief; convivial test results | Test passed or failures accepted in writing |
| | S5 Consent and pre-positioning | Is everything that needs consent built and trusted now, and will it switch on without a mid-crisis decision? | Shock-Doctrine Symmetry; Consent Fatigue; Maintenance Commons; Cryptographic Separation of Powers | Consent architecture; trigger statutes; signed agreements; drill reports | Window-ready |
| **C. During the window** | S6 Window activation | Are we switching on what people already chose, or pushing something new through? | Crisis-Window Capture; Shock-Doctrine Symmetry; Offline Resilience Parity | Activation log; capture watch | Sunset set |
| **D. After the window** | S7 Hold and maintain | Who holds the gains now, and what keeps the institution alive? | Maintenance Commons; Consent Fatigue; Shadow Work | After-action case file; maintenance plan | Holder named |
| | S8 Exit and learning | Can anyone leave without losing their livelihood, and can others learn from this? | Digital Serf-Exit Protocol; Learning Webs | Exit test; sunset record; public case pack | Lessons released |

Two loops close the cycle. S7 feeds S2: faded gains become the next window's groundwork. S6 feeds S5: anything proposed during a window waits until the window closes and goes through consent properly.

Every gate is decided by a person. The SDK checks evidence and scores; it never passes a gate.

## Why the order matters

- **S1 before S2** because the vernacular map changes what counts as an asset. A mutual-aid network or a cadre of community health workers is pre-stack, even if no ministry funds it.
- **S3 before S4** because design should start from the gaps a window would expose, not from a technology someone wants to deploy.
- **S5 in ordinary time** because consent cannot be improvised mid-crisis, and statutes with objective triggers remove the need for discretionary decisions under pressure.
- **S7 is a stage, not an afterthought,** because the repository's cases (Victory Gardens, Cochabamba's water commons) faded for lack of recurring funding and member involvement, not for lack of an initial win.

## Adapting it

The methodology is meant to be bent to the user. There are four ways to do that.

### 1. Choose a profile

| Profile | Use it for | What changes |
|---|---|---|
| `foreign_ministry` | Ministries, sherpa offices, missions | Diplomatic-tier windows (tariffs, sanctions, presidencies, waiver deadlines); evenhandedness across all states; open-standard designs partners can run themselves; confidential by default; agentic ceiling A2, A1 during activation |
| `multilateral` | Groups of states building a shared instrument | Membership and exit terms; each member runs its own instance; no single capital hosts the system |
| `domestic_national` | National ministries, agencies, committees | Trigger statutes and O&M lines in the budget cycle; drilled tools may reach A3 |
| `domestic_municipal` | Cities, counties, co-ops, mutual aid | Convene vernacular actors first; door-to-door offline-parity checks; paid participation; rotating juries |
| `academic_course` | IR and policy programmes, training academies | Every stage as an exercise; agents up to A4 in a sandbox; compare human-only and agent-assisted runs |

```bash
ccw plan --profile foreign_ministry --out plan.md
```

### 2. Add your own steps

```python
from ccw import Methodology
plan = Methodology.load().adapt("domestic_municipal", extra={
    "S3": {"activities": ["Inventory backup generators at clinics and shelters."]},
    "S5": {"guardrails": ["No compact is signed without a public hearing."]},
})
print(plan.to_markdown())
```

### 3. Change the scale

| Format | Time | How to run it |
|---|---|---|
| Workshop sprint | 1 day | S1–S4 on one sector with existing case files; S5 as a list of instruments to draft; S6 as a tabletop exercise |
| Course | 3 hours | See [curriculum/three-hour-course.md](../curriculum/three-hour-course.md) |
| Programme | 12–18 months | All eight stages with real drills; S3 repeated yearly; S7 reviewed after every event |

### 4. Run two profiles on the same sector

A ministry and a city can work on the same sector (payments, medicines, power) with different profiles and one shared case file. The ministry handles cross-border chokepoints and standing instruments. The city handles offline parity, registries and mutual-aid compacts. The readiness scorecard shows where their gaps overlap.

## Evidence rules (from CLAUDE.md §4)

- Search before stating anything current, and date every figure.
- Every claim is sourced, or labelled as unknown, a guess or a proposal. `ccw validate` enforces this on case files.
- Use the same template, tone and standard of evidence for every country.
- State-built is not the same as convivial: ask who governs the asset, whether use is optional, and whether a person can act without it.
- Separate a crisis from a reform.

## Where agentic tools fit

Each stage carries a default ceiling for agentic tools, and the policy lowers it for sensitive data, rights-affecting tasks, reserved decisions, irreversible actions and open crisis windows. See [AGENTIC_TOOLS.md](AGENTIC_TOOLS.md).
