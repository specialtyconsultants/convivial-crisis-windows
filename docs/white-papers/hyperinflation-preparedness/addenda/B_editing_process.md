# Addendum B. How the paper was edited

> **What this is.** The editing record of the white paper, from six memos to the revised paper, written on 31 December 2026. The superseded first draft is kept in [drafts/WHITE_PAPER_v1.md](drafts/WHITE_PAPER_v1.md) so every change below can be checked. The reasons behind the process are in [Addendum A](A_reasoning.md); the briefs, verbatim, are in [Addendum C](C_panel_briefs.md).

## B1. The pipeline

```text
six expert memos ──► first draft ──► red-team review ──► revision ──► response log
   (parallel)         (editor)        (three lenses)      (editor)     (item by item)
```

| File | Role | Words |
|---|---|---|
| [memos/monetary_authorities.md](../memos/monetary_authorities.md) | Fed and Treasury | 4,924 |
| [memos/banks_and_businesses.md](../memos/banks_and_businesses.md) | Banks, credit unions, businesses | 6,096 |
| [memos/households.md](../memos/households.md) | Households and community organisations | 6,576 |
| [memos/anticipatory_laws.md](../memos/anticipatory_laws.md) | Laws to pass in advance | 6,045 |
| [memos/fintech_cashapp_whatsapp.md](../memos/fintech_cashapp_whatsapp.md) | Cash App, WhatsApp Pay, stablecoins, public rails | 6,012 |
| [memos/convivial_tools.md](../memos/convivial_tools.md) | Tool array, watch list, step audit | 6,708 |
| [drafts/WHITE_PAPER_v1.md](drafts/WHITE_PAPER_v1.md) | First draft (superseded) | 27,458 |
| [memos/red_team_review.md](../memos/red_team_review.md) | Red-team review | 8,269 |
| [WHITE_PAPER.md](../WHITE_PAPER.md) | Revised paper (current) | 25,206 |
| [memos/editor_response.md](../memos/editor_response.md) | Item-by-item response log | 2,814 |

Word counts are by `wc -w`, which includes URLs and table markup.

## B2. Stage 1: the memos

Each expert followed the same format: a bottom line, findings, a measures table with a convivial assessment, recommendations, expected disagreements, gaps and sources. Every memo tags facts drawn only from search summaries with [SS]. Each also reported its own gaps; the main ones were carried into the paper's §11 and its list of claims to check.

The memos agreed on the core:
- most protective tools are already legal but thinly supplied;
- an indexed unit of account is the best-tested foreign tool;
- forced conversions and freezes are the best-documented failures;
- private apps can move money but cannot protect its value.

They disagreed on the following, and the paper's Annex C records 19 such disagreements:
- the unit's name;
- the trigger thresholds;
- whether indexation entrenches inflation;
- rent caps;
- bitcoin as a hedge;
- whether private apps should be excluded or made substitutable.

## B3. Stage 2: the first draft

The editor read the memos and the framework and produced a 27,458-word draft. Beyond synthesis, the editor:

- **chose one name**, the Constant Dollar Unit (CDU), and one illustrative trigger scheme (a watch level and three tiers);
- **stated the R1–R8 adaptation** of the eight convivial requirements once;
- **reconciled figures** by stating the period each covers (Annex D of the paper), and checked bitcoin's 2026 fall against two further sources (marked † in the paper's references);
- **corrected a memo**: the design memo said US$5,000 of paper I bonds could still be bought through tax refunds; that route ended on 1 January 2025;
- **added structure**: numbered laws L1–L30, tools T01–T17 (adding T16 and T17), and watch-list items W1–W13;
- **hedged** the claim that the USTR's Pix finding named WhatsApp Pay.

## B4. Stage 3: the red-team review

The reviewer's verdict was **publishable after fixes, as a clearly labelled hypothetical paper**, and it numbered every item:

| Category | Count | Examples |
|---|---|---|
| Must fix | 13 | Rule breaches (M1–M4, M12); outdated or wrong facts (M5–M8); roadmap gaps (M9); internal contradictions (M10, M11); omitted facts (M13) |
| Should fix | 29 | Under-argued economics (indexation inertia, cost, signalling, moral hazard, federalism); balance on platforms; smaller facts |
| Consider | 15 | Length, duplicated annex, acronyms, plain-language summary |
| Fact checks | 37 | 36 re-checked: 25 confirmed in full, in substance or in part; 1 wrong (M6); 1 misdescribed Brazil's wage conversion (M3); 4 outdated; 1 marked unverified that could be verified (M7); 4 incomplete or missing a caveat. One was not re-checked. |
| Dropped memo content | 9 | Failure modes of indexed units; the "loaded gun" objection; Belgium's health index; Cash App's raised withdrawal limits; El Salvador's Chivo usage |

**The main finding was that the draft broke its own rules.** The worst breaches were in operational details:
- the length of a fraud hold;
- the automation ceiling for payment settlement;
- the publication rule for the unit.

In each, plausible defaults contradicted principles stated a few sections earlier. One of them (the 48-hour hold) came from the design memo itself, the memo charged with applying the framework.

## B5. Stage 4: the revision, with before and after

The same editor revised the paper with the review and the coordinator's directions (Addendum A, §A7). The key changes, quoted from the two drafts:

