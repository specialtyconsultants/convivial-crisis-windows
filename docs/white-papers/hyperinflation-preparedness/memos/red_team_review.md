# Red-team review of the hyperinflation-preparedness white paper

*Reviewer memo · Convivial crisis windows project · 31 December 2026*

> **Status.** Hostile but fair review of [WHITE_PAPER.md](../WHITE_PAPER.md) (1,458 lines, about 27,500 words), read against the six memos in this folder and the project framework ([CLAUDE.md](../../../../CLAUDE.md), [GLOSSARY](../../../GLOSSARY.md), [AGENTIC_TOOLS.md](../../../AGENTIC_TOOLS.md), [GOV_AI_CATEGORY_AUDIT.md](../../../GOV_AI_CATEGORY_AUDIT.md)). Written by Claude in three voices: a sceptical mainstream monetary economist, a constitutional and financial-regulation lawyer, and a civil-liberties and consumer advocate who takes Illich seriously. This memo finds problems; it does not rewrite the paper. Like the paper, it rests on web-search result summaries, because direct page reads were refused in this environment. Each fact-check verdict below should be read with that limit in mind. No human has reviewed this memo.

**Item codes.** M = must fix before publication; S = should fix; C = consider; F = fact-check row; D = memo content the paper dropped. Locations give the paper's section, table row or tool card, and quote the sentence where it matters.

---

## Verdict

**Publishable after fixes: yes, as a clearly labelled hypothetical preparedness paper. Not before the Must-fix list is done.** The paper is careful in ways most policy papers are not. It separates findings, judgements and proposals. It has an honest status box, an honest limits section (§11) and a refusal list (§7) with real evidence. Its central message is sound and well supported: most protective tools are already legal, limits fixed in dollars bind first, and nothing should be coercive by trigger. All 11 distinct relative links resolve, and the memo section references I checked are accurate (monetary §2.4 and §2.7; households §2.1, §2.4 and §5; banks §2.1). The arithmetic I checked is right: 3.8 years, 73%, −9%, 15.9% and 70.4%, 12,875%, 1/165, the 5.51% I-bond formula, the nine-fold phantom gain, US$295 million, about six months and about a week.

**The three biggest problems.**

1. **In the places that matter most, the paper breaks its own rules.** It lets machines hold people's money for up to 48 hours (M1). It caps irrevocable FedNow settlement at A3, a tier reserved for reversible acts (M2). It gives a citizen consortium a veto over the CDU while saying the consortium has no legal role (M4). It refuses forced conversion (W1), yet proposes as its exit the URV, whose wage conversion was compulsory by statute (M3). It says the trigger switches on "only protections" while Tier 2 indexes people's tax debts (M12). The convivial reader will find these first.
2. **Several load-bearing legal and factual statements are wrong, unverified when they could be checked, or out of date.** The Fed's net income has been positive since March 2026; the paper's own source says so (M5). There is no for-cause protection for the BLS commissioner that could "survive" anything (M6). The for-cause clause in 12 U.S.C. §242 is easy to verify (M7). The GENIUS Act is enacted but not yet in effect (M8). The paper describes nonbank access to FedNow in two incompatible ways (M11). It omits the 2025 repeal of the CFPB's payment-app supervision rule and the 2026 multistate Cash App settlement, although T13 and L12 lean on the CFPB (M13).
3. **The economics is thinnest where a sceptic will press hardest.** Nothing is costed, and the executive summary does not say so (S28). The objection that indexation entrenches inflation is "answered" by assertion (S3). Faster indexation has a large fiscal cost, borne exactly when the fiscal anchor matters most (S4). Declaring a tier carries a signalling risk (S5). Agencies may lack the capacity to deliver (S6). Moral hazard (S7), federalism (S8) and the "loaded gun" of a Tier 3 expedited procedure (S9) are barely addressed. And the paper is long: about 5,200 words of Annex B repeat §3 almost verbatim (C1).

---

## Must fix

**M1. Automated holds of up to 48 hours contradict the paper's own human-path rule.**
- *Location:* §5.4 guardrail table ("human review of any hold over 48 hours"); L13 ("human review of holds over 48 hours"); §6.2 rows T15 ("Fraud models flag only; a person decides any hold over 48 hours") and T17 ("A0 holds over 48 hours"); Annex A cards T13, T15 and T17; §8 step 12 ("a person decides any hold over 48 hours"). The wording comes from the convivial-tools memo (lines 293, 338 and 393).
- *Problem:* each phrasing implies that a model, or a firm's automatic system, may hold a person's money for up to two days with no human decision. That contradicts:
  - §2.2, where R4 fails on "automated holds or cut-offs";
  - §2.3 ("account holds and freezes" stay human);
  - §6.1 ("Nothing that takes from a person is automated");
  - §9.2 ("every reduction, hold and exclusion is decided by a named person");
  - W5 ("A0 for any adverse action");
  - CAT-07 in GOV_AI_CATEGORY_AUDIT.md (flags only; every finding human; score residents last, if ever).

  For a person living paycheck to paycheck at 50% a month, 48 hours is a long time.
- *Fix:* decide openly, and use one wording everywhere. Recommended: **account-level holds are always placed by a named person; a model may only flag.** If instant-payment fraud really needs an automatic pause, name it as an R4 exception, as the paper does for T15's R6 failure. Limit it to a single transaction, not an account, for a few hours at most. Require instant notice with reasons, a phone route, release on request pending review, and a person's confirmation within the window. Log and publish the count. Then change the T15 and T17 ceilings, L13 and §8 step 12 to match.

**M2. "A3 settlement if drilled" breaks the project's automation ceilings.**
- *Location:* §6.2 row T17 ("A3 settlement if drilled"); Annex A T17 ("A3 for settlement, if drilled"); §8 step 11 ("A3 Act with approval, if drilled"); §8 overall ceiling ("A2, with A3 only for drilled settlement").
- *Problem:* FedNow and RTP settlement is final and irrevocable, an irreversible external effect. AGENTIC_TOOLS.md caps those at A2 ("Irreversible external effect (send, publish, sign) | A2: a person does it", line 66). A3 requires "every action logged and reversible" and covers bounded actions "inside the team's own systems" (line 14). §2.4's third rule says "a person performs every irreversible external act". Settlement is also deterministic processing, not an AI agent. This is the category error §2.4's first rule avoids for the CDU ("automation is not AI").
- *Fix:* in T17 and step 11, write "None needed (deterministic settlement software, not AI); A2 for fraud flags; no AI-initiated payments". Make the §8 overall ceiling A2 with no exception.

**M3. The proposed exit uses the compulsory conversion that W1 refuses.**
- *Location:*
  - W1 ("Forced conversion of deposits or contracts at a set rate … **Refuse**");
  - §9.3 step 3 ("The CDU can serve as the bridge unit, as Brazil's URV did, with wages converted at their average real value");
  - T08 ("Brazil's conversion of wages at their four-month average");
  - §4.2 Tier 3 ("an exit plan in the URV style");
  - §1.3 (Brazil 1994 as a durable exit);
  - §11 ("Whether Brazil's URV contract migration was strictly voluntary; the primary text needs reading");
  - Panel and method, item 13.
