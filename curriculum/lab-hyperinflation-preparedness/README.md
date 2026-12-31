# Lab: red-team an AI expert panel on high-inflation preparedness

**Length:** 90 minutes (a 45-minute version is below). **Group size:** teams of four or five. **Fits:** after Module 3 or Module 4 of the [three-hour course](../three-hour-course.md), or on its own.

**Question of the lab:** an AI panel drafted a policy paper on preparing for a US high-inflation or hyperinflation crisis. Did it keep to its own rules? And where must people, not software, stay in charge?

> **Before you start.** The scenario is hypothetical. The United States is not in a hyperinflation and is not close to one. The paper was drafted by AI and no human expert has reviewed it. Nothing here is financial or legal advice.

## Learning outcomes

By the end, participants can:

1. Find where a policy draft's operational detail breaks the principles it states, and say who is harmed when it does.
2. Test a financial tool against the eight convivial requirements (R1–R8) and the role question.
3. Set an automation ceiling for a task, check it with `ccw agent-check`, and explain why the input flags matter as much as the rule.
4. Adapt one tool to their own city and name who would hold it, who would pay for it and how it ends.

These build on course outcomes 3 and 5.

## Materials

| What | Where | Used in |
|---|---|---|
| The superseded first draft | [drafts/WHITE_PAPER_v1.md](../../docs/white-papers/hyperinflation-preparedness/addenda/drafts/WHITE_PAPER_v1.md) | Part 1 |
| The revised paper | [WHITE_PAPER.md](../../docs/white-papers/hyperinflation-preparedness/WHITE_PAPER.md) | Parts 1 (after the reveal) and 3 |
| How the paper was made | [Addendum A](../../docs/white-papers/hyperinflation-preparedness/addenda/A_reasoning.md) and [Addendum B](../../docs/white-papers/hyperinflation-preparedness/addenda/B_editing_process.md) | Briefing and debrief |
| The task file | [agent_tasks.json](agent_tasks.json) | Part 2 |
| The glossary | [docs/GLOSSARY.md](../../docs/GLOSSARY.md), or `ccw glossary` | Throughout |
| Facilitator notes and answer key | [facilitator-notes.md](facilitator-notes.md) | Facilitator only, until the debrief |

Each team needs a printout or screen of the passages in Part 1, and one blank tool card (the template is in Part 3). With no laptops, the facilitator runs Part 2 on one screen.

## Team roles

Each person takes one lens. These mirror the three readers of the paper's red-team review, plus two the review lacked.

| Role | Asks |
|---|---|
| Monetary economist | Does it work? What does it cost, and does it feed inflation? |
| Legal counsel | Who has the power to do this? Is it lawful, and can it be challenged? |
| Civil-liberties advocate | Whose money or rights can be touched, by what, and with what appeal? |
| Frontline navigator | Can a person with no smartphone, no bank account or poor English use it? |
| Convivial designer (with five people) | Does it pass R1–R8? What human roles does it create? |

## Schedule

| Time | Part | Activity |
|---|---|---|
| 0:00–0:10 | Briefing | The premise; how the paper was made (six AI experts, an editor, a red team, a revision); what R1–R8 and the ceilings A0–A4 mean |
| 0:10–0:35 | **Part 1: Rules versus details** | Find where the first draft breaks its own rules |
| 0:35–0:55 | **Part 2: Ceilings** | Predict, then check, the automation ceiling for nine proposed AI tasks |
| 0:55–1:20 | **Part 3: Your city's tool** | Adapt one tool card to your city |
| 1:20–1:30 | **Debrief** | Compare with the AI panel; who holds the gains? |

## Part 1: rules versus details (25 minutes)

The first draft states its rules early and applies them later. Read the rules, then the details, and find where the details break the rules. Do not open the red-team review yet.

**Read first (the rules), in the first draft:**
- §2.2, the eight requirements adapted to money (R1–R8). R4, "a human path stays open", is non-negotiable.
- §2.4, the automation ceilings A0–A4.

**Then read (the details), in the first draft:**

| Passage | Where to find it |
|---|---|
| The hold rule in the Payments Due Process Act | §4.3, row L13 |
| The ceiling for the open instant rail | Annex A, card T17, line "Ceiling" |
| How the Constant Dollar Unit is published | Annex A, card T01, line "Holder and governance" |
| Using Brazil's URV as the model for the exit | §9.3, step 3 |
| What the trigger tiers switch on | Executive summary, recommendation 2 |

