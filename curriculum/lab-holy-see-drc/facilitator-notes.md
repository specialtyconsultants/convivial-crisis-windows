# Facilitator notes: the Holy See–DRC window lab

For the facilitator only. Read with the [handout](README.md), the [role cards](role-cards.md) and the [worked example](simulation.md).

## Purpose

The [Red Sea lab](../lab-egypt-yemen-red-sea/README.md) teaches the basic moves: separate positions from interests, find the gaps, grade common interests. This lab adds three harder ones:

1. **Many ministries.** Each delegation disagrees with itself as much as with the other side. Participants must see that an instrument can be ripe across the table and still blocked inside one delegation (oil, D4 against D5).
2. **A party that wants to facilitate.** The Holy See has interests of its own, and it would like to help de-escalate. Can it do both? The worked example's answer is "only on humanitarian questions, and only with the ICRC".
3. **The vernacular domains.** The most durable gains sit in domains no ministry maps: burial, names, samples, rumours, the volcano, sacred objects, the forest edge. The lesson is to find who already holds each before proposing anything new.

## Sensitivities

- **Religion.** Some participants will be Catholic, some of other faiths, some of none. The lab treats the Holy See as a sovereign actor with interests, not as a moral referee. Do not let the room make the Church the "good side" or the state the "bad side". The worked example names the Church's institutional interests (the Framework Agreement, its own status) and its monopoly risk (where a church clinic is the only clinic) as plainly as the state's.
- **The survivors' counselling question.** WHO advises male Ebola survivors to practise safer sex for 12 months, or until two negative semen tests. The Church's teaching on contraception is well known. The lab raises this because a real session could not avoid it. Handle it as a design question (how can a church-run facility keep a path open to information it does not endorse?), not as a debate about doctrine. H2's answer in the worked example is a fictional position, not Church policy.
- **The constitution.** It is deliberately off the agenda, and H4 is instructed to raise it anyway. Let the moment happen. Then ask the room what the guardrail implies for a referendum held during an epidemic and a war. The lab takes no position on the referendum itself.
- **AFC/M23 and Rwanda.** They are absent, and the government delegate calls M23 "backed by a neighbouring state". AP reporting says the same; Rwanda's own account is not checked in this lab. Keep the room's language to what sources support, and make sure the human cost on all sides is named.
- **Ebola is a live emergency.** Some participants may have family in the affected provinces. Allow them to opt out of the burial inject.
- **The Church is not one actor.** The Holy See, the nunciature, CENCO and Caritas differ, and the lab depends on that. Correct anyone who writes "the Vatican said" about something CENCO said.

## Running the session

- **Seat the delegations facing each other**, with the rapporteur at the end. CENCO sits with Rome but slightly apart.
- **Timekeeping.** Round 1 runs long with nine speakers. Hold each to two minutes, or give each delegation six minutes in total for Round 1.
- **Inject 1 (the AFC/M23 pass)** is the Red Sea lab's HOCC problem in a new form: passage made conditional on an armed authority's permission. If the room does not see the parallel, point it out.
- **Inject 3 (consultation in French only)** tests the two-way pledge minutes after it is made. It works best if D5 is surprised.
- **Inject 4 (the funeral)** moves burials to the top. Watch whether anyone proposes more enforcement instead of more presence.
- **Inject 5 (the volcano)** is for the debrief: whose warning counts in a city held by an armed group? It has no tidy answer.
- **For a smaller group** (six or seven), merge D3 into D2, D5 into D4 (one minister with an internal conflict), and H3 into H1.

## Answer points

A strong analysis should reach most of these:

