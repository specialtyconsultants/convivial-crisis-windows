# Use cases

Proposed applications of the methodology, for foreign ministries and for domestic initiatives. Each one names the profile, the windows that could open it, the readiness indicators that decide whether it can be used, the Window 4 concepts that apply, and where agentic tools fit.

These are **proposals** (hollow boxes on the board). Where a use case mentions a real system, the facts come from this repository's sourced boards (`cases/diplomatic/`, `diplomatic.html`); anything else is marked to verify. Start any of them with:

```bash
ccw init --profile <profile> my-use-case
```

## For foreign ministries and multilateral groups

### 1. Interoperable public payment rails

- **Profile:** `multilateral` (with `foreign_ministry` for each member)
- **Starting material:** the Pix, UPI and PayShap rows in `cases/diplomatic/`
- **Windows:** tariff or sanctions pressure on payment practices; a card-network or messaging-network cut-off; a domestic cash crunch
- **Critical indicators:** multi-party custody, offline parity, exit protocol, no single foreign or private chokepoint, human path in law
- **Concepts:** Cryptographic Separation of Powers; Offline Resilience Parity; Digital Serf-Exit Protocol
- **Design target:** each country runs its own rail, linked through a published standard rather than routed through one country's system; free person-to-person payments; cash protected by law
- **Agentic tools:** A2 for drafting the shared standard and comparing national rules; never for negotiating terms

### 2. Standing medicines and pandemic instruments

- **Profile:** `foreign_ministry`
- **Starting material:** Brazil's 2007 compulsory licence, the WTO waiver and WHO PABS rows in `cases/diplomatic/`
- **Windows:** a declared pandemic; a supply cut-off of active ingredients; a price shock on an essential medicine
- **Critical indicators:** trigger statute (automatic licensing when set conditions are met), peacetime agreements, contracts priced in doses, local cadre (public laboratories)
- **Concepts:** Pre-Stack Readiness; Shock-Doctrine Symmetry; Learning Webs (technology transfer)
- **Design target:** waivers and licences that switch on automatically at a declared trigger; public labs paid in doses delivered; joint purchasing among partners
- **Agentic tools:** A2 to draft instrument text and compare treaty language; A1 during activation

### 3. Compute and data without a chokepoint

- **Profile:** `foreign_ministry` or `domestic_national`
- **Starting material:** the data, compute and AI rows for Brazil, India and South Africa in `cases/diplomatic/`
- **Windows:** export controls on chips; a cloud provider's withdrawal; a trade dispute over digital services
- **Critical indicators:** no single foreign or private chokepoint, human path in law, re-identification controls, ecological costs priced
- **Concepts:** Watershed Rent; Shadow-Profile Leakage; Manipulative vs. Convivial Institutions
- **Design target:** compute held by universities, public health systems or co-ops for shared use; openly released models in national languages; a person to appeal to for every AI-assisted benefits decision
- **Agentic tools:** this use case is itself about agentic infrastructure; run the eight convivial requirements on every component and disclose the drafting model

### 4. Data-centre siting and water

- **Profile:** `domestic_national` with `domestic_municipal`
- **Windows:** drought; grid overload; a large data-centre investment announcement
- **Critical indicators:** ecological costs priced, commons charter (water users' association or utility), trigger statute (water-use caps at drought indicators)
- **Concepts:** Watershed Rent; Crisis-Window Capture; Maintenance Commons
- **Design target:** water and grid costs priced and returned locally; drought triggers written into siting permits before construction
- **To verify:** the Board 3 example of Querétaro needs dated sources on water and grid impacts before it is used as a finding
- **Agentic tools:** A2 for modelling water balances on public data; never for permit decisions

## For domestic initiatives

### 5. Grid-down payments and aid in a city

- **Profile:** `domestic_municipal`
- **Windows:** hurricane, wildfire or heat-wave outages; a payment-network failure
- **Critical indicators:** islandable power, offline parity, registries (who depends on powered medical devices), drills
- **Concepts:** Offline Resilience Parity; Vernacular Domain; Consent Fatigue
- **Design target:** offline tokens or paper vouchers at equal standing with digital aid; a registry held with consent before the storm; mutual-aid groups with legal standing
- **Agentic tools:** A1 for situation summaries during the outage unless drilled; never for deciding who receives aid

### 6. A health or civic data co-operative

- **Profile:** `domestic_national` or `domestic_municipal`
- **Windows:** a data breach at an incumbent; a public-health emergency that needs data sharing
- **Critical indicators:** commons charter (member governance, consent tiers, surplus rules), consent architecture, re-identification controls, O&M budget
- **Concepts:** Shadow-Profile Leakage; Consent Fatigue; Maintenance Commons; Cryptographic Separation of Powers
- **Design target:** consent tiers that do not ask members to approve every study; paid or credited participation; recurring revenue from a service members use
- **Agentic tools:** A2 for drafting consent material and de-identification checks on synthetic data; never for granting access to member data

### 7. Right to repair with signed diagnostics

- **Profile:** `domestic_national`
- **Windows:** a supply-chain break for spare parts; a manufacturer's withdrawal from the market
- **Critical indicators:** repair and interoperability law, signed safety-critical interfaces, local cadre of repair technicians
- **Concepts:** Disabling Professions; Diagnostic Attack Surface; Learning Webs
- **Design target:** repair rights in law, with safety-critical commands signed and logged so that opening the interface does not open an attack surface; weigh manufacturers' security objections on their evidence
- **Agentic tools:** A2 for reviewing public specifications; penetration testing only by accredited people or in a sandbox

### 8. A city leaving a proprietary platform

- **Profile:** `domestic_municipal`
- **Windows:** a sharp price rise or a terms change by a platform provider; a contract renewal
- **Critical indicators:** exit protocol, no single vendor chokepoint, O&M budget for the replacement
- **Concepts:** Digital Serf-Exit Protocol; Shadow Work; Maintenance Commons
- **Design target:** data, identity and payment links that move on published standards; count and remove the shadow work the old platform pushed onto residents
- **Agentic tools:** A2 for migration planning; data-portability tooling tested on synthetic data first (S8)

## Adding a use case

Copy one of the sections above into a new issue or pull request, fill every field, and attach a case file that passes `ccw validate`. See [CONTRIBUTING.md](../CONTRIBUTING.md).
