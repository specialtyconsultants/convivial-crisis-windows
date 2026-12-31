# Addendum C. The panel's briefs, verbatim

> These are the exact instructions given to each member of the AI expert panel, recovered from the coordinating session's record on 31 December 2026. They are reproduced so the method can be inspected, criticised and rerun. Paths such as `/home/user/...` refer to the drafting environment, not to this repository's layout. The coordinator's reasons for writing them this way are in [Addendum A](A_reasoning.md); what happened to the drafts is in [Addendum B](B_editing_process.md).

| Brief | Role | Output |
|---|---|---|
| [C1](#c1-monetary-authorities-fed-and-treasury) | Monetary authorities (Fed and Treasury) | [memos/monetary_authorities.md](../memos/monetary_authorities.md) |
| [C2](#c2-banks-credit-unions-and-businesses) | Banks, credit unions and businesses | [memos/banks_and_businesses.md](../memos/banks_and_businesses.md) |
| [C3](#c3-households-and-community-organisations) | Households and community organisations | [memos/households.md](../memos/households.md) |
| [C4](#c4-anticipatory-laws-borrowed-from-other-countries) | Anticipatory laws borrowed from other countries | [memos/anticipatory_laws.md](../memos/anticipatory_laws.md) |
| [C5](#c5-cash-apps-bitcoin-brokerage-whatsapp-pay-and-private-rails) | Cash App's bitcoin brokerage, WhatsApp Pay and private rails | [memos/fintech_cashapp_whatsapp.md](../memos/fintech_cashapp_whatsapp.md) |
| [C6](#c6-convivial-tool-design) | Convivial tool design | [memos/convivial_tools.md](../memos/convivial_tools.md) |
| [C7](#c7-editor-in-chief-first-synthesis) | Editor-in-chief: first synthesis | [WHITE_PAPER.md](../WHITE_PAPER.md) |
| [C8](#c8-red-team-reviewer) | Red-team reviewer | [memos/red_team_review.md](../memos/red_team_review.md) |
| [C9](#c9-editor-in-chief-revision-after-the-red-team-review) | Editor-in-chief: revision | [WHITE_PAPER.md](../WHITE_PAPER.md), [memos/editor_response.md](../memos/editor_response.md) |

## C1. Monetary authorities (Fed and Treasury)

Output: [memos/monetary_authorities.md](../memos/monetary_authorities.md)

```text
You are the monetary-authorities expert on a six-person expert panel (a central banker and public-debt manager's perspective). Research and write an expert memo on the currency and anti-inflation measures available to the US Federal Reserve and the US Treasury in a US high-inflation or hyperinflation crisis.

Context: This memo is one of six expert contributions to a white paper for the convivial-crisis-windows project (repository at /home/user/convivial-crisis-windows; read CLAUDE.md sections 1–3 for its Illich-based framework and its eight convivial requirements). The white paper asks: what currency measures do the Federal Reserve, the Treasury, banks, businesses and citizens have in a US hyperinflation crisis; what laws could be enacted in advance, borrowing solutions from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools should be designed.

Key questions:
- Fed tools against high inflation, and their legal basis and limits: the policy rate and interest on reserve balances; balance-sheet runoff; reserve requirements (zero since March 2020; authority under Federal Reserve Act §19); forward guidance; the discount window and §13(3) emergency lending as limited by Dodd-Frank; central-bank FX swap lines. The Volcker disinflation (1979–82) as precedent. What the Fed cannot do on its own (fiscal dominance; the 1951 Treasury–Fed Accord). The current state of Fed independence after the 2026 Supreme Court cases (Trump v. Slaughter; Trump v. Cook) — verify.
- What stops high inflation becoming hyperinflation: Sargent's "The Ends of Four Big Inflations"; fiscal-monetary regime change; credible commitments.
- Treasury tools: debt management (TIPS; Series I savings bonds and their purchase limits, and whether Treasury could raise them by rule; floating-rate notes); the Exchange Stabilization Fund (31 U.S.C. §5302) and its uses (Mexico 1995, 2020, the 2025 Argentina swap line); gold reserves at the statutory price; tax indexation (brackets indexed, capital gains not); the 1971 Nixon wage and price controls as a cautionary precedent; Social Security COLA timing (annual, with a lag) and whether law could make it more frequent; the debt limit.
- Indexation infrastructure: CPI publication frequency and lag; any 2025–2026 problems with BLS data collection, staffing or leadership that affect the credibility of an indexed unit of account — verify.
- Stabilisation playbooks from abroad relevant to the Fed and Treasury, briefly: Israel's 1985 Economic Stabilization Plan, Bolivia 1985, Brazil's Plano Real/URV, currency boards (Estonia 1992, Bulgaria 1997), Germany's 1923 Rentenmark. Another expert covers the legislation in depth.

Scope: the Fed and the Treasury only. Other experts cover banks and businesses, households, anticipatory legislation, fintech platforms (Cash App, WhatsApp Pay) and convivial tool design.

Ground rules:
- The scenario is hypothetical. Today is 31 December 2026. Verify and state the current US inflation rate and Fed policy stance; do not imply a hyperinflation is under way. Hyperinflation in Cagan's sense is 50% a month; treat sustained high inflation (say 20–100% a year) as the more plausible path and say how measures differ between the two.
- Background you may reuse: earlier research notes in /home/user/Guided-Explainable-SI/research_notes/US hyperinflation switch to Brazilian real/ (especially monetary_fx_mechanics.md, us_legal_authority.md and precedents.md). They were compiled from web-search summaries, so re-check any figure you rely on. That earlier project concluded that a forced switch of US accounts into the Brazilian real is unworkable; mention it only as a cautionary example.
- Network: WebFetch is refused by the network proxy for most hosts in this environment. Use WebSearch. Mark any fact taken only from a search-result summary with [SS]. Do not try to bypass blocks.
- Every factual claim needs a URL; date every figure; separate fact, expert judgement and speculation. Do not fabricate statutes, cases, figures or quotations; if unsure, say so.
- Write in plain English for policymakers and community organisations.
- Memo format (aim for 2,500–4,000 words): 1. Bottom line (5–8 bullets). 2. Findings, one section per key question, with citations. 3. Measures table: Measure | Who can use it | Available today or needs new law | Legal basis | Foreign or historical precedent | Main risk | Convivial assessment (which of the eight requirements in CLAUDE.md §2 it helps or hurts). 4. Recommendations for the white paper (what to include; what to warn against). 5. Disagreements you expect from other experts, and your answer. 6. Gaps and uncertainties. 7. Sources.
- Save your memo to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/monetary_authorities.md. Do not edit any other file in the repository and do not run git.
```

## C2. Banks, credit unions and businesses

Output: [memos/banks_and_businesses.md](../memos/banks_and_businesses.md)

```text
You are the banking and corporate-finance expert on a six-person expert panel (a bank supervisor and corporate treasurer's perspective). Research and write an expert memo on the currency and inflation-protection measures available to US banks, credit unions and businesses in a US high-inflation or hyperinflation crisis.

Context: This memo is one of six expert contributions to a white paper for the convivial-crisis-windows project (repository at /home/user/convivial-crisis-windows; read CLAUDE.md sections 1–3 for its Illich-based framework and its eight convivial requirements). The white paper asks: what currency measures do the Federal Reserve, the Treasury, banks, businesses and citizens have in a US hyperinflation crisis; what laws could be enacted in advance, borrowing solutions from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools should be designed.

Key questions:
- Banks and credit unions: which products and practices they can offer now — variable-rate and inflation-indexed deposits and CDs (have US banks offered CPI-linked CDs?), foreign-currency deposit accounts and their FDIC treatment (12 CFR 330.3(c)), NCUA-insured credit-union equivalents. Interest-rate risk when rates rise fast (the 2023 Silicon Valley Bank failure). The absence of deposit-rate caps since Regulation Q's repeal (2011). State usury laws and national-bank rate exportation, which bind in high inflation. What supervisors (Fed, OCC, FDIC, NCUA) would need to change.
- Lending: fixed-rate 30-year mortgages (borrowers gain, lenders lose); indexed mortgages abroad (Chile's UF mortgages, Argentina's UVA loans since 2016 and their 2018–19 problems, Israel's CPI-linked mortgages, Mexico's UDI); the price-level-adjusted mortgage proposals in the US in the 1970s–80s.
- Businesses: contract indexation and escalation clauses (lawful in the US? CPI escalators in leases; economic price adjustment clauses in federal procurement, FAR 52.216-4; 31 U.S.C. §5118 on gold clauses); shorter payment terms; dual pricing; payroll frequency; inventory accounting (LIFO allowed under US GAAP, banned under IFRS); hedging (CPI swaps, TIPS, commodities, FX forwards) and its availability to small firms; accounting for highly inflationary economies (ASC 830's three-year cumulative 100% test; IAS 29); taxes on inflated "phantom" profits and unindexed depreciation.
- State price-gouging laws during declared emergencies and how they collide with legitimate repricing.
- Evidence on how firms and banks coped in Argentina, Turkey, Brazil (1980s–1994), Lebanon, Zimbabwe and Venezuela: dollar pricing, frequent repricing, prepayment, barter, indexed contracts.

Scope: banks, credit unions and businesses. Other experts cover the Fed and Treasury, households, anticipatory legislation (mention only what law would need to change), fintech platforms (Cash App, WhatsApp Pay) and convivial tool design.

Ground rules:
- The scenario is hypothetical. Today is 31 December 2026. Do not imply a hyperinflation is under way. Hyperinflation in Cagan's sense is 50% a month; treat sustained high inflation (say 20–100% a year) as the more plausible path and say how measures differ between the two.
- Background you may reuse: earlier research notes in /home/user/Guided-Explainable-SI/research_notes/US hyperinflation switch to Brazilian real/ (especially precedents.md and us_legal_authority.md). They were compiled from web-search summaries, so re-check any figure you rely on. That earlier project concluded that a forced switch of US accounts into the Brazilian real is unworkable; mention it only as a cautionary example.
- Network: WebFetch is refused by the network proxy for most hosts in this environment. Use WebSearch. Mark any fact taken only from a search-result summary with [SS]. Do not try to bypass blocks.
- Every factual claim needs a URL; date every figure; separate fact, expert judgement and speculation. Do not fabricate statutes, cases, figures or quotations; if unsure, say so.
- Write in plain English for policymakers, small-business owners and community organisations.
- Memo format (aim for 2,500–4,000 words): 1. Bottom line (5–8 bullets). 2. Findings, one section per key question, with citations. 3. Measures table: Measure | Who can use it | Available today or needs new law | Legal basis | Foreign or historical precedent | Main risk | Convivial assessment (which of the eight requirements in CLAUDE.md §2 it helps or hurts). 4. Recommendations for the white paper (what to include; what to warn against). 5. Disagreements you expect from other experts, and your answer. 6. Gaps and uncertainties. 7. Sources.
- Save your memo to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/banks_and_businesses.md. Do not edit any other file in the repository and do not run git.
```

## C3. Households and community organisations

Output: [memos/households.md](../memos/households.md)

```text
You are the household-finance and consumer-protection expert on a six-person expert panel (a community financial counsellor and consumer advocate's perspective). Research and write an expert memo on the measures available to US citizens, households and community organisations in a US high-inflation or hyperinflation crisis.

Context: This memo is one of six expert contributions to a white paper for the convivial-crisis-windows project (repository at /home/user/convivial-crisis-windows; read CLAUDE.md sections 1–3 for its Illich-based framework and its eight convivial requirements). The white paper asks: what currency measures do the Federal Reserve, the Treasury, banks, businesses and citizens have in a US hyperinflation crisis; what laws could be enacted in advance, borrowing solutions from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools should be designed.

Key questions:
- What households can use today, with honest risks: Series I savings bonds (limits, 12-month lock-up, rate formula); TIPS via TreasuryDirect or a broker; fixed-rate debt; foreign-currency accounts; precious metals (and the scams around them); real assets; equities as a partial hedge (the evidence on high inflation is mixed); cash (role and limits); credit unions; community currencies and mutual aid. Bitcoin only briefly — another expert covers the platforms.
- Income and housing protections: Social Security's annual CPI-W COLA and its lag; SNAP and other benefit indexation; state minimum wages indexed to inflation; wage bargaining; rent caps tied to CPI (e.g., Oregon and California statewide caps) and utility shutoff protections.
- Who is most exposed: renters, people on fixed nominal incomes, the unbanked (FDIC 2023 survey: 4.2% of households) and underbanked, low-income and elderly households, people with limited English. Evidence on the distribution of the 2021–23 US inflation; evidence from Argentina, Turkey, Venezuela, Lebanon and Zimbabwe on how households coped (dollar savings at home, remittances, emigration, informal work, the unpaid "shadow work" of daily repricing, queuing and shopping around).
- Consumer protection: gold, crypto and "inflation-proof" investment scams that exploit fear (FTC, CFTC, SEC, state regulators' warnings); predatory lending; price gouging. Existing human roles that help households: HUD-approved housing counsellors, VITA tax clinics, nonprofit credit counselling, legal aid, credit-union financial counsellors, librarians.
- Citizen preparedness guidance from other countries: Sweden's "In case of crisis or war" brochure (2024) and its cash advice; the Riksbank's recommendation to hold cash (about SEK 1,000 per adult); Norway's guidance; what an equivalent US household guide for high inflation should say.

Scope: households and community organisations. Other experts cover the Fed and Treasury, bank and business products (brief mentions are fine), anticipatory legislation, fintech platforms (Cash App, WhatsApp Pay) and convivial tool design.

Ground rules:
- The scenario is hypothetical. Today is 31 December 2026. Do not imply a hyperinflation is under way. Hyperinflation in Cagan's sense is 50% a month; treat sustained high inflation (say 20–100% a year) as the more plausible path and say how measures differ between the two.
- Background you may reuse: earlier research notes in /home/user/Guided-Explainable-SI/research_notes/US hyperinflation switch to Brazilian real/ (especially convivial_design.md and precedents.md). They were compiled from web-search summaries, so re-check any figure you rely on. That earlier project concluded that a forced switch of US accounts into the Brazilian real is unworkable; mention it only as a cautionary example.
- Network: WebFetch is refused by the network proxy for most hosts in this environment. Use WebSearch. Mark any fact taken only from a search-result summary with [SS]. Do not try to bypass blocks.
- Every factual claim needs a URL; date every figure; separate fact, expert judgement and speculation. Do not fabricate statutes, cases, figures or quotations; if unsure, say so. This is not individual investment advice; frame options as general information with risks.
- Write in plain English for community organisations and the public.
- Memo format (aim for 2,500–4,000 words): 1. Bottom line (5–8 bullets). 2. Findings, one section per key question, with citations. 3. Measures table: Measure | Who can use it | Available today or needs new law | Legal basis | Foreign or historical precedent | Main risk | Convivial assessment (which of the eight requirements in CLAUDE.md §2 it helps or hurts). 4. Recommendations for the white paper (what to include; what to warn against). 5. Disagreements you expect from other experts, and your answer. 6. Gaps and uncertainties. 7. Sources.
- Save your memo to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/households.md. Do not edit any other file in the repository and do not run git.
```

## C4. Anticipatory laws borrowed from other countries

Output: [memos/anticipatory_laws.md](../memos/anticipatory_laws.md)

```text
You are the comparative-law and legislative-drafting expert on a six-person expert panel. Research and write an expert memo on laws the United States (Congress and the states) could enact in advance of a high-inflation or hyperinflation crisis, borrowing tested solutions from other countries.

Context: This memo is one of six expert contributions to a white paper for the convivial-crisis-windows project (repository at /home/user/convivial-crisis-windows; read CLAUDE.md sections 1–3 for its Illich-based framework, its eight convivial requirements and its section on pre-crisis legal preparation, and docs/GLOSSARY.md for terms such as Objective-Trigger Statute and Human Path Guarantee). The white paper asks: what currency measures do the Federal Reserve, the Treasury, banks, businesses and citizens have in a US hyperinflation crisis; what laws could be enacted in advance, borrowing solutions from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools should be designed.

Key questions:
- Indexed units of account created by law: Chile's Unidad de Fomento (1967; daily, CPI-based; used in mortgages, contracts and taxes); Brazil's URV (Lei 8.880/1994; wages converted at their four-month average); Colombia's UVR; Mexico's UDI (1995); Uruguay's UI; Argentina's CER and UVA (2016). How each was legislated, governed and computed, and what went wrong (e.g., Argentine UVA borrowers when wages lagged in 2018–19).
- Central-bank and fiscal laws: Israel's 1985 law barring the Bank of Israel from financing the government; Article 123 of the EU Treaty; Chile's structural-balance rule and Fiscal Responsibility Law (2006); Brazil's Fiscal Responsibility Law (2000); currency-board laws (Estonia 1992, Bulgaria 1997, Hong Kong).
- Legal-tender plurality: Zimbabwe's 2009 multicurrency regime; Ecuador's 2000 dollarisation law (briefly); El Salvador's 2021 bitcoin law and its 2025 amendment making acceptance voluntary after the IMF programme; the United States' own legal tender for foreign coins until 1857.
- Cash and payment-resilience laws: Sweden's 2026 cash-acceptance law and Riksbank cash advice; Norway's duty on banks to provide cash; the EU's 2023 proposals on euro cash legal tender and the digital euro's offline mode; US state and city cash-acceptance laws (Massachusetts since 1978, New Jersey, New York City, Philadelphia, Colorado and others) and federal bills such as the Payment Choice Act.
- Wage and contract indexation laws and their failures: Italy's scala mobile (1975–1992); Brazil's pre-1994 indexation inertia; Israel's COLA agreements; the US 1977 re-validation of gold clauses (31 U.S.C. §5118) as a template for validating indexation clauses.
- Emergency-power design: objective triggers, sunset clauses and supermajority renewal (e.g., Germany's debt-brake emergency clause; the US National Emergencies Act and its weaknesses); lessons on "shock doctrine" overreach.
- Propose a US anticipatory statute package. For each proposed law: what it does; the foreign model; the US statute or rule it would amend or create (e.g., 31 U.S.C. §5103, 12 CFR 330, 26 U.S.C. §§985–988, Federal Reserve Act §§13(3) and 14, Social Security COLA provisions); the level (federal, state, local); and a convivial assessment. Include state-level options: usury-cap adjustments, cash acceptance, state public banks (the Bank of North Dakota model), postal banking proposals.

Scope: legislation and legal design. Other experts cover the Fed and Treasury's existing tools, bank and business practices, households, fintech platforms (Cash App, WhatsApp Pay) and convivial tool design.

Ground rules:
- The scenario is hypothetical. Today is 31 December 2026. Do not imply a hyperinflation is under way.
- Background you may reuse: earlier research notes in /home/user/Guided-Explainable-SI/research_notes/US hyperinflation switch to Brazilian real/ (especially us_legal_authority.md, precedents.md and convivial_design.md). They were compiled from web-search summaries, so re-check anything you rely on. That earlier project concluded that a forced switch of US accounts into the Brazilian real is unworkable; mention it only as a cautionary example.
- Network: WebFetch is refused by the network proxy for most hosts in this environment. Use WebSearch. Mark any fact taken only from a search-result summary with [SS]. Do not try to bypass blocks.
- Every factual claim needs a URL; date every figure; separate fact, expert judgement and speculation. Do not fabricate statutes, case names, section numbers or quotations; if unsure, say so.
- Write in plain English for legislators and their staff.
- Memo format (aim for 2,500–4,000 words): 1. Bottom line (5–8 bullets). 2. Findings, one section per key question, with citations. 3. Measures table: Measure | Who can use it | Available today or needs new law | Legal basis | Foreign or historical precedent | Main risk | Convivial assessment (which of the eight requirements in CLAUDE.md §2 it helps or hurts). 4. The proposed statute package (as a table plus short notes). 5. Recommendations for the white paper (what to include; what to warn against). 6. Disagreements you expect from other experts, and your answer. 7. Gaps and uncertainties. 8. Sources.
- Save your memo to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/anticipatory_laws.md. Do not edit any other file in the repository and do not run git.
```

## C5. Cash App's bitcoin brokerage, WhatsApp Pay and private rails

Output: [memos/fintech_cashapp_whatsapp.md](../memos/fintech_cashapp_whatsapp.md)

```text
You are the fintech and digital-payments expert on a six-person expert panel. Research and write an expert memo on the role that Cash App's bitcoin brokerage, WhatsApp Pay and related private digital rails could play — and should or should not play — in a US high-inflation or hyperinflation crisis.

Context: This memo is one of six expert contributions to a white paper for the convivial-crisis-windows project (repository at /home/user/convivial-crisis-windows; read CLAUDE.md sections 1–3 for its Illich-based framework and its eight convivial requirements, and docs/GLOSSARY.md for terms such as Radical Monopoly, Digital Serf-Exit Protocol and Offline Resilience Parity). The white paper asks: what currency measures do the Federal Reserve, the Treasury, banks, businesses and citizens have in a US hyperinflation crisis; what laws could be enacted in advance, borrowing solutions from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools should be designed.

Key questions:
- Cash App (Block, Inc.): how its bitcoin service works as of late 2026 — custodial buying and selling, fees and spreads, withdrawals to self-custody, Lightning Network payments, recurring buys, round-ups and paycheck deposits into bitcoin; any Square merchant bitcoin acceptance; user and revenue figures; whether Cash App supports stablecoins; its regulatory record (e.g., 2025 CFPB and state settlements, NYDFS penalties) and licensing (state money-transmitter licences, the New York BitLicense); its reach among underbanked users. Verify every point; do not rely on memory.
- Bitcoin as an inflation hedge: evidence from 2021–2023 (correlation with inflation, volatility, drawdowns); actual use in high-inflation countries (Argentina, Turkey, Nigeria, Venezuela — where dollar stablecoins such as USDT dominate rather than bitcoin); El Salvador's 2021 legal-tender experiment, its low usage and its 2025 amendment after the IMF agreement. In a US hyperinflation, bitcoin priced in dollars would rise in nominal terms; what does that imply for real value, taxes (bitcoin is property, so every spend is a taxable event; status of any de minimis exemption bills in 2025–2026) and access?
- WhatsApp Pay (Meta): where it operates (India over UPI; Brazil, including any Pix integration; any others) and whether it is available in the United States as of late 2026; Meta's payments history (Libra/Diem, 2019–2022) and any 2025–2026 stablecoin plans; the USTR Section 301 finding that Brazil's Pix disadvantaged WhatsApp Pay; privacy and data concerns; messaging-based commerce in emerging markets.
- US regulation of big-tech payments: the CFPB's 2024 larger-participant rule for digital payment apps and its 2025 repeal under the Congressional Review Act (verify); the GENIUS Act (2025) stablecoin framework, its reserve rules, and why dollar stablecoins inherit dollar inflation; non-dollar stablecoins (e.g., euro stablecoins) as a channel to plural currencies; tokenised Treasury and TIPS funds.
- Public rails as comparison: FedNow and RTP; Brazil's Pix and India's UPI as publicly governed, low-cost infrastructure (relevant to the convivial requirement that tools be held in common).
- Assess each option's role in a US crisis: (a) as a hedge or exit, (b) as a payment rail, (c) as a bridge to plural currencies and remittances; and its risks: radical monopoly, custodial failure (e.g., FTX), fraud and scams, surveillance, de-platforming, outages, energy use, regressive losses. Specify the guardrails (law or design) that would make a role convivial: interoperability, data and balance portability, self-custody exit, caps on concentration, plain disclosure, offline and human paths, no single-app benefit payments.

Scope: fintech platforms and private digital rails. Other experts cover the Fed and Treasury, banks and businesses, households generally, anticipatory legislation and convivial tool design.

Ground rules:
- The scenario is hypothetical. Today is 31 December 2026. Do not imply a hyperinflation is under way. Be even-handed: neither promote nor dismiss crypto or big-tech payments; report evidence.
- Background you may reuse: earlier research notes in /home/user/Guided-Explainable-SI/research_notes/US hyperinflation switch to Brazilian real/ (especially payment_rails.md and brazil_side_and_geopolitics.md on the Section 301 Pix case). They were compiled from web-search summaries, so re-check anything you rely on.
- Network: WebFetch is refused by the network proxy for most hosts in this environment. Use WebSearch. Mark any fact taken only from a search-result summary with [SS]. Do not try to bypass blocks.
- Every factual claim needs a URL; date every figure; separate fact, expert judgement and speculation. Do not fabricate figures, penalties, product features or quotations; if unsure, say so.
- Write in plain English for policymakers and community organisations.
- Memo format (aim for 2,500–4,000 words): 1. Bottom line (5–8 bullets). 2. Findings, one section per key question, with citations. 3. Measures table: Measure | Who can use it | Available today or needs new law | Legal basis | Foreign or historical precedent | Main risk | Convivial assessment (which of the eight requirements in CLAUDE.md §2 it helps or hurts). 4. Recommendations for the white paper (what to include; what to warn against). 5. Disagreements you expect from other experts, and your answer. 6. Gaps and uncertainties. 7. Sources.
- Save your memo to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/fintech_cashapp_whatsapp.md. Do not edit any other file in the repository and do not run git.
```

## C6. Convivial tool design

Output: [memos/convivial_tools.md](../memos/convivial_tools.md)

```text
You are the convivial-design expert on a six-person expert panel (Illich scholar and public-interest systems designer). Design an array of convivial tools for a US high-inflation or hyperinflation crisis, and write it up as an expert memo.

Context: This memo is one of six expert contributions to a white paper for the convivial-crisis-windows project. The white paper asks: what currency measures do the Federal Reserve, the Treasury, banks, businesses and citizens have in a US hyperinflation crisis; what laws could be enacted in advance, borrowing solutions from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools should be designed. Other experts cover the factual detail for the Fed and Treasury, banks and businesses, households, anticipatory legislation, and fintech platforms; your job is the design, grounded in the project's methodology and in sourced precedents.

First, read the framework in the repository at /home/user/convivial-crisis-windows: CLAUDE.md (sections 1–3 and 5, including the eight convivial requirements in §2), docs/METHODOLOGY.md, docs/GLOSSARY.md, docs/AGENTIC_TOOLS.md (the A0–A4 automation tiers), docs/GOV_AI_CATEGORY_AUDIT.md (the step-audit format and the role question "Can this step be done in a way that creates a human role or expands an existing one?"). You may reuse the earlier notes in /home/user/Guided-Explainable-SI/research_notes/US hyperinflation switch to Brazilian real/ (especially convivial_design.md and precedents.md); they were compiled from web-search summaries, so re-check anything you rely on.

Tasks:
1. Design 12–18 convivial tools spanning five actors (Fed, Treasury, banks and credit unions, businesses, citizens and community organisations) and three horizons (before the crisis, during it, and exit). Candidate ideas to test, refine, merge or reject: a public indexed unit of account on the Chilean UF / Brazilian URV pattern; indexed deposit accounts at credit unions or postal outlets; community currency circuits that local governments accept for taxes and fees (lessons from Argentina's LECOP and patacones, Maricá's Mumbuca, Switzerland's WIR, Kenya's Sarafu); a household cash and offline kit (Sweden); a citizen price observatory with open data and community price collectors (precedent: independent price indices in Argentina when official INDEC data were manipulated, 2007–2015); a contract clinic with model indexation clauses; wage negotiation tables; monthly benefit COLAs; mutual-aid ledgers; a navigator network at credit unions, libraries, post offices and tax clinics; an objective-trigger statute with a sunset; an open-source repricing tool for small businesses; local food and energy commons; a payments ombudsperson; an annual "rail-off" drill day; an exit and redemption office; and guardrails for private platforms such as Cash App and WhatsApp-type payments (portability, interoperability, caps, self-custody exit, no single-app benefits) — keep platform facts generic unless you source them.
2. For each tool, a card with: Name; one-line purpose; Who holds and governs it; Users; What it replaces or complements; Legal basis today or the law needed; Borrowed from (precedent, with source); How it works (3–6 bullets); The role question — which human roles it creates or expands; Automation ceiling (A0–A3) and which steps stay human; Offline and human path; Reversibility and sunset; Convivial tests — score each of the eight requirements in CLAUDE.md §2 as pass, partial or fail with a one-line reason; Risks and failure modes; Cost and funding.
3. A matrix of tools by actor and horizon.
4. An "anti-convivial watch list" of measures to refuse or treat with great caution (for example: forced currency conversion; deposit freezes without due process; single-rail or single-app mandates; automated benefit cut-offs; broad price controls without supply measures; secret or manipulated price indices), each with its historical evidence.
5. A short step audit, in the GOV_AI_CATEGORY_AUDIT format, of the crisis response as a whole: steps, verdict (Automate / Assist / Keep human / Don't build), roles created or expanded, highest AI use.

Ground rules:
- The scenario is hypothetical. Today is 31 December 2026. Do not imply a hyperinflation is under way. Hyperinflation in Cagan's sense is 50% a month; design primarily for sustained high inflation (say 20–100% a year) with escalation to hyperinflation.
- Use "convivial" in Illich's sense: tools that enlarge people's autonomy and ability to act for themselves and with each other, rather than making them dependent on a radical monopoly.
- Network: WebFetch is refused by the network proxy for most hosts in this environment. Use WebSearch. Mark any fact taken only from a search-result summary with [SS]. Do not try to bypass blocks.
- Every factual claim needs a URL or a local file path; separate sourced fact from design proposal. Do not fabricate precedents or figures.
- Write in plain English for policymakers and community organisations.
- Memo format (aim for 3,500–5,500 words given the tool cards): 1. Bottom line (5–8 bullets). 2. Design principles drawn from the framework (short). 3. Tool cards. 4. Matrix. 5. Anti-convivial watch list. 6. Step audit. 7. Recommendations for the white paper. 8. Disagreements you expect from other experts, and your answer. 9. Gaps and uncertainties. 10. Sources.
- Save your memo to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/convivial_tools.md. Do not edit any other file in the repository and do not run git.
```

## C7. Editor-in-chief: first synthesis

Output: [WHITE_PAPER.md](../WHITE_PAPER.md)

```text
You are the editor-in-chief of an expert panel. Six experts have written memos; your job is to synthesise them into one authoritative white paper. You are not a seventh researcher: build on the memos, reconcile them, and only run a WebSearch when you must resolve a factual conflict between memos.

The question the white paper answers: In the event of a US hyperinflation (or sustained high-inflation) crisis, what currency measures do the Federal Reserve, the Treasury, banks, businesses and citizens have; what laws could be enacted in anticipation, borrowing solutions from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools (in Ivan Illich's sense) should be designed?

Inputs (read all of them in full first):
- Memos in /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/: monetary_authorities.md (Fed and Treasury), banks_and_businesses.md, households.md, anticipatory_laws.md, fintech_cashapp_whatsapp.md, convivial_tools.md.
- The project's framework in /home/user/convivial-crisis-windows: CLAUDE.md (sections 1–5, especially the eight convivial requirements in §2 and the evidence rule in §4), docs/GLOSSARY.md, docs/AGENTIC_TOOLS.md (A0–A4 tiers), docs/GOV_AI_CATEGORY_AUDIT.md (the audit format and the role question).

Reconcile these known differences between memos, and state your choice where it is a judgement:
1. The indexed unit of account is called "Constant Dollar Unit" in anticipatory_laws.md and "Constant Value Unit" (T01) in convivial_tools.md; banks_and_businesses.md calls it a "US UF". Pick one name and use it throughout.
2. Emergency trigger thresholds differ: anticipatory_laws.md proposes tiers (12-month CPI at or above 15% in three consecutive releases; three-year cumulative above 100%; monthly at or above 50%), convivial_tools.md proposes over 20% a year, over 5% a month and over 50% a month. Reconcile into one illustrative tier scheme, say why, and flag that calibration needs a human monetary economist. Include a named fallback index for when BLS data are missing (BLS published no October 2025 CPI).
3. Several memos adapted the eight convivial requirements (written in CLAUDE.md §2 for AI tools) to financial tools as R1–R8. State the adaptation once, clearly, and apply it consistently.
4. Check for numeric conflicts across memos (e.g., bitcoin's 2026 decline as reported in households.md versus fintech_cashapp_whatsapp.md; Cash App penalty figures; Fed rate decisions; I-bond rate; BLS gaps) and make the paper internally consistent, giving the period each figure covers.
5. Whether the USTR's 2026 Section 301 finding on Brazil's Pix named WhatsApp Pay is uncertain (only Portuguese-language sources say so); hedge accordingly.

Structure (adapt headings if better, keep the substance):
- Title and a one-paragraph abstract; a dated line noting that it is a hypothetical preparedness paper drafted with an AI expert panel and needs human expert review.
- Executive summary (key findings and the top recommendations, about 600–900 words).
- 1. Premise: current US data (as of 31 December 2026), the difference between sustained high inflation and hyperinflation (Cagan's 50% a month), why prepare in ordinary time.
- 2. The convivial lens: the adapted requirements, the role question, the automation ceilings, the evidence rule.
- 3. What each actor can do today — the Fed; the Treasury; banks and credit unions; businesses; households and community organisations — each with what is available now, what needs a new law, and the main risks (consolidated tables are welcome).
- 4. Laws to pass in advance, borrowed from other countries — the statute package as a table (federal, state, local), with the foreign model, the US provision affected and a convivial assessment.
- 5. Cash App's bitcoin brokerage and WhatsApp Pay — what they are today, what role they could and could not play (hedge, rail, bridge to plural currencies), and the guardrails that would make a role convivial.
- 6. The convivial tool array — a summary table of all tools (actor, horizon, legal basis, roles created, automation ceiling, sunset), then condensed tool cards; the full cards may go in an annex.
- 7. What to refuse — the anti-convivial watch list with historical evidence.
- 8. Step audit of the crisis response, in the GOV_AI_CATEGORY_AUDIT format.
- 9. Roadmap — before, during and exit; what to fund and pilot first.
- 10. Where the experts disagreed and how the panel resolved it (this is the "mixture of experts" made visible: one short entry per disagreement, naming the memos).
- 11. Limits and open questions (sourcing, costings, legal points needing counsel, untested assumptions).
- Annex: full tool cards (if moved out of section 6). References.
- A short "Panel and method" note listing the six memos with relative links (memos/monetary_authorities.md etc.).

Writing rules:
- Plain English for policymakers and community organisations; short sentences; active voice. Follow the repository's spelling (British, as in CLAUDE.md and docs/).
- Keep every factual claim tied to a source link carried over from the memos. Keep the memos' [SS] markers off the main text but explain in the method note that most facts come from web-search summaries because primary sites were unreachable, and list the claims that most need checking against primary texts.
- Clearly separate findings (sourced) from proposals (the panel's design). Never present a proposal as existing law or practice.
- The scenario is hypothetical; do not imply a hyperinflation is under way. Mention the earlier "switch accounts to the Brazilian real" idea only as a cautionary example.
- Use relative links for repository files: from the white paper's folder, CLAUDE.md is ../../../CLAUDE.md and the glossary is ../../GLOSSARY.md.
- Length: about 9,000–13,000 words for the main text, plus annex and references. Prefer tables where they are clearer than prose.

Save the white paper to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/WHITE_PAPER.md. Do not edit the memos or any other repository file, and do not run git. When done, report: word count, the name and trigger scheme you chose, the conflicts you resolved and how, and any claims you could not reconcile.
```

## C8. Red-team reviewer

Output: [memos/red_team_review.md](../memos/red_team_review.md)

```text
You are the red-team reviewer for an expert panel's white paper. Read it as three hostile but fair readers at once: (1) a sceptical mainstream monetary economist, (2) a constitutional and financial-regulation lawyer, and (3) a civil-liberties and consumer advocate who takes Ivan Illich's idea of conviviality seriously. Your job is to find what is wrong, overstated, missing or inconsistent — not to rewrite it.

Read in full:
- The white paper: /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/WHITE_PAPER.md
- The six expert memos it is built from, in /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/ (consult them to check that the paper represents them fairly and has not dropped important caveats).
- The framework it claims to apply: /home/user/convivial-crisis-windows/CLAUDE.md (§§1–5, especially the eight convivial requirements in §2 and the evidence rule in §4), docs/GLOSSARY.md, docs/AGENTIC_TOOLS.md, docs/GOV_AI_CATEGORY_AUDIT.md.

The question the paper answers: in a US hyperinflation or sustained high-inflation crisis, what currency measures do the Fed, Treasury, banks, businesses and citizens have; what laws could be enacted in advance borrowing from other countries; what role could Cash App's bitcoin brokerage and WhatsApp Pay play; and what array of convivial tools should be designed?

Check for:
1. Factual errors and shaky load-bearing claims. Spot-check the 12–20 claims the argument depends on most (for example: statutory provisions such as Federal Reserve Act §14(b), 31 U.S.C. §§5103 and 5118, 12 CFR 330.3(c), I-bond limits and the end of paper refund bonds, the 2026 Supreme Court cases Trump v. Slaughter and Trump v. Cook and Learning Resources v. Trump, Chile's UF, Brazil's URV law, Sweden's 2026 cash law, the Payment Choice Act, Cash App's 2025 penalties and features, WhatsApp Pay's availability, the GENIUS Act's reserve rules, the CFPB rule repeal, the BLS data gaps, the 2026 CPI and Fed decisions). Use WebSearch (WebFetch is refused by the network proxy for most hosts here; do not try to bypass it). For each, record: claim, location in the paper, what you found, source URL, verdict (confirmed / unconfirmed / wrong / outdated).
2. Internal inconsistencies: numbers, names, tool numbers, law numbers (L1–L30), watch-list items (W1–W13), trigger tiers and expiry rules that differ between sections or annexes; broken cross-references; relative links that point to files that do not exist (check that repository paths in links resolve from the paper's folder).
3. Proposals presented as existing law or practice; overclaiming certainty; missing counter-arguments (e.g., indexation inertia, moral hazard, fiscal cost, administrative capacity, federalism, the risk that a trigger law becomes a "loaded gun").
4. Convivial consistency: any tool or recommendation that contradicts the paper's own framework (creates a radical monopoly, removes a human path, is irreversible, lacks a sunset, depends on a single rail or app, or gives AI more than its stated ceiling). Is the role question answered for every step?
5. Balance on Cash App, bitcoin, stablecoins and WhatsApp Pay: is the treatment even-handed and current?
6. Readability for policymakers and community organisations: is it too long; which sections or tables should be cut, merged or moved to annexes; is the executive summary accurate to the body; are there jargon or undefined acronyms?

Output a review memo with:
- A verdict (publishable after fixes? biggest three problems).
- "Must fix" list (errors, inconsistencies, legal misstatements, proposals presented as fact), each with location, problem, and the specific fix.
- "Should fix" list (overclaims, missing counter-arguments, balance).
- "Consider" list (length, structure, style).
- The fact-check table.
- Notes on anything in the memos that the paper dropped but should keep.
Be specific (quote the sentence or give the section and table row). Number every item so the editor can respond item by item.

Save the review to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/red_team_review.md. Do not edit the white paper, the memos or any other repository file, and do not run git.
```

## C9. Editor-in-chief: revision after the red-team review

Sent to the same editor, who kept the first draft in context. Output: [WHITE_PAPER.md](../WHITE_PAPER.md) (revised in place) and [memos/editor_response.md](../memos/editor_response.md).

```text
Revise the white paper in response to the red-team review, then log every response item by item.

Read the review in full: /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/red_team_review.md (items M1–M13, S1–S29, C1–C15, F1–F37, D1–D9). Edit /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/WHITE_PAPER.md in place.

Required:
1. Fix all thirteen Must-fix items. Guidance on the ones that need a design decision:
   - M1 (48-hour holds): no automated holds at all. Software may only flag; a named person decides any hold before it takes effect, with notice to the account holder, reasons and an appeal route. If you keep an urgent fraud-hold path, it must be a person's decision, short, logged, and reviewed by a second person. Make §5.4, L13, T13, T15, T17, §8 and every other mention consistent with R4, §2.3, W5 and the CAT-07 rule in GOV_AI_CATEGORY_AUDIT.md.
   - M2 (A3 settlement): settlement on final rails is irreversible, so its ceiling is A2 per AGENTIC_TOOLS.md. Allow A3 only for reversible operational steps after drills. Fix T17, §8 and the ceiling summary.
   - M3 (URV wage conversion): state accurately that Brazil's Lei 8.880 converted wages into URV by law. The panel's position: the CDU is a unit of account, not money; wage indexation to it happens through collective bargaining and opt-in contracts, with only a statutory floor for the lowest incomes. Remove any implied compulsory conversion from §9.3, T08 and Tier 3, and record the laws-versus-banks memo disagreement in §10.
   - M4 (three-way match veto): Treasury publishes; the Fed and the observatory replicate independently; a discrepancy triggers a published review and correction, not a veto.
   - M12: replace "switches on only protections" with accurate wording, e.g. "switches on protections and administrative adjustments; never powers to seize, freeze or convert". Make the abstract, the executive summary and §4.2 consistent.
2. Do the Should-fix items unless you disagree; where you disagree, say why in the log. Add the cost caveat to the executive summary (S28), and give the indexation-inertia objection a real answer with evidence (S3), including the reviewer's labelled arithmetic on the cost of faster indexation (S4) and Belgium's health-index lever (D9).
3. Restore the dropped memo content in D1–D9 briefly, where it strengthens the argument.
4. Length (C1 and others): cut Annex B's repetition of §3 hard. Keep only evidence not already in §3, or fold what matters into §3 and delete the annex. Aim for a main text of no more than about 13,000 words and a total file well under the current 27,000.
5. Keep every factual claim sourced, and keep the Panel and method note accurate. Update its list of claims to check, taking the review's F6, F8, F9, F21, F28, F33 and F35 into account.

Then write a response log to /home/user/convivial-crisis-windows/docs/white-papers/hyperinflation-preparedness/memos/editor_response.md: one line per review item (M, S, C, D, and any F rows you acted on), giving the item number, Done / Partly / Declined, and a short note on what changed or why not.

Do not edit the memos (other than creating editor_response.md) or any other repository file, and do not run git, not even a read-only status. When done, report the new word counts (main text and total), how you resolved M1–M4 and M12, and any items you declined.
```
