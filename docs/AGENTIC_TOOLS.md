# Agentic tools: if, when and how

An **agentic tool** is any AI system that does more than answer a single question: it searches, drafts, runs several steps, or takes actions in other systems. This guide sets out when such tools belong in the methodology, how far they may go, and what controls come with each step. The rules are implemented in `ccw/agentic.py`; run `ccw agent-check tasks.json` to apply them to your own list of proposed uses.

The starting point is this repository's own position (CLAUDE.md §2): AI is neither convivial nor manipulative by nature. The same model can be either, depending on who holds it, where it runs and whether its use is optional. So the question for each step is never "AI or no AI" but **which tier, for which task, decided before the window opens.**

## The five tiers

| Tier | Name | What the agent may do | Controls that come with it |
|---|---|---|---|
| A0 | No agent | Nothing. Humans only. | Record that the step ran without agentic tools, and why. |
| A1 | Retrieve and summarize | Read-only work on public or cleared sources. | Every claim cited and dated; a person checks citations; query and output log kept. |
| A2 | Draft and analyze | Drafts, comparisons, checklists, translations. | A named reviewer approves every output before anyone relies on it; drafts labelled; provenance log (model, version, where it ran, prompts, sources). |
| A3 | Act with approval | Bounded actions inside the team's own systems. | Per-action approval; every action logged and reversible; a kill switch; the task can still be done without the agent. |
| A4 | Autonomous in a sandbox | Runs exercises and simulations end to end. | Public or synthetic data only; no live systems or outside parties; outputs labelled as exercise material. |

The tier is a **ceiling**. A team can always choose less.

## If: four conditions before any agentic use

Use an agentic tool for a step only if all four hold:

1. **The step can still be done without it.** If not, the tool has become a radical monopoly over that task. Build the fallback first (Offline Resilience Parity). Until then the policy limits the tool to read-only use.
2. **A person who knows the subject can check the output.** If nobody can tell a good draft from a bad one, the agent's work cannot be reviewed, so it cannot be relied on.
3. **The data and the hosting are cleared for each other.** Classified material never goes to an agent outside an accredited system. Personal and confidential data stay on local open models or sovereign hosting. Data does not cross a border without a signed legal basis.
4. **The step is not a decision reserved to a person.** Agents may prepare decisions on scope, consent, negotiation positions, readiness scores, rights and benefits. They do not make them.

## When: the timing rule

| Period | Stages | What agentic tools are for |
|---|---|---|
| Ordinary time | S1–S5 | Try tools here, measure them against human-only work, and **drill** the ones you plan to use during a crisis, with their fallback running. |
| During the window | S6 | Only tools that were approved and drilled in Stage 5. Nothing new is introduced while people are disoriented. This is Shock-Doctrine Symmetry applied to tools. |
| After the window | S7–S8 | Monitoring, drafting the after-action review, portability tooling. Routine maintenance actions may go to A3 with per-action approval if drilled. |

The crisis rule is the most important one in this guide. A crisis moves authority to whatever is ready. An agentic system introduced mid-crisis can become a radical monopoly before anyone has consented to it. The policy therefore caps any undrilled tool at A1 while a window is open.

## How: default ceilings by stage

Ceilings for real work, per profile (generated in [METHODOLOGY_REFERENCE.md](METHODOLOGY_REFERENCE.md)). Where two tiers appear, the second applies to a tool approved and drilled in Stage 5.

| Stage | Suitable uses | Never |
|---|---|---|
| S1 Mandate and convening (A1) | Summaries of public legal texts and prior mandates; translated background | Deciding scope, authority or who counts as a stakeholder; contacting stakeholders |
| S2 Window mapping (A2) | Literature and news scans with citations and dates; first-draft case files; cross-checking figures | Publishing a case without line-by-line verification; moral verdicts the sources do not support |
| S3 Pre-stack audit (A2) | Pre-filling the readiness checklist from documents; gap-list drafts; reviewing public specifications | Assigning final scores; probing live systems |
| S4 Convivial design (A2; A4 in a sandbox) | Design options; tabletop simulations on synthetic data; second reader on the convivial test | Choosing the design; real personal data in simulations |
| S5 Consent and pre-positioning (A2) | Statute and charter drafts for counsel; drill scenarios; translated consent material | Obtaining consent; negotiating with counterparties or foreign governments; signing or filing |
| S6 Window activation (A1; drilled up to A3) | Situation summaries from verified feeds; drilled operational tools with fallback running | Untested tools; gating access to aid, benefits or appeal; speaking for the government |
| S7 Hold and maintain (A2; drilled up to A3) | Monitoring and anomaly flags; routine maintenance with per-action approval | Removing members or cutting services automatically; judging alone whether gains held |
| S8 Exit and learning (A2) | Case-pack drafts and translations; portability tooling tested on synthetic data | Releasing without sign-off; moving people's data without consent |