**For each passage, record:**

| Passage | Rule it breaks (or "none") | What could happen to a real person or firm | Your fix, in one sentence |
|---|---|---|---|
| | | | |

Each person reads with their lens. The team agrees one line per passage. Then the facilitator hands out the red team's findings (M1–M4 and M12) and the revised wording (Addendum B, §B5). Mark which findings you made, which you missed, and anything you found that the red team did not.

## Part 2: ceilings (20 minutes)

[agent_tasks.json](agent_tasks.json) lists nine AI uses that someone might propose during a high-inflation response. The SDK decides the highest automation tier each may use. It decides from the flags in the file, and someone has to set those flags.

1. **Predict.** For each task, write down the ceiling (A0–A4) you expect, using §2.4 of the paper and [AGENTIC_TOOLS.md](../../docs/AGENTIC_TOOLS.md).
2. **Run the check** from the repository root:

   ```bash
   ccw agent-check curriculum/lab-hyperinflation-preparedness/agent_tasks.json
   ```

3. **Explain every difference** between your prediction and the SDK's answer. For each one, decide whether your reasoning was wrong, the SDK's rule is too loose or too strict, or a flag in the file is wrong.
4. **Fix the flags.** At least one task is described with flags that make it look safer than it is. Find it, correct its flags, rerun, and record what changed.
5. **Compare with the paper.** The SDK gives a *ceiling*: the most a task may use. The revised paper sets stricter limits for some tasks. Find two, and say why a ceiling is not the same as permission.

## Part 3: your city's tool (25 minutes)

Choose one tool card from Annex A of the revised paper that a city or county could start without waiting for Congress. Some of these need a state law to work fully (the state and local statutes are in Annex F); say which.

- T03 Tax-receivable local credits
- T05 Cash and offline continuity, household kit and Rail-Off Day
- T06 Citizen price observatory
- T10 Neighbourhood provisioning commons
- T11 Navigator network

Adapt it to your city: Louisville, Kentucky, if you have no other. Fill in one card:

| Field | Your answer |
|---|---|
| Tool and city | |
| Holder: who governs it, under what published rules | |
| Legal basis in your state or city (or the gap) | |
| Human roles it creates or expands (the role question) | |
| The human path: how someone with no phone or account uses it | |
| R1–R8: score each P, Pt or F, with one reason for any Pt or F | |
| Automation ceiling, and the one task that must stay A0 | |
| When it switches on (Watch, Tier 1, 2 or 3) and how it ends | |
| Who pays, before and during the crisis | |
| What it must never become (name a watch-list item, W1–W13, in §7) | |

Use `ccw glossary` for terms you need, for example:

```bash
ccw glossary "Offline Resilience Parity"
```

## Debrief (10 minutes)

1. Compare your card with the panel's card for the same tool. What did you add that the AI panel missed? What did it have that you missed?
2. In Part 1, the worst errors were in the operational details, not the principles. Why might an AI panel, or a human committee, write good principles and then contradict them?
3. Who holds the gains: when the crisis ends, which institution in your city holds the tool, its data and its money?

## Deliverables

1. The Part 1 findings table, marked against the red team's findings.
2. The corrected task file and a note on each prediction that differed.
3. One completed tool card.

## Assessment (optional)

| Criterion | Strong work |
|---|---|
| Rule-conformance | Finds at least three of the five breaches and names the person harmed in each |
| Ceiling reasoning | Explains differences rather than reporting them; finds the mis-flagged task; distinguishes a ceiling from permission |
| Convivial design | Every Pt or F is explained; the human path works with no phone or account; at least one paid human role |
| Exit and holder | The tool has a named holder, a funder and an end date or exit rule |

## A 45-minute version

Run the briefing (5 minutes), Part 1 (25 minutes) and the debrief (15 minutes). Skip Parts 2 and 3, or set them as homework.

## A semester version: check the paper against primary texts

The paper's "Panel and method" note lists 14 groups of claims that rest on search summaries. Assign one to each student. Each reads the primary text (statute, regulation, court opinion or official release), records whether the claim holds, and proposes a correction. Good corrections can be offered back to this repository as pull requests (see [CONTRIBUTING.md](../../CONTRIBUTING.md)): the paper asks for exactly this human review.