- *Problem:*
  - Lei 8.880, art. 19, converted wages into URV by law on 1 March 1994 ("Os salários dos trabalhadores em geral são convertidos em URV no dia 1º de março de 1994"). The laws memo says so (line 37: "converted wages compulsorily at their average real value … and no worker could receive less than in February").
  - When the real was launched, all cruzeiro-real amounts were converted by law. That is the reviewer's general knowledge and was not re-searched.
  - The banks memo says the opposite (line 101: "contracts moved over voluntarily"). §10 never records this disagreement.
  - So the paper's exit rests on a compulsory, value-preserving conversion of the kind its headline refusal appears to ban. A hostile reader will call this a contradiction. A careful one will say the paper hid the one place where compulsion is unavoidable.
- *Fix:*
  1. Record the memo disagreement in §10.1 and resolve it from the statute text (F35).
  2. Reword W1 to target *confiscatory* conversion, meaning conversion that cuts the real value of deposits or contracts (Collor, the corralito, Ecuador, SI 33).
  3. Add one sentence: any currency reform or de-indexation at exit is compulsory by nature. It must come by a new Act with a value-preservation rule (average real value, with a floor at the prior nominal wage, as in art. 19), notice, judicial review and an end date.
  4. Update §11, Panel item 13 and the executive summary to match.

**M4. The CDU "must match" rule gives the citizen observatory a veto that §4.2 says it does not have.**
- *Location:* §6.3 T01 ("published only when Treasury, Fed and observatory values match"); Annex A T01 governance ("it is published only if all three match"); §8 step 4 ("three mirrors must match"). Compare §4.2 fallback rule 4 ("The citizen observatory and Federal Reserve staff estimates are published cross-checks, not legal values") and the §10.1 item 4 resolution.
- *Problem:* if publication waits for a match, a voluntary consortium and the Fed each hold a de facto veto. An outage at any one of the three stops the legal unit, which is a single point of failure in a tool built for crises. The paper also never says what the observatory computes. If it recomputes the statutory formula from official CPI, it is an arithmetic mirror. If it uses its own prices (T06), it will almost never match.
- *Fix:* Treasury publishes the statutory value on time every day. The Fed and one outside mirror recompute the *same* formula from the *same* official inputs. A mismatch triggers a published discrepancy notice and a correction within one working day; it does not halt publication. The observatory's own price series stays a cross-check for the Index Integrity Panel only.

**M5. "The Fed's interest costs have exceeded its income since September 2022" is out of date, and the paper's own source says so.**
- *Location:* §3.1 key findings and Annex B.1, first bullet.
- *Problem:* the Fed's November 2026 balance-sheet report, the source the paper cites, says consolidated net income has been positive since March 2026. The deferred asset fell from US$244 billion on 25 March 2026 to US$233 billion on 30 September 2026, and about US$7.4 billion was remitted to the Treasury between 25 March and 30 September (F6).
- *Fix:* "exceeded its income from September 2022 until March 2026; net income has been positive since, and the deferred asset fell to US$233 billion by 30 September 2026."

**M6. There is no for-cause protection for the BLS commissioner that could "survive *Slaughter*".**
- *Location:* §11, legal points ("whether for-cause protection for the BLS commissioner survives *Slaughter*"); L5 (Title 29); the monetary memo's related speculation.
- *Problem:* 29 U.S.C. §3 gives the commissioner a four-year term "unless sooner removed", with no for-cause standard (F9). The August 2025 firing (§1.1) was therefore within the statute. After *Slaughter*, adding for-cause protection to a single-headed executive statistical office would likely be struck down. So L5 cannot rely on removal protection.
- *Fix:* state plainly that the commissioner serves at the President's pleasure. Rebuild L5 on what survives *Slaughter*: a statutory release calendar and duty to publish, open methods and microdata, outside audit, shutdown continuity, protection for independent publishers, and independent replication (T06). Ask counsel whether members of a multi-member Index Integrity Panel can be protected at all (see S1).

**M7. §242 is marked "unverified", but its for-cause clause is easy to check.**
- *Location:* L4 ("Removal clause (12 U.S.C. §242, unverified)"); the Annex B.1 table row "Statutory removal procedure for governors"; §11 ("the current text of … §242"); Panel and method, item 6.
- *Problem:* §242 says governors serve 14-year terms "unless sooner removed for cause by the President". The US Code and the Fed's own copy of Federal Reserve Act §10 both carry it (F8).
- *Fix:* quote the clause and drop "unverified" everywhere. This also sharpens L4. The statute already says "for cause"; what it lacks is a definition and a procedure, and that is what L4 would add.

**M8. The GENIUS Act is described as if it were already in force.**
- *Location:* §5.1, Stablecoins ("The GENIUS Act (July 2025) requires one-to-one reserves …"); Annex B.4 ("payment stablecoins must be backed one-to-one"); §5.2 row "Dollar stablecoins | None: dollars by law"; L13 ("including GENIUS Act orders").
- *Problem:* Public Law 119-27 was signed on 18 July 2025. Its main issuer provisions take effect on the earlier of 18 months after enactment (18 January 2027) or 120 days after final rules. Regulators missed deadlines, and rules were still being finalized in late 2026 (F21). On the paper's date, the regime is enacted but not yet effective.
- *Fix:* "enacted in July 2025; its main requirements take effect by 18 January 2027". Date each GENIUS claim.

**M9. The roadmap drops four of the nine top recommendations.**
- *Location:* §9.1, Wave 2 federal priority list, against the executive summary's top recommendations.
- *Problem:* the Wave 2 list omits:
  - L7 and L8 (recommendation 4, faster indexation and formula limits);
  - L14 (recommendation 5, no single-rail public payments);
  - L19 (recommendation 3, debt-limit reform);
  - L2, the household safeguard that T16 and the Wave 1 mortgage guidance depend on.

  L17 (recommendation 7) appears only as a "budget line" in Wave 3, and §9.4 also omits L7, L8 and L14. A reader who follows the roadmap would never pass the indexation acceleration the paper ranks fourth.
- *Fix:* add L2, L7, L8, L14, L17 and L19 to Wave 2, or say why each waits, and align §9.4.

**M10. The I-bond proposal says two different things, and the 2007 rule is misdescribed.**
- *Location:* the executive summary, recommendation 8 ("Act now where no law is needed: … a higher I-bond cap by rule"), and §3.2 "Available now" ("raise the I-bond cap by rule"). Compare §3.6 ("Raise by rule at Tier 1 (L16)"), L16 ("Raise the I-bond cap at Tier 1"), the Tier 1 list, and §9.1 ("draft a rule raising the I-bond cap at Tier 1").
- *Problem:* is the cap raised now, or drafted now and raised at Tier 1? The executive summary and the body disagree. Separately, "a 2007 rule cut it from US$30,000 to US$5,000" (§3.2) is imprecise. The change was announced on 3 December 2007, took effect on 1 January 2008, and applied per series and per form, with paper and electronic bonds counted separately (F15).
- *Fix:* pick one. Recommended: draft now, effective at Tier 1. Correct the dates and the per-form detail. Address the R8 problem in S16 at the same time.