| Item | First draft | Revised paper |
|---|---|---|
| M1 holds | L13: "human review of holds over 48 hours". T17: "A0 holds over 48 hours" | L13: "No automated holds: software may only flag, and a named person decides any hold before it takes effect, with notice to the account holder, reasons and an appeal route. An urgent fraud hold is one person's logged decision on a single transaction, with notice at once, reviewed by a second person within one business day; counts are published." |
| M2 settlement | T17: "A3 for settlement, if drilled" | T17: "settlement runs on deterministic software, not AI, and is final, so under AGENTIC_TOOLS.md its AI ceiling is A2 and no AI initiates a payment … A3 only for reversible operational steps". Step audit: "Overall ceiling: A2, with no exception." |
| M3 URV | §9.3: "The CDU can serve as the bridge unit, as Brazil's URV did, with wages converted at their average real value" | §9.3: "Lei 8.880 created the URV on 1 March 1994, and its article 19 converted wages into it by law, at their average real value over the previous four months and never below the February wage; prices moved over voluntarily". Wage indexation to the CDU only through bargaining (T08) and opt-in contracts. |
| M4 publication | T01: "the Fed and the citizen observatory (T06) compute it independently from open code; it is published only if all three match" | T01: "Treasury publishes on time; the Fed and an outside mirror recompute the same formula from the same official inputs with open code. A discrepancy triggers a published notice and a correction within one working day, not a halt. The citizen observatory's own prices (T06) are a cross-check only." |
| M5 Fed income | §3.1: "The Fed's interest costs have exceeded its income since September 2022" | §3.1: "The Fed's interest costs exceeded its income from September 2022 until March 2026; net income has been positive since, and the resulting 'deferred asset' fell from US$244 billion on 25 March to US$233 billion on 30 September 2026." |
| M6 BLS | §11 listed as a question for counsel "whether for-cause protection for the BLS commissioner survives *Slaughter*", assuming a protection that does not exist | L5: "The BLS commissioner serves four years 'unless sooner removed', with no for-cause protection (29 U.S.C. §3), so integrity must rest on process" |
| M12 triggers | Recommendation 2: "The tiers switch on only a closed list of protections" | "protections and a short, named list of administrative and revenue adjustments; never powers to seize, freeze or convert", with the adjustments listed in §4.2, each with notice, a person's hardship review and an appeal |

**Other substantive changes:**
- a new §3.7 on costs and who bears each risk, including the reviewer's estimate that faster indexation costs about 5% more at 15% inflation and about 29% more at about 80% (labelled as an estimate);
- a real answer to the indexation-inertia objection, including Belgium's health index;
- the GENIUS Act described as enacted in July 2025, with its main requirements taking effect by 18 January 2027;
- nonbank access to FedNow and RTP through sponsor banks with a duty to offer access, rather than direct access;
- the 2025 repeal of the CFPB's payment-app rule and the July 2026 multistate Cash App settlement;
- the trigger statute renamed the Indexation Trigger Act, to reduce the signalling risk of declaring an "emergency".

**Structural changes:**

| First draft | Revised paper |
|---|---|
| §8 step audit in the main text | Moved to Annex B; §8 is a short summary |
| §10.1 disagreements in the main text | Moved to Annex C (19 items); §10 is a summary |
| Annex B, evidence by actor (about 5,200 words) | Deleted; the facts not already in §3 were folded into §3 |
| Annex C, reconciled figures | Now Annex D |
| — | New Annex E, acronyms and terms |
| State and local statutes in §4.3 | Moved to Annex F (L20–L30) |

**Length.** The file went from 27,458 to 25,206 words, 8% shorter, against the review's suggestion of about a quarter. The main text, §§1–11, is 13,436 words by `wc -w`, or 12,569 with URLs excluded.

## B6. The response log

The editor answered every item in [memos/editor_response.md](../memos/editor_response.md): **80 Done, 2 Partly, 1 Declined.**

- **Declined:** C4, a separate plain-language summary. The editor argued it would add length and that the household guide proposed in §3.5 is the better place, written and tested with libraries and navigators.
- **Partly:**
  - C5, acronyms: Annex E was added, but not every acronym is expanded at first use.
  - S5, signalling: neutral naming and certification rules were added, but "Tier" is kept as the internal label.
- **Logged as Done but only partly met:** C1, the length cut (8% rather than about a quarter).

## B7. What the editing shows

1. **The decisive edits enforced the paper's own rules; facts mattered less.** An AI panel that states principles well can still fill in operational detail that contradicts them. A rule-conformance pass belongs in every review.
2. **Hostile review found what synthesis smoothed over.** Dropped caveats (D1–D9) were mostly the inconvenient ones: failure modes, objections, weak usage numbers.
3. **Search summaries need a second look.** The reviewer's own searches overturned several statements in the memos. Primary texts would likely overturn more.
4. **The record matters.** Keeping the first draft, the review and the response log lets readers check that a fix was made, and argue with the directions behind it.

## B8. Still open

- The 14 groups of claims listed in the paper's "Panel and method" note need checking against primary texts.
- §11 lists the legal points that need counsel.
- Nothing is costed.
- No human expert has reviewed the paper. The first readers should be a monetary economist, a bank supervisor, legal counsel and a consumer advocate.
