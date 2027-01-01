# Facilitator notes: red-team an AI expert panel

Notes and answer key for the [lab](README.md). Share with participants only at the reveal in Part 1 and in the debrief.

## Purpose

The lab is not about inflation economics. It is about one habit: **checking a policy draft's details against its own principles.** The white paper's AI panel stated its rules well (§2 of the paper), then broke several of them in operational details that read as sensible defaults. The red-team review caught this ([memos/red_team_review.md](../../docs/white-papers/hyperinflation-preparedness/memos/red_team_review.md), findings M1–M4 and M12). Participants repeat the review with human lenses and see what they catch.

## Preparation (30 minutes)

- Print or share the five passages in Part 1 from the first draft, [drafts/WHITE_PAPER_v1.md](../../docs/white-papers/hyperinflation-preparedness/addenda/drafts/WHITE_PAPER_v1.md), with §2.2 and §2.4. Add line numbers, so teams can point.
- Print the "First draft / Revised paper" table in [Addendum B, §B5](../../docs/white-papers/hyperinflation-preparedness/addenda/B_editing_process.md) for the reveal. Hide the M5 and M6 rows: they are factual checks and are not part of Part 1.
- Run `ccw agent-check curriculum/lab-hyperinflation-preparedness/agent_tasks.json` once yourself, so you know the output.
- Open the revised tool cards T03, T05, T06, T10 and T11 (Annex A of the paper) for Part 3.

## Part 1 answer key

| Passage (first draft) | Rule it breaks | Who is harmed, and how | Red team | Revised rule |
|---|---|---|---|---|
| L13: "human review of holds over 48 hours" | R4, a human path stays open; the fraud rule in CAT-07 (flags only, a person decides) | Anyone flagged loses access to their money for up to two days with no person involved. At 50% a month, two days costs about 2.7% of the balance's value, and rent or payroll may fall due in that time. | M1 | No automated holds. Software flags; a named person decides before any hold, with notice, reasons and appeal. An urgent fraud hold is one person's logged decision, reviewed within one business day. |
| T17: "A3 for settlement, if drilled" | [AGENTIC_TOOLS.md](../../docs/AGENTIC_TOOLS.md): A3 actions must be reversible; FedNow settlement is final | A payment misdirected by an agent cannot be recalled. | M2 | Settlement runs on deterministic software, not AI. AI ceiling A2; A0 for holds; A3 only for reversible operational steps after drills. |
| T01: "published only if all three match" | No single point of failure: any one party, including an unofficial observatory, can halt an official unit | Every contract, wage or benefit stated in CDU has no value on the day of a mismatch, and a single error or attack stops it. | M4 | Treasury publishes; the Fed and an outside mirror recompute; a mismatch triggers a published correction within one working day, not a halt. |
| §9.3: the URV as the exit model, "with wages converted at their average real value" | The evidence rule (the precedent is misdescribed); the refusal of forced conversion (W1) and R3, it stays optional | Brazil's Lei 8.880, article 19, converted wages by law. Copied without that fact, planners would import a compulsory conversion under a voluntary label. | M3 | The paper states that the conversion was compulsory. The CDU stays a unit of account; wage indexation comes only through bargaining and opt-in contracts, with a floor for the lowest incomes. |
| Recommendation 2: "switch on only a closed list of protections" | The evidence rule: a power must be described accurately | At Tier 2, tax debts are held in CDU until paid, which raises what people owe in dollars. Firms gain reporting duties; some clauses are voided later. Legislators would approve burdens labelled as protections. | M12 | "Protections and a short, named list of administrative and revenue adjustments; never powers to seize, freeze or convert", each listed, with notice, hardship review and appeal. |

**What teams often add.** Accept any well-argued find. Good ones the review also raised:
- the faster indexation is never costed (S4, now §3.7);
- the inertia objection, that indexation entrenches inflation, is answered by assertion (S3, now answered in §4.1);
- declaring a tier is itself a signal, hence "Indexation Trigger Act" rather than "Emergency" (S5);
- a higher I-bond cap mostly helps people who already have savings (S16).

**What teams often miss.** The URV passage. It reads as a success story, and the compulsion sits in a statute few people read. Use it to show why the evidence rule asks for primary texts.

