<!-- Mirror of the "AI category audit" tab in the city lab proposals (Dec 2026). Edit the doc, then re-export. -->

# Convivial AI audit: nine categories a government can put out to bid

Each category listed on [specialtyconsultants.co/interstate](https://specialtyconsultants.co/interstate/) is broken into its steps, and every step gets the same question: can this be done in a way that creates a human role or expands an existing one? The answer decides whether a machine does the step, assists a person, or stays out. Each category ends with the pros and cons of automating it, both in the service itself and in the build.

## At a glance

Every category can create or expand human roles, and every category has at least one step that must stay with a person. The safest first pilots are translation, predictive infrastructure, comment synthesis and the city’s own spending checks; fraud scoring of residents comes last, if at all.

| Category | Start here? | Must stay human | Human roles it can create or expand | Highest AI use |
| --- | --- | --- | --- | --- |
| CAT-01 Resident service assistants | Pilot with care | Interpreting law or eligibility; the handoff | Knowledge editors; benefit and permit navigators; community interpreters | Retrieve and summarize, for residents |
| CAT-02 Proactive eligibility and benefits | Pilot outreach only | Any denial, reduction or clawback | Outreach caseworkers; data steward | Draft and analyze |
| CAT-03 Plain-language and translation | Yes, first | Sign-off on high-stakes notices; which languages | Plain-language editors; paid community language reviewers | Draft and analyze |
| CAT-04 Predictive infrastructure | Yes, first | Safety calls by licensed engineers | Asset engineers; field technicians; community liaisons | Draft and analyze; act with approval on routine scheduling |
| CAT-05 Document and records processing | Yes, with confidence thresholds | Consequential decisions; redaction sign-off; retention | Records quality reviewers; exception handlers | Draft and analyze; act with approval on routing |
| CAT-06 Public-comment synthesis | Yes, first | Weighing public views; final sign-off | Engagement staff; paid resident synthesis panel | Draft and analyze |
| CAT-07 Fraud and anomaly detection | City spending yes; residents last, if ever | Every fraud finding and penalty | Internal auditors; investigators; independent audit panel | Draft and analyze, flags only |
| CAT-08 Permitting and case workflow | Yes (Louisville’s pilot) | Approval or denial | Permit coaches for small applicants; plan reviewers on complex cases | Act with approval on routing |
| CAT-09 Custom | Only with the nine questions answered | Defining the problem | Named in a required role impact statement | Set per proposal |

## How to read the audit

Each step gets one of four verdicts, an answer to the role question, and the highest AI use the step allows.

| Verdict | Meaning |
| --- | --- |
| Automate | The machine does the step; people spot-check and can override any result |
| Assist | The machine drafts, ranks or flags; a named person decides |
| Keep human | No AI in the step itself, though AI may help around it |
| Don’t build | The step should not be automated at all |

AI ceilings follow the methodology’s tiers: **Retrieve and summarize** (read-only, cited), **Draft and analyze** (a named person reviews every output), **Act with approval** (bounded actions, each approved and reversible) and **None**. The pros and cons under each category are split into the **service**, meaning the process residents and staff experience, and the **build**, meaning procurement, data, integration and upkeep.

## CAT-01 · Resident service assistants

Automate routine answers drawn only from city-approved content; keep the interpretation of law and the handoff human. Done this way, the assistant turns 311 agents into knowledge editors and navigators rather than replacing them.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Answering routine facts (hours, fees, locations) | Automate, from city-approved pages only, citing the page | Yes: 311 agents become knowledge editors who own and correct the answer library | Retrieve and summarize |
| Questions about rights, eligibility or legal duties | Assist staff, not residents: the assistant gives the official text and offers a person | Yes: benefit and permit navigators take these questions, with AI drafting for them | Draft and analyze, staff-facing only |
| Translating and voicing conversations | Automate routine exchanges; human interpreters for consequential ones | Yes: paid community interpreters on call; bilingual staff as reviewers | Draft and analyze |
| Handing off to a person | Keep human: “talk to a person” works in one step, in any language, and phone and counter hours do not shrink | Yes: a warm-handoff desk that receives the conversation so far | None |
| After-hours requests | Automate intake; anything urgent goes to on-call staff | Yes: the on-call rota gets clearer, earlier information | Act with approval, for routing |
| Learning from unanswered questions | Assist: AI clusters the gaps; staff decide what to fix | Yes: a service-design analyst role | Draft and analyze |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Answers at any hour and in more languages; shorter queues for residents who need a person | Confident wrong answers: New York’s MyCity chatbot told businesses they could take workers’ tips and refuse housing vouchers ([The Markup](https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law)). Residents rephrase questions for a machine (shadow work), and if phone and counter hours are cut the assistant becomes a radical monopoly |
| In the build | Forces the city to clean up and publish its knowledge base, which helps staff and residents anyway; reusable across departments | Lock-in to one vendor’s platform; the knowledge base becomes a permanent upkeep cost; testing in every language takes staff time; resident conversations become records to secure and retain |

**Convivial requirements at risk:** it stays optional; a human path stays open; it builds competence rather than training residents to phrase things for a machine.

## CAT-02 · Proactive eligibility and benefits

Use AI to find people who are owed help and to pre-fill their paperwork; never let it take help away. The same matching machinery can be turned to clawbacks, so the line between offering and denying must be written into the contract.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Finding residents who are likely eligible | Assist: matching only on data residents agreed to share; caseworkers review the outreach list | Yes: caseworkers move from processing paperwork to proactive outreach by phone, visit and library sessions | Draft and analyze |
| Pre-filling applications and renewals | Automate the pre-fill; the resident confirms or corrects every field | Yes: caseworkers handle corrections and the cases the data gets wrong | Act with approval (the resident’s) |
| The one-click confirmation | Automate, with paper and in-person routes at equal standing | Yes: community navigators at libraries and service centres help people confirm | Retrieve and summarize |
| Denials, reductions and clawbacks | Keep human: a named person decides and signs, with reasons and an appeal route | Yes: this is where caseworker judgement matters most | None |
| Linking data across agencies | Keep human governance: data-sharing agreements and consent tiers set by people | Yes: a data steward or privacy officer role | None for the governance itself |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Reaches eligible people who never apply; removes paperwork residents now do themselves (shadow work); moves the burden from resident to government | Errors scale fast: Australia’s Robodebt raised debts by income averaging that a Royal Commission found inconsistent with the law ([LSJ](https://lsj.com.au/articles/crude-cruel-and-unlawful-robodebt-royal-commission-findings/)). People missing from the data (informal workers, recent arrivals) stay invisible, and pervasive matching can feel like surveillance |
| In the build | Data-sharing agreements made now are pre-stack for a disaster, when benefit claims surge | Legal work on data linkage; consent design; bias testing before launch and after; a permanent audit cost |

**Convivial requirements at risk:** a human path stays open; it is held in common (who controls the linked data); it amplifies no one by default (whose data is complete enough to be found).

## CAT-03 · Plain-language and translation

A strong first pilot: AI drafts, people sign. Done well, it creates paid roles for community language reviewers and gives the city a translation memory and glossary it owns.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Drafting plain-language versions of routine notices | Automate the draft; an editor signs it off | Yes: a plain-language editor role, or an expanded communications role | Draft and analyze |
| Translating routine content | Automate, with spot-checks in every language | Yes: paid community reviewers for each language, building local translation capacity | Draft and analyze |
| High-stakes content (legal notices, benefit decisions, ordinances, emergency alerts) | Assist only: a qualified person reviews before release; emergency alerts are translated and approved in advance | Yes: certified translators and legal reviewers for the notices that carry rights | Draft and analyze |
| Readability scoring and checks | Automate: scores and flags; the editor decides | Expands editors’ reach rather than creating a role | Retrieve and summarize |
| Choosing which languages and which documents | Keep human, with community input on who needs what | Yes: community language liaisons | None |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Every notice available in plain language and in more languages, at publication rather than weeks later | Legal meaning can shift in simplification or translation; quality drops for languages with less training data; residents may trust a confident but wrong translation |
| In the build | Cheap to pilot; builds a glossary and translation memory the city keeps | Needs a reviewer pool for every language; translation memory must be exportable in an open format or it locks the city to one vendor |

**Convivial requirements at risk:** it builds competence (only if reviewers are paid and trained, not replaced); it is held in common (who owns the translation memory).

## CAT-04 · Predictive infrastructure

Low personal-data risk and a direct gain for maintenance, so a good first pilot. The catch is equity: forecasts fed by 311 reports favour the neighbourhoods that report most, so people must fill the gaps the data leaves.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Collecting and fusing sensor, weather and 311 data | Automate, with no tracking of individuals | Yes: field technicians install and maintain the sensors | Act with approval, for configuration changes |
| Forecasting failures (water mains, potholes, bridge stress) | Assist: the model ranks risk; engineers decide the work orders | Yes: asset-management engineers; inspectors who check what the model predicts | Draft and analyze |
| Correcting for neighbourhoods that report less | Keep human: outreach in under-reporting areas, and a check that work orders are spread fairly | Yes: community liaisons who gather reports where 311 use is low | None |
| Scheduling routine work | Assist; routine scheduling can run with crew-lead approval | Expands crew leads’ planning role | Act with approval |
| Structural safety decisions | Keep human: a licensed engineer signs | Keeps and strengthens the engineer’s authority | None |
| Running when the model or network is down | Keep human: manual inspection schedules stay in force | Yes: inspection crews remain the fallback | None |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Fewer breaks, closures and emergency repairs; maintenance money spent where failure is likeliest | Neighbourhoods that report less get less; false confidence can defer inspections the model rated low risk |
| In the build | Builds asset data the city owns and strengthens its maintenance budget case (a maintenance commons) | Sensors are a permanent upkeep cost; a vendor may hold the city’s infrastructure model; connected control networks add attack surface; everything depends on power and connectivity |

**Convivial requirements at risk:** it stays optional (manual schedules as fallback); it is held in common (city ownership of the model and data); it amplifies no one by default (reporting bias).

## CAT-05 · Document and records processing

Automate sorting and extraction behind confidence thresholds; keep consequential decisions, redaction sign-off and retention with people. Louisville’s existing rule that generative-AI output is a preliminary draft fits this category directly ([25-ORD-365](https://www.ag.ky.gov/Resources/orom/2025/25-ORD-365.pdf)).

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Intake and classification | Automate routing; staff correct misfiled items | Yes: records clerks become quality reviewers and exception handlers | Act with approval |
| Extracting data into systems | Automate above a confidence threshold; anything below goes to a person | Yes: exception handling becomes a defined, trained role | Draft and analyze |
| Summaries for decision-makers | Assist: every summary links to its source pages; consequential decisions are made on the original | Expands analysts’ reach; a reviewer checks summaries for omissions | Draft and analyze |
| Redaction for public-records requests | Assist: AI proposes redactions; the records officer approves each one | Yes: records officers spend time on judgement, not blacking out | Draft and analyze |
| Consequential decisions (permits, case outcomes) | Keep human, as the category itself requires | Keeps decision-makers’ authority | None |
| Retention and disposal | Keep human, under records law | Records manager role unchanged | None |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Backlogs clear; faster answers to applicants and records requests | A summary can leave out the one fact that matters; extraction errors spread into other systems; redaction can go too far or not far enough |
| In the build | Digitized records, which add resilience if offline copies are kept; less drudge work for staff | Sensitive files pass through a vendor’s systems; prompts and outputs become public records to manage, as the 2025 Attorney General decision shows; migration and integration costs |

**Convivial requirements at risk:** it can be inspected (sources linked from every summary); a human path stays open for every decision.

## CAT-06 · Public-comment synthesis

A good first pilot if the method is published and residents check the result. The UK government’s Consult tool analysed more than 50,000 responses to one review in two hours and reports accuracy comparable to human analysts; it makes no decisions ([GOV.UK](https://www.gov.uk/government/news/ground-breaking-use-of-ai-saves-taxpayers-money-and-delivers-greater-government-efficiency); [transparency record](https://www.gov.uk/algorithmic-transparency-records/dsit-consult)). The council still weighs the views; the machine only makes them readable.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Collecting comments (paper, phone, meetings, online) | Keep the human channels; AI may transcribe | Yes: engagement staff run more in-person sessions in under-heard neighbourhoods | Draft and analyze, for transcription |
| Clustering comments into themes | Automate, with the method published | Expands analysts’ reach | Draft and analyze |
| Surfacing minority and rare views | Assist: AI flags rare views; an analyst makes sure they appear | Yes: a paid resident panel checks that its neighbours’ views survived the synthesis | Draft and analyze |
| Writing the synthesis for council | Assist: AI drafts; staff edit; the resident panel reviews; every comment stays readable in full | Yes: staff become editors of the record, not tallyers | Draft and analyze |
| Weighing what the public wants | Keep human: council decides; the synthesis is not a vote count | Keeps council members’ role | None |
| Spotting coordinated or duplicate campaigns | Assist: flags only; nothing is deleted | Expands analysts’ role | Draft and analyze |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Every comment is read; results arrive in days, not months; minority views become visible | Nuance gets flattened; whoever writes most can dominate; residents may feel unheard if a machine “reads” them |
| In the build | An auditable, reusable method; large staff-time savings reported by the UK ([OECD.AI](https://oecd.ai/en/dashboards/policy-initiatives/consult)) | Needs a published transparency record and ongoing accuracy checks; trust must be earned before the first contested vote |

**Convivial requirements at risk:** it amplifies no one by default (silence as a commons); a human path stays open (comments still accepted on paper and in person). Pay the resident panel, or participation fatigue will skew it.

## CAT-07 · Fraud and anomaly detection

Start with the city’s own spending, where the people flagged are vendors and the rights at stake are small; score residents last, if ever. Two of the best-documented public-sector AI failures are fraud systems aimed at residents.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Flagging anomalies in the city’s own spending (invoices, contracts, procurement) | Assist: flags go to auditors | Yes: internal auditors cover far more transactions | Draft and analyze |
| Flagging residents’ benefit claims | Assist only, under strict limits: no nationality, ethnicity or proxies for them; flags never shown to front-line staff as “fraud”; the resident is told the reasons and can appeal | Yes: trained investigators, with time to look properly | Draft and analyze |
| Deciding fraud and penalties | Keep human: a named investigator decides and signs | Keeps investigators’ and hearing officers’ authority | None |
| Checking the model for bias | Keep human: an independent audit panel, with results published | Yes: an independent audit panel, with resident members | None |
| Retraining the model on its own investigation results | Don’t build automatic retraining; every model update is reviewed before use | Yes: a model-review role | None |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Protects public money; catches procurement fraud and duplicate payments that people miss | False accusations at scale: Michigan’s review found that fraud findings made with no human involvement were mostly wrong ([State of Michigan](https://www.michigan.gov/leo/news/2017/08/11/michigans-unemployment-agency-completes-review-of-fraud-determination-cases-comprehensive-changes-u)). The Dutch childcare-benefits model used “Dutch citizenship: yes/no” as a risk factor ([Amnesty International](https://www.amnesty.org/en/documents/eur35/4686/2021/en/)). Eligible people stop applying |
| In the build | Strengthens audit capacity and procurement integrity | Training data carries past enforcement bias; legal exposure; permanent cost of independent audits; self-learning loops reinforce errors, as Amnesty found in the Dutch case |

**Convivial requirements at risk:** a human path stays open; it can be inspected; it amplifies no one by default. Recommended order: city spending first, resident claims only after a published bias audit and a council vote.

## CAT-08 · Permitting and case workflow

Louisville’s first AI pilot is in this category ([WDRB](https://www.wdrb.com/news/louisville-launches-first-ai-pilot-program-to-improve-citys-permitting-process/article_3ef01c88-85e2-4c97-8003-76f344c3faf5.html)). Automate guidance, completeness checks and routing; keep approval with a licensed official; and make sure homeowners and small businesses gain as much as professional permit expediters do.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Guided application intake | Automate the guidance: checklists and plain-language help | Yes: permit coaches who help first-time and small applicants, in person and by phone | Retrieve and summarize |
| Completeness checks | Automate: flags missing items before submission; the applicant can still submit and talk to a person | Expands intake staff’s role from checking boxes to solving problems | Act with approval |
| Code-compliance pre-review | Assist: AI suggests possible issues; the plan reviewer decides | Yes: plan reviewers spend their time on complex, judgement-heavy cases | Draft and analyze |
| Routing and inspection scheduling | Automate with supervisor approval | Expands schedulers’ and inspectors’ planning role | Act with approval |
| Approval or denial | Keep human: a licensed official signs | Keeps the official’s authority | None |
| Status updates for applicants | Automate: applicants see where their file is | Frees staff from status calls for real problems | Retrieve and summarize |

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Cycles shrink from weeks toward days; fewer incomplete submissions; applicants can see their status | Applicants who can’t use online tools fall behind unless the counter stays open; code-interpretation errors; experienced expediters game the tool faster than homeowners can |
| In the build | Turning codes into structured rules is a public good the city can publish and reuse | Integration with old permitting systems; lock-in to a vendor’s rules engine; every code change must be mirrored in the rules, a permanent upkeep cost |

**Convivial requirements at risk:** anyone can use it (the counter and phone stay open); it builds competence (coaches teach applicants, not just process them); it is held in common (the rules belong to the city).

## CAT-09 · Custom: define your own

An open-scope bid is not a system but a procurement process, so the audit applies to the bid itself. The main risk is that vendors define the problem around their product; the fix is that staff, frontline workers and residents define it first, and every proposal answers nine questions.

| Step | Verdict | Can it create or expand a human role? | Highest AI use |
| --- | --- | --- | --- |
| Defining the problem | Keep human: written before any vendor sees it | Yes: frontline staff and residents as co-authors of the problem statement | None |
| Drafting the request for proposals | Assist: AI can draft from the agreed problem statement | Expands procurement officers’ role | Draft and analyze |
| Evaluating proposals | Keep human scoring; AI may summarize each proposal against the nine questions | Yes: an evaluation panel that includes frontline staff and residents | Draft and analyze |
| Contracting | Keep human, applying the convivial clause library | Procurement and counsel, unchanged | None |
| Running the system | Audit again, using the category the system turns out to belong to | Set by that category | Set by that category |

### The nine questions every proposal must answer

1. Who does each step today, and what happens to their role? (a role impact statement)
2. For each step, can it be done in a way that creates or expands a human role? Name the role.
3. What is the human path for every resident, and does it stay at equal standing?
4. Which steps make or change decisions about people, and who signs them?
5. What data does it use, where is it hosted, and who owns the outputs?
6. What unpaid work does it push onto residents or staff?
7. How is it switched off for a day, and what runs instead?
8. How does the city leave: how are data, knowledge base and configuration exported?
9. Who audits it, how often, and where are the results published?

|  | Pros of automating | Cons of automating |
| --- | --- | --- |
| In the service | Can solve problems the city did not know were solvable, fitted to local needs | Vendors may frame the problem around what they sell (a manipulative institution); scope can creep into decisions about people |
| In the build | Opens the door to small and local firms and new approaches | Bids are harder to compare; evaluation costs more; bespoke systems lock in more than standard ones |

## Cross-cutting findings

Across all nine categories the same pattern holds: AI earns its place in drafting, sorting, translating and flagging, and loses it the moment it decides something about a person.

1. **Four kinds of step stay human everywhere:** decisions that take something from a person; interpreting the law; safety calls; and weighing public views.
2. **Every category can create or expand human roles.** The audit names knowledge editors, navigators, community interpreters and language reviewers, plain-language editors, outreach caseworkers, data stewards, asset engineers and field technicians, community liaisons, records quality reviewers, engagement staff and resident panels, internal auditors and investigators, permit coaches and independent audit panels.
3. **Write role reinvestment into the contract.** A share of the measured time saved funds the roles the audit names, for a fixed period, and the city publishes the savings and role changes each year.
4. **Start where rights risk is low and role gain is high:** translation, predictive infrastructure, comment synthesis, and anomaly checks on the city’s own spending. Leave fraud scoring of residents and automated adverse benefit actions for last, if they come at all.
5. **The lasting value is what the build leaves behind:** the knowledge base, data agreements, rules written as data, translation memory and asset data. The city should own each of these in an open, exportable format.
6. **Measure shadow work before and after.** Count the steps a resident takes to get the service, with and without the system.
7. **Run an annual human-path drill:** one day with the AI switched off. If the service fails, the system has become a radical monopoly.
8. **Publish a register entry for every system,** as UK departments do with algorithmic transparency records and as the GovAI Coalition’s vendor fact sheet supports.

## Sources

Facts were checked through web-search results that quote these pages; confirm against the full pages before formal submission.

- [Specialty Consultants: categories of government AI a public body can put out to bid](https://specialtyconsultants.co/interstate/)
- [The Markup: NYC’s AI chatbot tells businesses to break the law, 29 Mar 2024](https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law)
- [LSJ: “crude, cruel and unlawful”, Robodebt Royal Commission findings, 2023](https://lsj.com.au/articles/crude-cruel-and-unlawful-robodebt-royal-commission-findings/)
- [State of Michigan: unemployment agency completes review of fraud determination cases, 11 Aug 2017](https://www.michigan.gov/leo/news/2017/08/11/michigans-unemployment-agency-completes-review-of-fraud-determination-cases-comprehensive-changes-u)
- [Amnesty International: Xenophobic Machines, the Dutch childcare benefits scandal, Oct 2021](https://www.amnesty.org/en/documents/eur35/4686/2021/en/)
- [GOV.UK: AI saves taxpayers’ money and delivers greater government efficiency (Consult)](https://www.gov.uk/government/news/ground-breaking-use-of-ai-saves-taxpayers-money-and-delivers-greater-government-efficiency)
- [GOV.UK: algorithmic transparency record for Consult](https://www.gov.uk/algorithmic-transparency-records/dsit-consult)
- [OECD.AI: Consult policy initiative](https://oecd.ai/en/dashboards/policy-initiatives/consult)
- [Kentucky Attorney General open-records decision 25-ORD-365](https://www.ag.ky.gov/Resources/orom/2025/25-ORD-365.pdf)
- [WDRB: Louisville launches first AI pilot to improve permitting](https://www.wdrb.com/news/louisville-launches-first-ai-pilot-program-to-improve-citys-permitting-process/article_3ef01c88-85e2-4c97-8003-76f344c3faf5.html)
- [City of San José: GovAI Coalition](https://sanjoseca.gov/your-government/departments-offices/information-technology/ai-reviews-algorithm-register/govai-coalition)