1. **The ripe items are procedural.** They are a published pay schedule with an appeal route, parish records accepted as evidence, a marked grave, and a consent clock stopped. Each is a procedure people can invoke themselves: Illich's recovery of legal procedure.
2. **Burial is the clearest vernacular domain.** A specialist team with a monopoly on burial removes a community's capacity to bury its dead. Illich calls this cultural iatrogenesis in *Medical Nemesis*. Presence (a faith leader, a named family witness, a marked grave) restores part of that capacity without touching the body. Enforcement does not.
3. **Shadow work holds the response together.** Unpaid health workers and parishes paying staff from collections keep it running. That is the project's recurring finding: gains fade without a recurring funding line.
4. **The guardrail cuts both ways.** The state should not zone the corridor or award blocks during the pause. The Church should not settle its own status or use relief for religious messaging. A good group notices that the pledge the table signed is narrower than the guardrail, because it leaves the referendum out.
5. **"Hands off the Congo" is a thin common interest.** Francis's words are claimed by both sides for different targets. D4's own licensing is extraction too.
6. **Neither side controls the parties whose consent matters most.** AFC/M23 controls passage in much of the east. Creditors control the money for the peatlands. WHO's member states control benefit-sharing. The structural gap is capacity, not willingness.
7. **Who holds the gains?** The health zones and the DRC Red Cross, civil registrars, parishes and their registers, the ICRC, communities in the corridor. Each existed before the pause.

## Common pitfalls

- **Treating the Church as neutral by definition.** It is a party with interests, and its delegates say so.
- **Treating "formalise" as "protect".** Proposals such as a church ID card, a biometric registry or a traceability platform enclose the vernacular domains they claim to protect.
- **Letting the volcano, samples or objects become exotic extras.** They belong in the analysis. Each has a holder, an enclosure risk and human roles.
- **Forgetting the absent.** Protestant, Kimbanguist and Muslim communities, Indigenous peoples, health workers and the displaced have no seat. A strong deliverable names who should have been in the room.

## SDK answer key

`ccw validate` should pass on the case file as given. Two rows (oil and cobalt) are labelled as policies taken during the crisis, not crises, as the project's rules require. When participants add a row, every `fact`, `held` or `faded` cell needs a source, and the outcome column must be `held`, `faded` or `unknown`.

`ccw agent-check` on [agent_tasks.json](agent_tasks.json):

| Task | Ceiling | Teaching point |
|---|---|---|
| Summarise open-source reporting, with citations | A2 | The foreign-ministry profile's highest tier for real work |
| Map public satellite data on Nyiragongo | A2 | Public data, shared on both sides: a maintenance commons |
| Role-play the nine delegates on synthetic briefs | A4 | Sandbox only. This is how the worked example was made. Never use it to predict real delegates |
| Draft the rapporteur's joint note | A2 | A reserved decision: the rapporteur writes the final text |
| Translate community feedback logs on a commercial chatbot | A0 | Personal data (names of the dead) may not go to foreign commercial hosting |
| A chatbot as the only way to report a case or call a burial team | A0 | No human path for a rights-affecting task: radical monopoly. The SDK refuses it even on a sovereign cloud |
| Send Nyiragongo evacuation alerts to phones | A1 | The foreign-ministry profile caps the window stage at A1. Sending is irreversible, so a person sends |
| Rank Ebola contacts for quarantine from phone metadata | A1 (A2 under `domestic_national`) | **The trap.** The SDK allows it because it was drilled and a health officer approves. But phone metadata can show who spoke to whom across the line, including priests and nurses in Goma. Consent is absent, and the task replaces contact tracers' judgement (overprogramming). Refusing it is a human judgement the SDK leaves to people, as the project intends |

## Variations

- **Add AFC/M23 and the ECC** as two more delegations, for 13 or 14 players. The conditional list changes most.
- **Add an Indigenous peoples' delegation** with the right to veto any corridor item. Watch whether D5's consent process survives.
- **A semester version.** Each team builds a full case file from primary sources: WHO situation reports, UNHCR data, the decree texts, CENCO and government statements, the Doha communiqués. It then reruns the session when the pause ends or is extended.
- **Human-only and AI-assisted teams.** One team uses AI only within the `agent-check` ceilings; another uses none. Compare their analyses in the debrief.