**M11. Nonbank access to FedNow is described in two incompatible ways.**
- *Location:* L12 ("FedNow and RTP access for licensed wallets"); the executive summary, recommendation 6; §5.5 ("opens public rails to every licensed wallet, domestic or foreign"); T17 ("join directly or through sponsor banks"); against §10.1 item 14 ("nonbanks join FedNow through sponsor banks").
- *Problem:* sponsor-bank access needs no new law, but it leaves banks as gatekeepers, which is an R8 issue. Direct access for nonbank wallets would change who may use Federal Reserve services. In the reviewer's understanding, that is tied by statute to depository institutions; counsel should confirm. It is also the kind of "new non-monetary job" the monetary memo warns could weaken the Fed's legal shield. "Domestic or foreign" wallets on FedNow adds sanctions and anti-money-laundering questions the paper does not discuss.
- *Fix:* choose one model and use it everywhere. Recommended: sponsor-bank access now, plus a statutory duty on sponsors to offer access on published, non-discriminatory terms; direct access only by a later Act. Drop "or foreign", or justify it.

**M12. "Switches on only protections" is an overclaim.**
- *Location:* the abstract ("a tiered trigger statute that switches on only protections"); the executive summary, recommendation 2 ("The tiers switch on only a closed list of protections"); §10.1 item 6 ("triggers switch on only protections and offers"); T12 ("never compulsion").
- *Problem:* the closed lists also contain burdens:
  - Tier 2 fixes "tax debts … in CDU until paid", which raises what people owe in dollars;
  - L7 updates withholding;
  - L9 may raise or lower tax;
  - a "domestic highly-inflationary reporting standard" binds firms;
  - L2 voids private "short-period clauses" 24 months after the trigger ends;
  - L10 and Tier 1 impose cash-acceptance duties;
  - T05 makes the drill mandatory for institutions.

  Some of these are good policy. But indexing a tax debt is a "decision that takes something from a person" (§2.3), and the paper's flagship claim is not literally true.
- *Fix:* say "protections, plus a short list of revenue and compliance measures", and name them. Give each notice, hardship review by a person, and appeal. Alternatively, move tax-debt indexation and the L2 voiding rule to the list that needs a new Act.

**M13. The paper leans on the CFPB and §1033 while omitting the developments that weakened them.**
- *Location:* §5.1, Enforcement; T13 legal basis ("the CFPB is a partial authority today"); L12 ("Dodd-Frank §1033"); the §5.4 portability guardrail.
- *Problem:* three omissions.
  1. S.J. Res. 28 (Public Law 119-11, 9 May 2025) nullified the CFPB's larger-participant rule for payment apps (F20). The fintech memo reports this (line 90); the paper drops it.
  2. The fintech memo says the §1033 data-portability rule is blocked (line 147). The paper cites §1033 as the provision affected without saying so.
  3. On 8 July 2026, state attorneys general announced a further US$45 million multistate settlement with Block over Cash App, which reportedly requires the CFPB's redress to be honoured (F19).

  Together, these change who would enforce the T15 guardrails. Today that is mostly the states, not a federal supervisor.
- *Fix:* add all three facts. Say in T13 and L12 that federal supervision of large payment apps is weaker than in 2024 and that portability needs new law, not §1033.

---

## Should fix

**S1. The Index Integrity Panel is the linchpin of the trigger scheme, yet its governance is left open.**
- *Location:* §4.2 Certification; T12; §11, open question 1.
- *Fix:* sketch at least one design. Make it multi-member, with staggered terms and mixed appointing authorities: for example, nominees from the Comptroller General, BLS, BEA, the Fed and a professional statistical society. Set a quorum, publish reasons and dissents, and add a judicial-review route. Say that M6 limits any removal protection. Define the "trigger auditor" and the "citizens' review panel", which T12 and §8 name but never describe.

**S2. The fallback rule does not cover a missing *base* month.**
- *Location:* §4.2, "The named fallback index".
- *Problem:* the rule covers a current month that is late. October 2025 shows the other failure: the index exists now, but the comparison month is missing. That broke the October 2026 12-month change (F11), and it will break the 36-month test for October 2028. "Three consecutive releases" (Watch and Tier 1) also has no rule for a release with no 12-month change.
- *Fix:* add a base-month rule: use BLS's imputed or official index where one exists, or else the PCE-based substitute. Add a rule for counting consecutive releases across a gap.

**S3. The inertia objection is "answered" by assertion.**
- *Location:* §10.1 item 5; §4.1 rule 4.
- *Problem:* quarterly COLAs at Tier 1, monthly ones at Tier 2 and a daily CDU are backward-looking indexation, the mechanism a mainstream economist blames for Brazil's "inertial inflation". The laws memo (line 84) and the banks memo (line 100) describe that history; the paper does not. Chile, the paper's model, lived with high inflation for years under the UF. The paper gives no evidence either way.
- *Fix:* add a short evidence paragraph covering both sides. Name the design levers that limit inertia:
  - permitting rather than mandating private wage indexation (already proposed);
  - a de-indexation schedule written into the same Act (already proposed);
  - index choice. The convivial-tools memo (line 415) notes that Belgium's health index excludes fuel, tobacco and alcohol. That matters when energy is up 13.9% (§1.1). The paper dropped it.

**S4. The fiscal cost of faster indexation is never stated, even roughly.**
- *Location:* §11, Costings; T09; L7; T02; L16.
- *Problem:* the reviewer's own arithmetic, a labelled estimate rather than a sourced finding, assuming continuous inflation and ignoring data lags:
  - at 15% a year, moving from annual to quarterly indexation raises the average real value of every indexed payment by about 5%;
  - at about 80% a year (the Tier 2 monthly test), moving from annual to monthly raises it by about 29%.

  This is the right protection for beneficiaries. But it widens the deficit at the moment the paper says the fiscal anchor is the cure (§1.3, finding 2). The Treasury CDU note (T02), a higher I-bond cap (L16) and an indexed deposit-insurance cap (L8) add contingent costs.
- *Fix:* state the trade-off in §3 and §10, give an order of magnitude, and link L7 to L19, so that faster indexation sits inside a certified fiscal path.

**S5. Declaring a tier is itself a signal.**
- *Location:* §4.2, "Why this scheme" ("false alarms cost little when nothing coercive switches on").
- *Problem:* a sceptic will say an official "inflation emergency" certification tells markets and households that the anchor has slipped. It could speed up the flight from money the paper fears.
- *Fix:* acknowledge the risk. Consider neutral naming ("indexation stage 1" rather than "emergency"), communication rules, and certification by statisticians rather than political officials.