### Factors that lower the ceiling

The policy starts from the stage ceiling and lowers it for each factor that applies:

| Factor | Effect |
|---|---|
| Classified data | A0 |
| Personal or confidential data | A2 at most; A0 on public-utility or foreign commercial hosting |
| Foreign commercial cloud | A1 for public material; A0 for anything else. Flags requirement 6 (held in common). |
| Hosting not cleared by the profile | A1 for public material; A0 otherwise |
| Cross-border data without a signed basis | A0 |
| Touches a person's rights, benefits or appeal | A2; A0 if no human path exists. Flags requirement 4. |
| Decision reserved to an official, negotiator or court | A2 |
| Irreversible external effect (send, publish, sign) | A2: a person does it |
| Reversible external effect | A3 |
| Crisis window open, tool not drilled | A1 |
| Task cannot be done without the agent | A1. Flags requirement 3 (radical monopoly). |

### Hosting, in order of preference

1. **Local open-weights models** on hardware the team controls. This is the arrangement CLAUDE.md §2 says can be convivial: owned device, offline, optional.
2. **Sovereign or public-utility hosting** under the jurisdiction's law, governed openly and funded for upkeep.
3. **Foreign commercial clouds**, for public material only. They sit behind a chokepoint that someone else controls.

## Procuring or building an agentic tool

Before adopting a tool, run it through the eight convivial requirements (`ccw.illich.evaluate_ai`) and record each failure by name:

1. Anyone can use it (affordable, offline-capable, no account).
2. The user sets the purpose.
3. It stays optional.
4. A human path stays open.
5. It builds competence.
6. It is held in common.
7. It can be inspected.
8. It amplifies no one by default.

A tool that fails any of these is a manipulative tool, however useful. That can still be acceptable for a bounded task. Write down which requirement fails, why the team accepts it, and what would trigger replacing it.

## Provenance log: minimum fields

For every A1–A3 use, keep: date; stage; task; model name and version; where it ran; who ran it; inputs and sources; output location; reviewer and decision; any action taken and how to reverse it.

## Disclosure

This SDK and its documents were drafted with Claude, a centrally operated model. Following CLAUDE.md §2 point 5, outputs about AI governance should say when such a model assisted, because its operator has a stake in the outcome. The policy adds this disclosure automatically when a task is flagged `analyses_ai_governance`.

## Worked examples

From `ccw agent-check ccw/data/templates/agent_tasks.json --profile domestic_national`:

| Stage | Task | Ceiling | Main reason |
|---|---|---|---|
| S2 | Scan news and statistics for analogous windows | A2 | Stage default |
| S3 | Pre-fill the readiness checklist from internal budget documents | A2 | Stage default; internal data on sovereign hosting |
| S4 | Tabletop simulation on synthetic data | A4 | Sandbox |
| S5 | Draft trigger-statute language for counsel | A2 | Reserved decision: the agent prepares, counsel decides |
| S6 | Triage requests for emergency aid | A1 | Rights-affecting, personal data, and not drilled during an open window |
| S6 | Situation summaries, drilled in Stage 5 | A3 | Drilled operational tool |
| S7 | Send renewal notices to co-op members | A2 | Irreversible external effect: a person sends |
| S2 | Summarize AI-governance proposals with a frontier cloud model | A1 | Foreign commercial cloud, public material only; disclosure required |

Under the foreign-ministry profile the drilled S6 tool stays at A1, because the profile caps window activation there.