## Part 2 answer key

The SDK's output for the file as given:

| Task | SDK ceiling | Why | Revised paper's own limit (Annex B) | Teaching point |
|---|---|---|---|---|
| Recompute and publish the daily CDU | A3 | Drilled, public data, and the file sets no external effect | Step 4: deterministic open code; Treasury publishes | **Mis-flagged.** Publishing an official value is an irreversible external effect. Add `"external_effect": true, "reversible": false` and rerun: A2, "a person must do it". Better still, split the task: code computes, an AI may cross-check, a named official publishes. |
| Summarise observatory submissions for the Panel | A3 | Drilled, internal, no external effect | Step 5: assist; analysts decide | A3 is a ceiling. A summary needs only A1, and the Panel decides. |
| Flag unusual payments for a caseworker | A2 | Personal data; rights; R4 flag | Step 12: assist, under CAT-07 limits | Consistent. Ask what the caseworker sees: a flag, never the word "fraud". |
| Place a hold on a flagged account | A1 | Not drilled, so the crisis cap applies; reserved decision; R4 flag | M1: a named person decides every hold | Read the ceiling against the verb. Placing a hold is an action (A3 or above), so at A1 the agent cannot do this task at all; it may only retrieve information for the person who decides. Even if drilled, the reserved decision caps it at A2. |
| Initiate settlement on a public rail | A2 | Personal data | Step 11: deterministic software, not AI | Same point: A2 means the agent cannot initiate a payment. |
| Pre-fill benefit-indexation notices | A2 | Personal data; rights; R4 flag | Step 8: automate increases; keep every reduction human | The formula is arithmetic, so no AI is needed to compute it. Any reduction needs a person, notice and appeal. |
| Draft model indexation clauses | A2 | Drafting, reviewed by counsel | Step 6: tools compute; parties decide | Consistent. |
| Tabletop simulation on synthetic data | A4 | Sandbox | — | The one place autonomy is safe: nothing real is touched. |
| A chatbot first proposed mid-crisis | A1 | Not drilled; foreign commercial cloud; R6 flag | Step 15: do not build unless drilled in Stage 5; step 14: messages approved in advance | **Also mis-flagged.** Answers to residents are acted on and cannot be recalled, so `reversible` should be false. The file also assumes `human_path_exists`, which defaults to true; if there is no phone line or counter, set it to false and the SDK adds an R3 flag. The real answer is the course's guardrail: no new public-facing tool in the window. |

**The two lessons of Part 2.**
1. A rule engine is only as good as the flags someone types. Ask who sets them and who checks them.
2. A ceiling is the most a task may use, not a permission to use it. The paper sets stricter limits than the SDK for holds, settlement and new tools.

## Part 3 tips

- Push for a **named holder** (a library system, a credit union, a council office), not "the community".
- The **human path** must work with no phone and no account. If a card's answer is "an app with a paper option", ask who staffs the paper option, and when.
- **Who pays** is the most common blank. A tool without recurring funding fades after the window (course outcome 1: held, faded or unknown).
- For Louisville, local prompts: the Louisville Free Public Library as a navigator site; the Metro Council for any local credit ordinance; a Kentucky statute on the model of L21 (Annex F) for cash-acceptance duties.

## Debrief prompts and points to draw out

1. **Principles versus details.** Drafters, human or AI, write principles in one sitting and fill in details later from habit and precedent: 48 hours, A3 when drilled, "all three must match". Each read as prudent. The defence is a rule-conformance pass, which the editing record now recommends ([Addendum A, §A10](../../docs/white-papers/hyperinflation-preparedness/addenda/A_reasoning.md)).
2. **Correlated errors.** All eight panel members were the same AI model. Their errors are likely to be correlated, so more AI reviewers add less than one human reviewer with a different lens.
3. **Who holds the gains.** Ask each team where its tool's data and money sit on the day the trigger switches off, and who can close it.

## Cautions

- Keep the hypothetical framing. Do not let the lab become a discussion of whether a hyperinflation is coming.
- The paper rests largely on web-search summaries. If a participant knows a fact is wrong, record it: that is the semester version's purpose.
- No participant should enter real personal or account data into any tool during the lab.