**S6. Delivery capacity is assumed, not shown.**
- *Location:* Tier 2 ("weekly BLS price collection"); T09 (SSA monthly uprating); T11 (navigator surge); L17.
- *Problem:* BLS has about 20% fewer staff than in FY2024 and suspended collection in three cities in 2025 (finding 2; F12). Yet Tier 2 asks it for weekly collection. A "Tier 1 surge" in navigators needs money. Unless L17 is mandatory spending or a standing appropriation, the surge depends on the annual appropriations the paper itself calls the problem (finding 6).
- *Fix:* say whether L17 is mandatory spending. Add capacity milestones to §9.4: SSA systems, a BLS weekly-collection pilot, and navigator recruitment pools.

**S7. Moral hazard gets one word ("Turkey"), not an analysis.**
- *Location:* L8; T02; T16.
- *Problem:* an indexed deposit-insurance cap raises FDIC exposure. The paper's own risk line cites the savings-and-loan crisis (§3.3). A Treasury CDU note is a state hedge. T16's deferral of excess instalments shifts risk to lenders and possibly to FHA.
- *Fix:* add a paragraph on who bears each risk, with caps, pricing and supervision.

**S8. State measures are treated as if states could simply pass them.**
- *Location:* §3.6 state usury row; L20; L23; the "Arkansas 1982" model in L8 and L20.
- *Problem:*
  1. Arkansas's 1982 rate-linked cap (Amendment 60) was replaced by Amendment 89 with a fixed 17% (2010 per the Encyclopedia of Arkansas; a Federal Reserve paper dates it 2011). When the discount rate fell, the linked cap became too tight (F33). The model's real lesson is that a market-linked cap needs a floor. The paper cites the model without mentioning that it was abandoned.
  2. Some caps sit in state constitutions and need a popular vote to change.
  3. Rate exportation (*Marquette*) and DIDMCA preemption, both in the banks memo (line 62 and references), mean state caps mostly bind nonbanks and state-chartered lenders. Fixed caps shift lending rather than stopping it.
  4. States with balanced-budget rules would carry the cost of L23 indexation.
- *Fix:* add these points to §3.6 and L20, and give L20 a floor and a ceiling.

**S9. The "loaded gun" objection is not answered for Tier 3.**
- *Location:* §4.2 Tier 3 ("expedited congressional procedure for a stabilization package"); §10.1 item 6. The laws memo states the objection directly (line 196).
- *Problem:* the expedited procedure is exactly where coercive measures could be pushed through under pressure. That is the Shock-Doctrine Symmetry concern applied to the paper's own machinery.
- *Fix:* limit expedited procedure to the fiscal and monetary parts of a package. Require regular order, with minimum hearing time, for anything on the "Never" list. Sunset the procedure itself. Add the objection and this answer to §10.1.

**S10. Renewal is biased toward lapse, even for protections.**
- *Location:* §4.2 Expiry; §10.1 item 3.
- *Problem:* any measure that is not a formula lapses at 12 months unless renewed by an *enacted* joint resolution. That needs the President's signature or a veto override. So cash-access duties, navigator surge funding, higher I-bond caps and local-credit issuance can all be ended mid-crisis by one veto.
- *Fix:* classify purely defensive measures with the formula measures (they stay on while the indicator is above the line). Keep the renewal vote for measures that impose burdens or cost money.

**S11. Two judgements overstate the monetary case.**
- *Location:* §3.1 and B.1 ("a protected Fed can break a mid-teens inflation on its own"); B.1 ("Sargent and Wallace showed that permanent deficits must eventually be financed by the central bank").
- *Problem:* the first sits awkwardly with the three-anchor thesis (finding 2, §1.3), given a US$2.0 trillion deficit and Yellen's warning (§1.1). The second states a conditional result as a law: it holds when fiscal policy dominates and real rates exceed growth.
- *Fix:* qualify both. For example: "can break a mid-teens inflation if fiscal policy does not offset it".

**S12. Sweden's cash law is presented as a model without its weaknesses.**
- *Location:* L10; T05.
- *Problem:* the law took effect on 1 July 2026. But reports say it has no supervision or sanctions, allows exceptions for safety and disproportionate cost, and does not cover public authorities. At least one grocery store stayed cashless. The SFS number 2026:769 could not be confirmed (F28). L10 goes further than Sweden by covering "public counters".
- *Fix:* add these caveats. Say what enforcement the US version would add.

**S13. The Payment Choice Act exemption is stated as permanent.**
- *Location:* §3.6 ("bills of US$50 and more exempt (S. 2326)"); L10.
- *Problem:* in the House bill (H.R. 1138), the $50-and-above exemption lasts only five years after enactment. The Senate text found does not clearly show a sunset. Both bills remain at introduction (F30).
- *Fix:* say "exempt for five years in the House text" and date the bill status.

