# Facilitator notes: the Red Sea window lab

Notes for running the [lab](README.md). The [worked example](simulation.md) is the model answer.

## Purpose

Participants practise three skills under pressure:
- separating positions from interests;
- mapping gaps honestly;
- asking the project's question of every instrument that seems promising: who holds it when the window closes?

The case is hard on purpose. Egypt and Sanaa disagree on recognition, on the war with Saudi Arabia, on the strait's islands and on Gaza. Each delegation is also split inside.

## Sensitivities

- **People from the region.** Some participants may come from Egypt, Yemen, Saudi Arabia or the Gulf, or have family in the war. Let them choose not to play a role, and never assign someone a role against their own community without asking.
- **No caricature.** Each side's role card states its positions in its own terms, as reported. Stop any player who turns a role into mockery, or sectarian or ethnic framing. The project's rule is the same tone and standard of evidence for both sides ([CLAUDE.md §4](../../CLAUDE.md)).
- **Name human costs on both sides plainly.** That includes:
  - deaths from strikes on Yemeni towns;
  - attacks on Saudi cities and shipping;
  - the detained UN staff;
  - hunger in Houthi-held areas.

  Do not assign moral verdicts that the sources do not support.
- **Legal context.** The United States designates Ansar Allah a Foreign Terrorist Organization. A classroom simulation is not material support. But do not invite real officials, record the session for any party, or present the lab as a channel. Participants who work with the region in real life should take legal advice before any contact.
- **Dated facts.** The brief is dated 31 December 2026 and rests on web-search summaries. If a participant knows a fact has changed or is wrong, record it and correct the case file. That is a good outcome.

## Running the session

- **Delegation preparation (20 minutes) matters most.** Insist that each delegation's three ministers argue with each other first. The internal splits produce the cross-table coalitions later.
- **Round 1.** Keep it short and let positions clash. Do not let the chair summarise too early.
- **Round 2.** This is where the lab is won or lost. The chair's question, "what would change at home?", should draw out:
  - revenue and premiums for E2;
  - accidental deaths and no permit regime for E3;
  - not trading Palestine for relief for S1;
  - visible relief for S2;
  - ports, fishers and spills for S3;
  - no precedent for reward by force for E1.
- **Round 3.** Expect E3 and S3 to clash over the HOCC. The teaching point is the difference between *reporting an incident* and *asking permission*. A relay that does the first is a service. One that does the second is a gate on a natural strait.
- **Injects.** Use them to show that the conditional items depend on parties outside the room. Inject 3 (the fishing cooperative) usually makes the ICRC item concrete.

## Answer points

**Gaps a good group finds.** Recognition; the war with Saudi Arabia; the islands and coast; the bans on Saudi ports and the HOCC; Gaza and the Iran war; detained UN staff; sanctions and banking.

**The structural gap.** Neither side can deliver what the other most needs. Cairo cannot commit Riyadh, and Sanaa's list of targets can grow overnight.

**Common interests, strongest first.**
- **No spill.** PERSGA and the Safer precedent already exist.
- **Return of fishers and seafarers.** The ICRC can hold it.
- **No accidental clash.** Sisi's "will not strike Yemen" is the opening.
- **Lower war-risk premiums.**
- **Travel for treatment and study.**
- **Verified incident records.**
- **"Littoral states govern the sea" is thin.** Both say it, but each counts the other's allies as outsiders.

**Ripe items in a good run.** Spill readiness through PERSGA, and safe return of fishers through the ICRC. Accept a different list if it is argued from interests and names a holder.

**What to refuse.**
- Any registration, fee or clearance at the strait, by anyone.
- Recognition traded for safe passage (Crisis-Window Capture).
- Escorts sold for revenue.
- Detained people or access to food used as bargaining chips.

## Common pitfalls

- **Solving the war.** Groups try to settle Yemen's war or the Iran war. Bring them back to what this table can carry.
- **Egypt concedes recognition** for a quick deal. Ask E1 what that teaches every armed group on every coast.
- **Sanaa players become cartoons**, or Egypt players become saints. Use the evenhandedness criterion in the rubric.
- **Ripe items without holders.** "The region will manage spill response" is not an answer. Ask which institution, with what money.

## SDK answer key

`ccw validate` should pass on the case file as given. When participants add a row, every `fact`, `held` or `faded` cell needs a source, and the outcome column must be `held`, `faded` or `unknown`.

`ccw agent-check` on [agent_tasks.json](agent_tasks.json):

| Task | Ceiling | Teaching point |
|---|---|---|
| Summarise open-source reporting, with citations | A2 | The foreign-ministry profile's highest tier for real work |
| Flag AIS gaps and spoofing for an incident log | A2 | Useful to both sides only if neither controls the log |
| Role-play the six ministers on synthetic briefs | A4 | Sandbox only. This is how the worked example was made. Never use it to predict real ministers |
| Draft the chair's non-paper | A2 | A reserved decision: the chair writes the final text |
| Translate the confidential record on a commercial chatbot | A0 | Confidential data cannot go to foreign commercial hosting; R6 flag |
| Send incident notices to ships on the relay's behalf | A1 | A tool not drilled before the window is capped at A1; sending is irreversible, so a person sends in any case |
| Score each minister's sincerity from video | A0 | **The trap.** The SDK refuses it because of where it would run. Move it to a sovereign cloud and the SDK allows A1. Refusing it outright, because inferring sincerity from faces and voices is unreliable and intrusive, is a human judgement |

## Variations

- **Add Riyadh and Aden** as two more delegations, for 9 or 12 players. The conditional list changes most.
- **A semester version.** Each team builds a full case file with primary sources: UN Security Council records, PERSGA documents, the canal authority's monthly figures, statements by each side. It then reruns the session at the next date a ceasefire is announced or collapses.
- **Human-only and AI-assisted teams.** One team uses AI only within the `agent-check` ceilings; another uses none. Compare their analyses in the debrief.
