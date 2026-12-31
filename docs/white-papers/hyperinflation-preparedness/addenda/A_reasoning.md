# Addendum A. How the panel was designed, and why

> **What this is.** A record of the decisions behind the white paper, and the reasons given for them at the time, written by the coordinating session on 31 December 2026. It is reconstructed from the briefs ([Addendum C](C_panel_briefs.md)), the panel's hand-back reports and the files themselves. It is not a transcript of any model's internal reasoning. The editing record is in [Addendum B](B_editing_process.md).

## A1. Where the question came from

The paper began as a rejected idea. An earlier research report, written in the Guided-Explainable-SI project, examined a scenario in which the US Treasury, in a hyperinflation, switches firms' liquidity and citizens' bank accounts into Brazilian reais over payment rails such as Pix. It concluded that the switch was unworkable on every axis: only Congress could order it; US broad money is about 17 times Brazil's; the US rails carry only dollars; and every forced conversion on record ended in savers' losses, lawsuits or a fallen government ([report, on that project's branch](https://github.com/specialtyconsultants/Guided-Explainable-SI/blob/claude/blissful-brahmagupta-tvuyd2/reports/US%20hyperinflation%20switch%20to%20Brazilian%20real.md); readable only with access to that repository).

The project lead then asked to "start from a less ridiculous proposal so we can add the results to the repo", with four questions:

1. What currency measures do the Fed, the Treasury, banks, businesses and citizens have in a hyperinflation crisis?
2. What laws can be enacted in anticipation, borrowing solutions from other countries?
3. What role could Cash App's bitcoin brokerage and WhatsApp Pay play?
4. What array of convivial tools should be designed?

The lead asked for "a mixture of experts" to write a white paper.

## A2. How the request was read

| Decision | Choice | Reason |
|---|---|---|
| What "mixture of experts" means | A panel of role-based experts, each with its own brief, plus an editor and a hostile reviewer | It makes perspectives and disagreements visible, which suits a methodology built on review through more than one lens. It does not mean the machine-learning architecture of the same name. |
| The premise | Design mainly for sustained high inflation (20–100% a year), with escalation to hyperinflation (Cagan's 50% a month) | Current data show US inflation of 3.7% a year (November 2026). Hyperinflation would need a regime break; high inflation is the more plausible path, and most measures differ between the two. |
| Where the results go | The convivial-crisis-windows repository, under `docs/white-papers/` | The lead's instruction, and the methodology the paper applies lives there. |
| Tone | A preparedness paper, clearly labelled hypothetical | Avoids alarm, keeps the shock-doctrine lesson: rules made in ordinary time, not in the window. |

## A3. How the panel was split

The lead named five actors and three further questions. The coordinator grouped them into six experts so that each could research without much overlap:

| Expert | Covers | Why grouped this way |
|---|---|---|
| Monetary authorities | The Fed and the Treasury | Both are public monetary and fiscal authorities sharing one legal context (Fed independence, the 1951 Accord, debt management). |
| Banks and businesses | Banks, credit unions and firms | Both sit on the supply side of contracts and credit; indexation, usury caps and accounting bind both. |
| Households | Citizens and community organisations | Distinct exposures (renters, fixed incomes, the unbanked) and distinct risks (scams). |
| Anticipatory laws | Laws to pass in advance, foreign models | The lead's second question; needs comparative-law skills the others lack. |
| Fintech | Cash App's bitcoin service, WhatsApp Pay, stablecoins, public rails | The lead's third question; fast-moving facts that need their own checking. |
| Convivial design | The tool array, the watch list, the step audit | The lead's fourth question; applies the project's framework. |

**A trade-off the coordinator accepted.** The designer ran in parallel with the other five rather than after them, to save time; it drew on the earlier research notes as shared background. The cost showed later: two tools grew out of other memos and had to be added by the editor (T16, an income-shielded indexed home loan, from the banks memo; T17, an open instant rail and alias directory, from the fintech memo). A rerun should give the designer the other memos first.

## A4. Ground rules common to every brief

Every expert brief repeated the same rules, each for a stated reason:

| Rule | Reason |
|---|---|
| The scenario is hypothetical; verify and state current US inflation and Fed policy | Keeps the paper honest about the premise. |
| Today is 31 December 2026; date every figure | Most facts move monthly. |
| Reuse the earlier notes, but re-check figures relied on | Saves effort without importing old errors unchecked. |
| Mark facts taken only from search summaries with [SS] | Page reads were blocked by the drafting environment's network; readers must know which claims rest on summaries. |
| A URL for every factual claim; separate fact, judgement and speculation; never fabricate | The project's evidence rule ([CLAUDE.md §4](../../../../CLAUDE.md)). |
| A fixed memo format, ending with "Disagreements you expect from other experts, and your answer" | Makes each memo comparable and forces each expert to anticipate the others, so the panel's disagreements surface in writing. |
| A measures table with a convivial assessment column | Lets the editor compare measures across memos on one scale. |
| Write only your own file; do not run git | The coordinator keeps the repository record. |

## A5. Synthesis: what the coordinator asked the editor to settle

Reading the six hand-back reports, the coordinator found five conflicts and wrote them into the editor's brief:

1. **The unit's name.** "Constant Dollar Unit" (laws memo), "Constant Value Unit" (design memo) and "US UF" (banks memo). The editor chose **Constant Dollar Unit**, because "constant dollars" is the standard term for inflation-adjusted dollars and the name signals that amounts are stated in the unit but paid in dollars.
2. **Trigger thresholds.** Two different tier schemes. The editor merged them into a watch level and three tiers, with certification by an Index Integrity Panel, expiry rules and a named fallback index for when official data are missing. The scheme is labelled illustrative, and a human monetary economist must calibrate it.
3. **The eight requirements.** They are written in [CLAUDE.md §2](../../../../CLAUDE.md) for AI tools; several experts had adapted them to financial tools in slightly different ways. The editor states the adaptation once, as R1–R8.
4. **Numeric conflicts.** These include bitcoin's 2026 fall, Cash App's penalty figures, Fed decisions, the I-bond rate and the BLS data gaps. Most conflicts were reconciled by stating the period each figure covers (Annex D of the paper).
5. **An uncertain claim.** Whether the USTR's 2026 finding on Brazil's Pix named WhatsApp Pay. Only Portuguese-language sources said so, so the paper hedges.

## A6. Why a red team, and why three readers

Every member of the panel was the same AI model, given different briefs. Their errors are therefore likely to be correlated: the same blind spots, the same habit of accepting search summaries, the same tendency to fill operational detail with plausible defaults. A hostile review was added to catch what the panel shared. The reviewer read as three people at once: a sceptical monetary economist, a constitutional and financial-regulation lawyer, and a civil-liberties advocate who takes conviviality seriously. It checked the paper against the memos (for dropped caveats), against the project's own framework (for rule breaches) and against new searches (for facts).

## A7. Revision: the judgement calls the coordinator made

The review found 13 must-fix items. Five needed a design decision rather than a correction. The coordinator gave the editor a direction for each, tied to a rule the project already had:

| Item | Problem found | Direction given | Rule it follows |
|---|---|---|---|
| M1 | The draft let a machine hold someone's money for up to 48 hours before a person looked | No automated holds; software may only flag; a named person decides any hold before it takes effect, with notice, reasons and appeal | Requirement 4 (a human path stays open); the fraud rule in [GOV_AI_CATEGORY_AUDIT.md](../../../GOV_AI_CATEGORY_AUDIT.md) (CAT-07: flags only, a person decides) |
| M2 | "A3 settlement if drilled" on rails where settlement is final | Irreversible effects cap at A2; A3 only for reversible operational steps after drills | [AGENTIC_TOOLS.md](../../../AGENTIC_TOOLS.md): A3 actions must be reversible |
| M3 | The exit used Brazil's URV as a model without saying that Brazil converted wages into it by law | State the fact; keep the unit a unit of account; wage indexation only through bargaining and opt-in contracts, with a statutory floor for the lowest incomes | The watch list's refusal of forced conversion (W1); the evidence rule |
| M4 | The unit would be "published only if all three match", giving any one party a veto | Treasury publishes; the Fed and an outside mirror recompute; a discrepancy triggers a published correction, not a halt | No single point of failure; Offline Resilience Parity |
| M12 | "Triggers switch on only protections", though the lists also held tax and reporting duties | Say exactly what switches on, and that nothing ever confers powers to seize, freeze or convert | The evidence rule: never present a proposal or a power inaccurately |

The other eight must-fix items were factual or consistency corrections that needed no design choice. Examples: the Fed's net income turned positive in March 2026, and the BLS commissioner has no for-cause protection to lose. The coordinator also asked for a real answer to the objection that indexation entrenches inflation, a cost caveat in the executive summary, and a cut in length.

## A8. What the process could not do

- **No human expert took part.** The "experts" are roles given to one AI model. The paper must not be presented as the view of human specialists, and it says so on its first line.
- **No primary texts were read.** The drafting environment blocked page reads for most hosts, so nearly every fact rests on web-search summaries. The paper lists 14 groups of claims that most need checking.
- **Nothing is costed.** The panel proposes paid roles and new statutes without budgets.
- **Conflict of interest.** The model that drafted the paper is centrally operated, and its operator has a stake in AI and platform governance ([CLAUDE.md §2](../../../../CLAUDE.md), point 5). The paper's ceilings deliberately keep AI out of decisions about people.

## A9. Deviations from the briefs

Recorded for completeness:

- **Git.** Seven of the eight agents (all but the laws expert) ran a read-only `git status`, against the instruction not to run git. None changed anything; the session record shows no other git command.
- **Length.** Every memo ran over its suggested length, mostly because of tables and citations.
- **The revision's cut fell short.** It aimed for about a quarter off the file and achieved 8%. The response log marks that item Done, although the cut only partly met the target.
- **Unchecked reuse.** A few figures were reused from the earlier notes without a fresh check; the memos tag them.

## A10. Lessons for a rerun

1. Run the designer after the other experts, with their memos in hand.
2. Add a rule-conformance check before the red team. The review's most important findings were breaches of the paper's own rules, not factual errors.
3. Read primary texts when the network allows, and record which ones were read.
4. Put at least one human reviewer at the red-team stage, ideally one per lens.
5. Set hard length budgets per section, and cost every proposal that creates a paid role.
6. Keep the coordinator's directions on design questions in writing, as in A7, so readers can disagree with them.

## A11. Timeline

All times are for 31 December 2026. Tool calls count every search, file read and write.

| Stage | Who | Output | Size | Tool calls | Working time |
|---|---|---|---|---|---|
| 1 | Six experts, in parallel | Six memos | 4,900–6,700 words each | 77–122 each | 14–21 minutes each |
| 2 | Editor | First draft | 27,458 words | 80 | about 36 minutes |
| 3 | Red-team reviewer | Review: 13 must fix, 29 should fix, 15 consider, 37 fact checks, 9 dropped points | 8,269 words | 98 | about 18 minutes |
| 4 | Editor (same session) | Revised paper and response log | 25,206 and 2,814 words | 120 | about 26 minutes |
| 5 | Coordinator | Addenda, lab exercise, repository links | — | — | — |