**S14. The UPI share cap is cited as an "enforced" model, but it has never been enforced.**
- *Location:* L12 (India's UPI 30% cap as model); §5.4 ("Enforced share caps"); §5.1 India bullet. T15 ("which shows that unenforced caps drift") and Annex C ("reportedly likely to slip again") get it right.
- *Problem:* the deadline falls today, and a 10 December 2026 report expected another extension (F31). Enforcing a cap would also force users off an app, which takes something from them. The paper does not say who decides that, or how users are moved.
- *Fix:* reword §5.1, §5.4 and L12 to match T15. Add a procedure for enforcing a cap that gives notice, migration help and no loss of balances.

**S15. Mumbuca is a counter-example to the paper's own rule.**
- *Location:* T03 ("Maricá's Mumbuca … spendable at accredited local merchants"); L27; L29; §11 ("A reported Maricá benefit paid only in Mumbuca is unconfirmed").
- *Problem:* search summaries confirm that Maricá's basic income is paid in mumbucas, which can be spent only locally (F34). That is exactly what T03 forbids ("Never the sole way any wage or benefit is paid").
- *Fix:* keep Mumbuca as a model for tax-receivable circulation and merchant accreditation. Name its benefit design as the thing *not* to copy. Update §11.

**S16. A higher I-bond cap mostly helps people who already have spare savings.**
- *Location:* L16 (scored only "+R1, +R3"); §3.4 ("US$10,000 per entity").
- *Problem:* per-person and per-entity caps let wealthier households multiply purchases through spouses, trusts and businesses. A higher cap mostly helps people with more than US$10,000 to set aside. That is an R8 tension the paper does not score.
- *Fix:* score L16 −R8 as well. Consider a household-level increase, or a raise only for the paper or counter route (L15).

**S17. "Opt-in" credit wages do not get around the FLSA.**
- *Location:* T04 ("wages paid in credits only if a worker opts in"); §11.
- *Problem:* minimum wage and overtime must be paid "in cash or negotiable instrument payable at par" (29 CFR 531.27; the banks memo cites 531.34), and a worker cannot waive that by consent. Opt-in does not cure it.
- *Fix:* limit credit wages to amounts above the minimum wage and overtime. Say so in T04 and T08.

**S18. "Switched off by date" is not true of most tools.**
- *Location:* §6.1 ("Each is built in calm time, switched on by trigger and switched off by date").
- *Problem:* ten of the seventeen tools are "Standing" (§6.2), and T17 is a permanent change to the Fed's rails.
- *Fix:* "crisis-only elements switch off by date; standing infrastructure has a published review date and an exit plan".

**S19. The step audit has gaps and one non-answer.**
- *Location:* §8.
- *Problem:*
  - The framework requires every step to answer the role question; step 15 says "Not applicable".
  - Several steps are missing:
    - accrediting or excluding merchants from local circuits (§2.3 names it; T03 caps it at A0);
    - price-gouging and display enforcement (L24);
    - declaring and ending a bank holiday (L11, W2);
    - indexing and collecting tax debts (Tier 2);
    - enforcing share caps and moving users (S14);
    - distributing cash;
    - currency conversion at exit (M3).
  - Step 12 applies fraud flags to residents' payment accounts without CAT-07's "residents last, if ever" or its limits on proxies and front-line labelling.
- *Fix:* add the missing steps, answer step 15 (for example, "Yes: drill observers; Stage 5 testers"), and apply the CAT-07 limits to step 12.

**S20. Argentina's UVA is presented as an unambiguous failure.**
- *Location:* §3.3 ("instalments rose by almost 50% in a year"); B.3.
- *Problem:* the banks memo reports that estimates differ. One official figure shows a median instalment-to-salary rise from 25% to 28%; others exceed 40% for some borrowers. The memo flags the conflict (lines 71 and 232).
- *Fix:* give the range. The payment-to-income lesson for T16 still stands.

**S21. The laws memo's four failure modes are cut to fragments.**
- *Location:* §4.1. Source: the laws memo, lines 41–45.
- *Problem:* the memo lists four recurring failure modes: an index tied to the wrong variable (Colombia's UPAC), wage lag (UVA), integrity, and political backlash (Chile's pending bill to restrict the UF). The paper never mentions UPAC. Chile's backlash appears only as a link in a citation.
- *Fix:* add the four failure modes to §4.1 or the T01 risks.

**S22. The treatment of bitcoin and Cash App is mostly fair but selective in places.**
- *Location:* §5.1; §5.2; W12.
- *Problem:*
  - The bitcoin evidence uses peak-to-trough windows (2021–22; October 2025 to December 2026). A fair critic will ask about longer windows. The honest point is that bitcoin is too volatile to serve as a hedge over a household's horizon, whatever its long-run return.
  - The paper shows only the US$999 Lightning cap. The fintech memo reports that Cash App's withdrawal limits rose five-fold in 2026, to a reported US$10,000 a day and US$25,000 a week (line 33, with a conflict noted at line 194). That bears directly on the exit (+R3) score.
  - Also dropped: Square's bitcoin-processing fee of 1% from 1 January 2027 (line 36), and El Salvador's Chivo evidence (about 20% kept using the wallet after the sign-up bonus; bitcoin about 5% of business sales; line 55).
- *Fix:* add these facts and one sentence on time windows. The verdicts can stay.

**S23. The WhatsApp role analysis omits two Meta facts.**
- *Location:* §5.1, Meta's record; §5.2 WhatsApp row.
- *Problem:* the fintech memo reports Meta's plan for stablecoin payments through third parties in the second half of 2026 (line 74). It also reports India's competition regulator fining Meta and barring WhatsApp from sharing data with Meta for five years (line 76). Both bear on R6 and R8.
- *Fix:* add both facts, dated.

**S24. The UK ombudsman's award limit is out of date.**
- *Location:* Annex A T13 ("binding on firms up to £445,000").
- *Problem:* for complaints referred on or after 1 April 2026 about acts on or after 1 April 2019, the limit is £455,000 (F32).
- *Fix:* update the figure and add "indexed annually to CPI". That is itself a model for L8.

**S25. Notice before a GENIUS Act freeze conflicts with court and sanctions orders.**
- *Location:* L13 ("Notice and appeal for freezes, including GENIUS Act orders").
- *Problem:* GENIUS "lawful orders" come from courts or authorized federal agencies (12 U.S.C. §5901 and §5907; F23). Notice *before* a freeze would defeat many of them.
- *Fix:* require prompt notice after the freeze, reasons where the law allows, a hearing within a set time, and a narrow, published national-security carve-out.

**S26. L2's voiding rule is retroactive interference with private contracts.**
- *Location:* L2 ("short-period clauses void 24 months after the trigger ends"); §9.3 step 2.
- *Problem:* voiding existing private clauses raises due-process and takings exposure. The paper presents it as housekeeping.
- *Fix:* apply the rule only to clauses signed after enactment, or with notice. Label it as coercive (M12).

**S27. §9.4 misstates one readiness level and departs from the scale.**
- *Location:* §9.4, priority 7 ("Legal since 2004 (FDIC opinion)") for a *credit-union* pilot.
- *Problem:* the FDIC opinion concerns bank deposits. NCUA authority for CDU share accounts is listed as open in §11. Several cells ("Legal since 2004", "Adopted piecemeal") are not on the four-level GLOSSARY scale (absent, drafted, adopted, tested).
- *Fix:* correct priority 7 and use the scale in every cell.

**S28. The executive summary should carry two disclosures.**
- *Location:* the executive summary.
- *Fix:* add one line saying nothing is costed (§11). Add another saying the exit requires a new Act involving compulsory, value-preserving conversion (M3). Without these, the summary is more confident than the body.

**S29. The bitcoin "calendar 2026" figure is stated before the year has closed.**
- *Location:* §1.1; finding 5; §5.1; W12.
- *Problem:* on 31 December 2026 no year-end close exists. Reports range from about 44% to 48% down by 21–22 December (F26).
- *Fix:* say "about half, as of late December 2026".

---

## Consider

**C1. Cut length by about a quarter.** The paper is about 27,500 words: about 14,100 in §§1–11, 5,200 in Annex B, 4,100 in Annex A and 1,300 in the references. Annex B repeats §3 nearly verbatim; compare the first bullet of §3.1 with the first bullet of B.1. Keep §3's tables and move the measure-by-measure tables into Annex B, or fold Annex B into §3 and delete the duplicate prose.

**C2. Merge §6.3 into Annex A.** §6.3's bullets repeat the §6.2 table and the Annex A cards. Keep the table and the cards.

**C3. Move §8 and §10.1 to annexes.** Keep a one-paragraph summary of each in the body. Policy readers will skim them; framework readers will find them.

**C4. Add a one-page plain-language summary** for community groups, libraries and navigators, in the format of the household guide. It would carry the convivial message better than the executive summary.

**C5. Add an acronym list, and spell out acronyms at first use.** First uses found with no expansion include PCE (§1.1), TANF, SSI and TIPS (finding 3), FRA (L3), RTP and UPI (L12), NPCI (L14), FHA, FHFA and CDFIs (§3.3), FASB (§3.4), VITA, TCE and LSC (§3.5), OCC (§9.1) and ASC 830 (§4.2). Terms such as "pivot rule", "breakeven", "deferred asset", "fiscal dominance" and "Tanzi effect" deserve a glossary line.

**C6. Split the §1.1 table** into "Prices and policy" and "Exposure and data". Eleven rows of mixed units are hard to scan.

**C7. Clarify bank holidays.** L11 *narrows* the existing 12 U.S.C. §95 power. Say so, so that W2's "under a pre-adopted statute" does not read as a new freeze power. That would contradict §4.3's closing line ("The package grants no power to freeze").

**C8. Limit the alias directory by statute.** T17's directory maps phones and emails to accounts. Add a statutory purpose limit, a warrant requirement for law-enforcement access, and published access statistics.

**C9. Re-score T17 on R6.** One public operator per rail (the Fed for FedNow) is close to the fail condition "One firm or official controls the rail". "Pt" depends on RTP remaining a real alternative. Say so.

**C10. Add Illich's multiple balance.** The lens in §2.1 omits it. Bitcoin's energy use is the obvious case. The fintech memo used Cambridge's April 2025 estimate and set aside poorer sources (line 199). The paper drops the topic.

**C11. Correct "1970s-style episode of 10–40% a year"** (finding 1). The US peak in the 1970s and early 1980s was about 14.8% (§1.1). Call it a "1970s-style episode, possibly worse (10–40%)".

**C12. Fix the "Fraud losses" row in Annex C.** It lists "Executive summary" as one of the memo positions. Replace it with the memo that supplied the FBI figure.

**C13. Separate the statute from the rule in L8.** L8 mixes statutory changes with a FAR rule. Split the FAR item out, or label it as a regulation, as L16 does.

**C14. State the Section 301 effective date with care.** "A 25% tariff took effect on 22 July 2026" (§5.1). Final action in July is confirmed; the exact effective date was not found in the search summaries (F25).

**C15. Restore three warnings the memos gave.** State "gold legal tender" laws as false protection (laws memo, line 184). Banks treating inflation float as a business model (banks memo, line 208). Do not assume 2021–23 predicts the future without its temporary transfers, and note uncertain LIHEAP funding (households memo, lines 19, 145, 170 and 187). The household guide tells people to "apply for … energy help".

---

## Fact-check table

Search date 31 December 2026; WebSearch result summaries only. "Not re-checked" means I ran no search for it.

| # | Claim (paper wording, shortened) | Location | Finding | Source | Verdict |
|---|---|---|---|---|---|
| F1 | CPI-U 3.7% in the year to November 2026; core 2.9%; energy 13.9%; −0.1% in the month | §1.1; finding 1 | All figures match the release of 10 December 2026 | [BLS release](https://www.bls.gov/news.release/archives/cpi_12102026.htm); [BLS TED](https://www.bls.gov/opub/ted/2026/consumer-prices-up-3-7-percent-over-the-year-ended-november-2026.htm) | Confirmed |
| F2 | Fed raised to 4.00–4.25% on 9 December 2026; second rise of 2026 | §1.1; finding 1 | Confirmed; the vote was reported as 12–0 | [Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm) | Confirmed |
| F3 | Warsh has chaired the Fed since 22 May 2026 | §1.1 | Sworn in on 22 May 2026; FOMC chose him as chair the same day | [Fed](https://www.federalreserve.gov/newsevents/pressreleases/other20260522a.htm); [CBS](https://www.cbsnews.com/news/kevin-warsh-sworn-in-federal-reserve-chair/) | Confirmed |
| F4 | *Trump v. Slaughter* 6–3, 29 June 2026, overruled *Humphrey's*, Fed treated as different; *Trump v. Cook* 5–4 | §1.1 | Matches reporting | [NPR](https://www.npr.org/2026/06/29/NX-S1-5816232/supreme-court-ftc-independent-agencies-humphreys-executor) | Confirmed |
| F5 | *Learning Resources v. Trump* (February 2026) read IEEPA narrowly | §1.3 | Decided 20 February 2026, 6–3; IEEPA does not authorize the tariffs | [Cornell Wex](https://www.law.cornell.edu/wex/Learning_Resources_v_Trump_2026); [opinion](https://www.supremecourt.gov/opinions/25pdf/24-1287_4gcj.pdf) | Confirmed |
| F6 | "Interest costs have exceeded its income since September 2022"; deferred asset US$233 billion on 30 September 2026 | §3.1; B.1 | US$233 billion confirmed. Net income positive since March 2026; deferred asset US$244 billion on 25 March 2026; about US$7.4 billion remitted 25 March–30 September 2026 | [Fed, November 2026](https://www.federalreserve.gov/monetarypolicy/November-2026-Federal-Reserve-Balance-Sheet-Developments.htm); [Fed, May 2026](https://www.federalreserve.gov/monetarypolicy/May-2026-Federal-Reserve-Balance-Sheet-Developments.htm) | **Outdated (M5)** |
| F7 | Fed may buy Treasuries only "in the open market"; last exception lapsed in 1981 | §3.1; B.1 | §355 allows purchases "in the open market"; history notes record the end of direct dealing | [US Code §355](https://uscode.house.gov/us/usc/t12/s355/); [Cornell](https://www.law.cornell.edu/uscode/text/12/355) | Confirmed in substance |
| F8 | 12 U.S.C. §242 removal clause "unverified" | L4; B.1 | Governors serve "unless sooner removed for cause by the President" | [US Code §242](https://uscode.house.gov/us/usc/t12/s242/); [Fed, FRA §10](https://www.federalreserve.gov/aboutthefed/section10.htm) | **Verifiable; "unverified" should go (M7)** |
| F9 | Premise that the BLS commissioner has for-cause protection | §11 | Four-year term "unless sooner removed"; no for-cause standard | [29 U.S.C. §3](https://www.law.cornell.edu/uscode/text/29/3) | **Wrong (M6)** |
| F10 | Matsumoto confirmed as BLS commissioner in August 2026 | §1.1 | Confirmed 7 August 2026, 51–47; took office 11 August | [BLS bio](https://www.bls.gov/bls/senior_staff/matsumoto.htm); [Bloomberg Law](https://news.bloomberglaw.com/payroll/trumps-bls-pick-brett-matsumoto-confirmed-in-senate-vote) | Confirmed |
| F11 | No October 2025 CPI, so no 12-month change for October 2025 or October 2026 | finding 2; §1.1 | BLS FAQ and BLS notice on October 2026 12-month changes | [BLS FAQ](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi-faq.htm); [BLS notice](https://www.bls.gov/cpi/notices/2026/12m-changes-202610.htm) | Confirmed |
| F12 | BLS suspended collection in three cities and cut about 15% of the sample elsewhere; rehiring from November 2025 | T06; finding 2 | Lincoln and Provo (April 2025), Buffalo (June 2025); about 15% of the sample in the other 72 areas; rehiring from November 2025; full resumption not confirmed | [BLS](https://www.bls.gov/cpi/notices/2025/collection-reduction.htm); [BLS](https://www.bls.gov/cpi/notices/2025/more-information-collection-reduction.htm); [BLS](https://www.bls.gov/cpi/notices/2026/data-collection-update.htm) | Confirmed |
| F13 | I bonds 5.51% (1.40% fixed), November 2026–April 2027 | §1.1; §3.5 | 1.40% fixed plus 4.08% inflation component | [Tipswatch](https://tipswatch.com/2026/10/30/treasury-sets-i-bonds-fixed-rate-of-1-40-composite-rate-rises-to-5-51/); [TreasuryDirect](https://treasurydirect.gov/savings-bonds/i-bonds/i-bonds-interest-rates/) | Confirmed |
| F14 | Paper tax-refund I-bond route ended 1 January 2025; US$10,000 electronic cap | §3.2; T02 | As stated | [TreasuryDirect](https://www.treasurydirect.gov/research-center/faq-irs-tax-feature) | Confirmed |
| F15 | "A 2007 rule cut it from US$30,000 to US$5,000" | §3.2 | Announced 3 December 2007, effective 1 January 2008, per series and per form | [TreasuryDirect, December 2007](https://www.treasurydirect.gov/news/2007/release-12-03); [Federal Register via Justia](https://regulations.justia.com/regulations/fedreg/2007/12/03/07-5888.html) | Confirmed but imprecise (M10) |
| F16 | Credit-union ceiling 18% by NCUA order to 10 September 2027 | §3.3; §3.6 | Extended in February 2026, decided by the sole board member | [NCUA](https://ncua.gov/newsroom/press-release/2026/ncua-board-extends-loan-interest-rate-ceiling); [Consumer Finance Monitor](https://www.consumerfinancemonitor.com/2026/02/24/ncua-extends-18-interest-rate-ceiling-for-most-loans/) | Confirmed |
| F17 | Navigator funding cut about 90% in 2025 (to US$10 million) | finding 6; T11 | Announced 14 February 2025 | [KFF](https://www.kff.org/quick-take/a-90-cut-to-the-aca-navigator-program); [CMS](https://cms.gov/newsroom/press-releases/cms-announcement-federal-navigator-program-funding) | Confirmed |
| F18 | FBI: US$11.4 billion in crypto-related fraud losses in 2025 | finding 7 | US$11.366 billion; record | [The Block](https://www.theblock.co/post/397134/fbi-says-crypto-related-fraud-losses-hit-record-11-4-billion-in-2025-with-seniors-bearing-the-brunt) | Confirmed |
| F19 | CFPB order against Block, 16 January 2025: US$55 million plus US$75–120 million redress; 24-hour live support | §5.1; T13 | Confirmed. Omitted: a further multistate US$45 million settlement announced 8 July 2026 | [CFPB](https://www.consumerfinance.gov/enforcement/actions/block-inc/); [California AG](https://oag.ca.gov/news/press-releases/consumers-were-left-high-and-dry-attorney-general-bonta-secures-45-million) | Confirmed; **incomplete (M13)** |
| F20 | (Omitted) CFPB larger-participant rule for payment apps | — | Nullified by S.J. Res. 28, Public Law 119-11, 9 May 2025 | [Public Law 119-11](https://www.congress.gov/119/plaws/publ11/PLAW-119publ11.htm) | **Omitted (M13)** |
| F21 | GENIUS Act "requires" reserves, par redemption and no interest | §5.1; B.4 | Content confirmed; main provisions effective by 18 January 2027; rules still being finalized in late 2026 | [The Block](https://www.theblock.co/post/408843/us-regulators-miss-genius-act-deadline); [Crypto Briefing](https://cryptobriefing.com/genius-act-takes-effect-rules-unfinished/) | **Outdated tense (M8)** |
| F22 | Public non-financial company needs unanimous committee approval to issue a stablecoin | §5.1 | Committee of Treasury Secretary, Fed and FDIC chairs; unanimity required | [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2025/07/genius-act-signed-into-law-us-enacts-federal-stablecoin-legislation); [Skadden](https://www.skadden.com/insights/publications/2025/07/us-establishes-first-federal-regulatory-framework) | Confirmed |
| F23 | Issuers must be able to "seize, freeze, burn, or prevent the transfer" under lawful order | §5.1; L13 | "Lawful order" defined in §5901; compliance duty in §5907 | [Public Law 119-27](https://www.congress.gov/119/plaws/publ27/PLAW-119publ27.htm); [US Code §5907](https://uscode.house.gov/us/usc/119-118/t12/s5907/) | Confirmed |
| F24 | WhatsApp Pay not in the US; beta code listed the US in August 2026 | §5.1; finding 5 | No US launch found; payments run in a handful of countries | [WABetaInfo](https://wabetainfo.com/whatsapp-may-expand-payments-to-more-countries/); [Nokiamob](https://nokiamob.net/2026/08/24/global-whatsapp-payments-coming-to-us-europe-and-canada/) | Confirmed |
| F25 | Section 301 determination of 1 June 2026 on Pix; 25% tariff in effect from 22 July 2026; WhatsApp mention unconfirmed | §5.1 | Determination and July final action confirmed; exact effective date not found; no English source names WhatsApp | [USTR, June](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/june/ustr-section-301-determination-brazils-unreasonable-acts-policies-and-practices); [USTR, July](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/july/ustr-section-301-action-brazils-unreasonable-acts-policies-and-practices); [Covington](https://www.cov.com/en/news-and-insights/insights/2026/06/results-of-us-section-301-investigation-into-brazil-proposed-us-tariffs-and-renewed-bilateral-tensions) | Mostly confirmed; date unconfirmed (C14) |
| F26 | Bitcoin lost "roughly half" in calendar 2026 | §1.1; finding 5; §5.1 | About 44–48% down by 21–22 December; no year-end close yet | [Crypto Briefing](https://cryptobriefing.com/bitcoin-loses-nearly-half-value-2026/); [Bloomberg Government](https://news.bgov.com/international-trade/bitcoins-50-rout-in-2026-deals-blow-to-its-hedging-credentials); [CoinCodex](https://coincodex.com/article/97593/bitcoin-price-faces-first-back-to-back-annual-losses-in-its-history-as-2026-dashes-hopes/) | Confirmed as of late December (S29) |
| F27 | EU digital-euro deal of December 2026 with holding limits | L18 | Provisional deal 10 December 2026; ECB sets limits under a Council ceiling; formal approval pending | [Unchained](https://unchainedcrypto.com/eu-digital-euro-deal-lets-the-european-central-bank-set-holding-limits-under-a-council-ceiling/); [TimesLIVE](https://www.timeslive.co.za/news/world/2026-12-10-eu-institutions-agree-on-legal-framework-for-digital-euro/) | Confirmed (provisional) |
| F28 | Sweden's SFS 2026:769, in force 1 July 2026, requires grocers and pharmacies to accept cash | L10; T05 | In force 1 July 2026; no supervision or sanctions; exceptions; public authorities excluded; one store stays cashless; SFS number not found | [Riksdag](https://www.riksdagen.se/en/news/articles/2026/may/27/the-possibility-to-use-cash-to-be-improved-fiu39_cms285b4cfc-0c3c-461a-9a6c-dcaaf6aeed6aen/); [Sweden Herald](https://swedenherald.com/article/despite-swedens-new-cash-law-some-grocery-stores-still-refuse-cash); [Sweden Herald](https://swedenherald.com/article/more-stores-in-sweden-will-be-able-to-accept-cash-from-july-1-2026) | Partly confirmed; **caveats missing (S12)** |
| F29 | Riksbank advises SEK 1,000 in cash per adult | §3.5; T05 | Payments Report, 12 March 2026; about a week of essentials | [Riksbank](https://www.riksbank.se/en-gb/payments--cash/payments-in-sweden/payments-report-2026/the-riksbanks-policy-recommendations/households-should-have-multiple-payment-methods-so-that-they-can-pay-in-the-event-of-disruptions-for-example-sek-1000-in-cash-per-adult/) | Confirmed |
| F30 | S. 2326: US$500 per purchase; bills of US$50 and more exempt | §3.6; L10 | US$500 confirmed. In H.R. 1138 the US$50 exemption lasts five years; S. 2326 sunset unclear; both bills at introduction | [S. 2326](https://www.congress.gov/119/bills/s2326/BILLS-119s2326is.htm); [H.R. 1138](https://www.govinfo.gov/content/pkg/BILLS-119hr1138ih/html/BILLS-119hr1138ih.htm) | Partly confirmed (S13) |
| F31 | India's UPI 30% cap deferred "to December 2026" | L12; T15 | Deadline 31 December 2026; 10 December report says NPCI likely to extend again; never enforced | [Free Press Journal](https://www.freepressjournal.in/business/npci-likely-to-extend-30-upi-market-share-cap-deadline-again); [Inc42](https://inc42.com/buzz/npci-likely-to-defer-upi-market-cap-deadline-amid-mdr-uncertainty-report/) | **Outdated or at risk (S14)** |
| F32 | UK Financial Ombudsman binding up to £445,000 | T13 | £455,000 for complaints referred from 1 April 2026 (acts from 1 April 2019); indexed to CPI | [FOS](https://www.financial-ombudsman.org.uk/consumers/expect/compensation-financial-loss); [FCA DISP 3.7](https://handbook.fca.org.uk/handbook/disp3/disp3s7) | **Outdated (S24)** |
| F33 | Arkansas's 1982 cap tied to the discount rate as a model | L8; L20 | Amendment 60 (1982) replaced by Amendment 89 with a fixed 17% (2010 per the encyclopedia; one Fed paper says 2011) | [Encyclopedia of Arkansas](https://encyclopediaofarkansas.net/entries/usury-13876/); [Amendment 89](https://law.justia.com/constitution/arkansas/amendments/amendment-89/); [Fed FEDS paper](https://www.federalreserve.gov/econres/feds/files/2021045pap.pdf) | Historically right; **abandonment omitted (S8)** |
| F34 | "A reported Maricá benefit paid only in Mumbuca is unconfirmed" | §11; T03 | Basic income paid in mumbucas, spendable only in the municipality | [Rest of World](https://restofworld.org/2020/your-money-is-no-good-in-marica/); [Brasil de Fato](https://www.brasildefato.com.br/2023/11/01/municipio-de-marica-rj-inclui-26-mil-familias-no-programa-de-renda-basica-de-cidadania/) | **Confirmed by search summaries (S15)** |
| F35 | Whether URV migration was voluntary ("needs reading") | §11; §9.3; W1 | Art. 19: wages "são convertidos em URV no dia 1º de março de 1994", a conversion by law; the four-month average method is described in secondary sources | [Planalto, Lei 8.880](https://planalto.gov.br/ccivil_03/LEIS/L8880.htm); [LegJur, art. 19](https://www.legjur.com/legislacao/art/lei_00088801994-19) | **Wage conversion compulsory (M3)** |
| F36 | 12 CFR 330.3(c): foreign-currency deposits insured, paid in dollars | §3.3; B.3 | Rule confirmed; current exchange-rate wording not fully retrieved | [Cornell, 12 CFR 330.3](https://www.law.cornell.edu/cfr/text/12/330.3) | Confirmed in substance |
| F37 | FedNow Q3 2026 volume; CBO FY2026 deficit; FAR 52.216-4 at 3% and 10% | §5.5; §1.1; §3.4 | — | — | Not re-checked |

---

## Memo content the paper dropped but should keep

**D1. An unrecorded disagreement over the URV.**
- *Source:* the laws memo (line 37: wages converted compulsorily, with a floor) against the banks memo (line 101: contracts moved over voluntarily). §10 does not record it. See M3.

**D2. The laws memo's four failure modes of indexed units.**
- *Source:* laws memo, lines 41–45 (wrong variable, as with UPAC; wage lag; integrity; backlash, as with Chile's pending bill). UPAC is absent from the paper. See S21.

**D3. The "loaded gun" objection and its answer.**
- *Source:* laws memo, line 196. Needed for Tier 3 (S9).

**D4. State "gold legal tender" laws.**
- *Source:* laws memo, line 184, which lists them as false crisis protection. They belong in W12 or the household guide.

**D5. The range of UVA instalment-to-salary estimates.**
- *Source:* banks memo, lines 71 and 232. See S20.

**D6. Banks treating inflation float as a business model.**
- *Source:* banks memo, line 208. Relevant to T02 and to payment apps holding balances.

**D7. Fintech facts that change the balance or the law.**
- *Source:* fintech memo.
  - Cash App withdrawal limits raised five-fold (line 33).
  - Square's bitcoin fee from 1 January 2027 (line 36).
  - El Salvador's Chivo usage (line 55).
  - Meta's stablecoin plans (line 74).
  - India's competition-regulator fine and data-sharing ban (line 76).
  - The CFPB larger-participant repeal (line 90).
  - §1033 blocked (line 147).
  - The "keep payments in banks" objection and its answer (line 185).
  - The energy estimate (line 199).
- See M13, S22, S23 and C10.

**D8. Two household warnings.**
- *Source:* households memo.
  - "Assuming the 2021–23 experience predicts the future without its temporary transfers" (lines 19 and 170).
  - Uncertain LIHEAP funding (lines 145 and 187), which matters because the guide sends people to "energy help".

**D9. Index choice as a lever against inertia.**
- *Source:* convivial-tools memo, line 415 (Belgium's health index excludes fuel, tobacco and alcohol). See S3.

---

## Notes on method

- I read the whole white paper, all six memos, CLAUDE.md, the GLOSSARY, AGENTIC_TOOLS.md and GOV_AI_CATEGORY_AUDIT.md.
- I checked every relative link (all resolve), memo section references, the L1–L30, T01–T17 and W1–W13 numbering and cross-references, and the arithmetic. Numbering and cross-references are consistent, apart from the roadmap gaps in M9.
- I spot-checked 36 claims with WebSearch; one more row (F37) was not re-checked. As in the paper, nearly every verdict rests on search-result summaries rather than primary pages. Before publication, a person should confirm F6, F8, F9, F21, F28, F33 and F35 against primary texts.
- I edited no other file. After writing this memo I ran one read-only `git status` by mistake while checking links; it changed nothing, but the brief asked for no git commands.
