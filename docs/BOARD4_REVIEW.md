# Review of Board 4 (Pre-Stack Requirements), whiteboard suite v2.0 → v2.1

**Files:** `suite/whiteboard-suite-v2.0.html` (as received), `suite/whiteboard-suite.html` (revised) and `suite/build_v2_1.py`, which rebuilds the revision from the original. Board 4, its readiness matrix and three glossary entries changed, and the review labels were corrected suite-wide; Boards 1, 2, 3 and 5 are otherwise untouched.

## Verdict

The four-layer stack (physical → technical → procedural → legal) is the right frame, and it maps cleanly onto the three review lenses. v2.0 had five problems a ministry or city reader would catch:
- It broke the suite's own legend.
- It treated "drafted" and "tested" as the same thing.
- It left out several pre-stack items the rest of the project depends on.
- It overstated two causal claims.
- It leaned on cryptography for a problem that sits outside the vault.

## Changes made

| # | Issue in v2.0 | Change in v2.1 | Why |
|---|---|---|---|
| 1 | Every card was drawn solid, although the legend says solid means observed or in force and most cards are proposals | Proposals are dashed; in-force cards name an example and a source | Readers treat solid boxes as findings |
| 2 | The matrix said "Pre-Built" without saying whether anything had been exercised | Five levels: Unknown, Absent, Drafted, Adopted, Tested. Pre-Built became Adopted and Partial became Drafted; no cell is Tested because no drill was cited | A crisis tests capacity, not paperwork. The scale now matches the SDK scorecard (`ccw assess`) |
| 3 | Missing pre-stack items | Added: objective-trigger statutes with sunsets; a human path guarantee; data-broker limits; trained local cadre; consent-based registries; an agentic-tool drill rule; portability bundle; AI override and provenance logs; diverse emergency-comms paths; physical records and stock | These are the items CLAUDE.md §3 identifies as decisive, and the human path is the project's one non-negotiable safeguard |
| 4 | "Preventing Querétaro-style aquifer depletion" implied data centres caused the depletion | Cites the documented gap instead: Querétaro exempts data centres in industrial parks from environmental-impact reports. Notes that causation is contested | State officials say blaming data centres oversimplifies a longer water problem, and operators dispute their water use; the disclosure exemption is reported fact ([Context / Thomson Reuters Foundation](https://www.context.news/ai/data-centres-lured-to-mexico-can-avoid-environmental-reporting)) |
| 5 | Zero-knowledge proofs and differential privacy offered as the defence against shadow-profile leakage | Reframed as limiting what leaves the vault; a legal card (data-broker limits) carries the leakage problem | The glossary defines shadow-profile leakage as reconstruction from telemetry outside the vault, which vault cryptography cannot reach |
| 6 | "Preventing ransomware on open right-to-repair" implied repair causes ransomware | Signed commands presented as what lets repair stay open safely; security objections weighed on evidence | CLAUDE.md §3 notes the FTC found little support for manufacturer security objections to repair in 2021 |
| 7 | No municipal examples for the legal and procedural layers | Cincinnati's railway trust (statutory firewall, recurring O&M) and Indianapolis's public-charitable-trust utilities (fiduciary charter) | Both are in force and sourced: [City of Cincinnati](https://cincinnati-oh.gov/cityofcincinnati/display-objects/banners/cincy-on-track-critical-infrastructure-plan), [WVXU](https://www.wvxu.org/local-news/2025-09-16/cincinnati-southern-railway-trust-1-8-billion), [Citizens Energy history](https://info.citizensenergygroup.com/company/history) |
| 8 | Drills card had no evidence of what failure looks like | Cites the Dec 2020 Nashville bombing of an AT&T facility, which disrupted 911 service across a multistate region, and Metro Nashville 911's later backups | [APCO](https://www.apcointl.org/psc/nashville-christmas-bombing-lessons-learned/), [WSMV](https://www.wsmv.com/2025/12/20/nashville-911-center-adds-backup-systems-after-2020-christmas-day-bombing-knocked-out-service/?outputType=amp) |
| 9 | "Pre-Ratified Emergency Consent" could read as consent obtained during an emergency | Renamed "Pre-Adopted Consent Tiers" | Shock-Doctrine Symmetry: consent is built in ordinary time |
| 10 | No link between cards and the glossary | Each card carries chips naming its Board 5 terms; three new terms added to Board 5 | Keeps the boards and the glossary in one vocabulary |
| 11 | "Peer-Reviewed" badge and "3-PhD Audit" labels, with no named reviewers | Relabelled suite-wide as a three-lens review (cybersecurity, health and human services, civil engineering); the footer states these are review perspectives, not named external reviewers | Ministries read "peer-reviewed" as external expert review |

## Checked and kept

- **USMCA Art. 19.4(2)** does exclude subsidies and grants from the digital non-discrimination rule ([CUSMA text](https://www.international.gc.ca/trade-commerce/trade-agreements-accords-commerciaux/agr-acc/cusma-aceum/text-texte/19.aspx?lang=eng)).
- **USMCA joint review:** the US declined to renew on 1 July 2026, triggering annual reviews; the agreement stays in force to 2036 ([USTR](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/july/ambassador-greer-issues-statement-usmca-joint-review), [CSIS](https://www.csis.org/analysis/united-states-has-opted-not-extend-usmca)).
- **Boomerang routing:** the ~25% figure for Canadian domestic traffic crossing the US is a 2014–15 IXmaps estimate ([IETF Journal](https://www.internetsociety.org/publications/ietf-journal-november-2014/experts-say-economics-and-politics-hamper-efficient-routing-internet-data)). The suite attributes it to CIGI, which I could not confirm; the card now dates it and asks for re-measurement.

## Questions for the author

1. **Board 2 and 3 claims were not checked in this pass.** Examples: the Sanders bill figures, the collective-licensing approval date, the Pix–TIPS link "reported Dec 2026", the Canadian fund date and Bill C-34 status, and the Querétaro yield and permit figures. Each needs a dated source before the suite is shared widely.
2. **Varoufakis date.** Board 5 cites *Technofeudalism* as 2024; it was first published in 2023 (the US edition followed in 2024).

## Keeping site and SDK aligned

`ccw/data/glossary.json` now contains every Board 5 term, and `tests/test_sdk.py` fails if a term on the site is missing from the SDK. When the site changes, copy the new `suite/whiteboard-suite.html` into the repository and run `python -m unittest discover -s tests`.
