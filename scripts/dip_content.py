# Content for diplomatic.html. Colours: green = gains held, orange = gains faded or did not hold,
# hollow = unknown / proposal, gray = fact.
COLS = ["Crisis window", "Pre-stack", "Outcome", "Post-technofeudal objective"]
COL_NOTE = ["What opened the window, with dates", "What was already built: law, institution, rail, people, money",
            "Held, faded or unknown", "What a convivial end state looks like (proposal)"]

BRAZIL = [
 ("Money & payments", [
  ("gray", "A US Section 301 probe opened 15 Jul 2025 covered Brazil's digital trade and payment practices, Pix included. A 25% duty on most Brazilian goods took effect 22 Jul 2026. New jet and sugar duties were proposed in Dec 2026, with a hearing set for 14 Jan 2027."),
  ("gray", "**Pix**, built and run by the Banco Central since Nov 2020 and free for individuals. In 2025 it carried ~80 bn payments worth R$35.4 tn. It passed 1 bn registered keys in 2026."),
  ("green", "**Held.** Pix carried 55.2% of all Brazilian payments in H1 2026 and set a one-day record of 330.5 m payments on 4 Dec 2026."),
  ("hollow", "Keep Pix a public rail, not a new chokepoint: free person-to-person payments and cash written into law, an offline mode, and links to UPI and PayShap on shared standards rather than through one country's switch.")]),
 ("Medicines", [
  ("gray", "2007: efavirenz, the most-used drug in the free national AIDS programme, was priced out of reach. Decree 6.108 (4 May 2007) issued Brazil's first compulsory licence, paying the patent holder 1.5%."),
  ("gray", "Free antiretrovirals by law (Law 9.313, 1996); public labs (Farmanguinhos and Bio-Manguinhos at Fiocruz, and Butantan); a patent law allowing public-interest licences. Generics came from India until Farmanguinhos made its own."),
  ("green", "**Held as capacity.** Patients on efavirenz rose from 75,000 (2007) to 105,000 (2011), and public labs later made COVID-19 vaccines at home. But no second compulsory licence followed. Law 15.471 (20 Jul 2026) put the health-industry strategy into statute; the target is 70% of SUS needs made locally by 2033."),
  ("hollow", "Automatic licensing triggers written into statute, public-lab output priced in doses rather than dollars, and technology pooled with India and South Africa. Brazil is already one of the Cape Town mRNA hub's partners.")]),
 ("Data, compute & AI", [
  ("gray", "US tariffs and the digital-trade case (2025–26) showed how much Brazil depends on foreign platforms. The government said its answer was to depend on no single company, technology or country."),
  ("gray", "**Brazilian AI Plan (PBIA) 2024–28**, R$23 bn. Federal data processors Serpro and Dataprev, with a 'sovereign cloud' plan to move confidential public data onto them."),
  ("hollow", "**Unknown.** On 20 Aug 2026 Lula announced R$2.3 bn (~US$443 m) for a public AI supercomputer and a 'Brazilian Cloud' public-private partnership. Nvidia's local executive said data-centre incentives (Redata) were stalled."),
  ("hollow", "Public compute run by universities and the SUS as a commons, open Portuguese-language models, and a human path for every benefit decision. A Serpro monopoly would be state-held, not publicly held.")]),
 ("Energy, climate & forests", [
  ("gray", "COP30 in Belém, 10–22 Nov 2025, with Brazil as host. Parties approved the Belém package but reached no consensus on a roadmap away from fossil fuels."),
  ("gray", "Brazil designed the **Tropical Forest Forever Facility (TFFF)**: long-term, results-based payments for standing forest, with at least 20% going directly to Indigenous Peoples and local communities."),
  ("hollow", "**Launched, underfunded.** US$5.5–6.7 bn pledged (sources differ) against a planned US$125 bn. A separate intergovernmental pledge covers Indigenous land tenure over 160 m ha."),
  ("hollow", "Forest held as a commons under Indigenous tenure and paid for without carbon brokers in between, with the fund governed by forest countries and forest peoples, not by its largest investors.")]),
 ("Food & fertiliser", [
  ("gray", "From 28 Feb 2026 the Iran war largely closed the Strait of Hormuz, the route for roughly a third of seaborne fertiliser. Brazil was buying for its 2026/27 soy crop."),
  ("gray", "**National Fertiliser Plan (2022)**: cut import dependence from ~85% to 45–50% by 2050. Brazil still imports ~95% of the nitrogen its crops use."),
  ("orange", "**Did not hold.** Purdue and farmdoc (Apr 2026) found Brazil more exposed than the US because import dependence is high for all three main nutrients. Reports in May 2026 said the plan was still hard to put into effect."),
  ("hollow", "Bio-inputs and rock-dust remineralisers from public research hubs, held in common by farmer co-ops, with fertiliser contracts priced in tonnes from suppliers outside the Gulf.")]),
]

INDIA = [
 ("Money & payments", [
  ("gray", "8 Nov 2016: demonetisation withdrew 87% of the currency by value. UPI value grew from ₹90 crore to ₹700 crore in the two months after."),
  ("gray", "**UPI**, launched by NPCI in 2016 on top of Aadhaar ID and bank accounts (the 'India Stack'). The cash crunch did the rest: steps that would have taken years took weeks."),
  ("green", "**Held.** 24.5 bn UPI payments worth ~US$315 bn in Aug 2026, ~80% of India's digital payments, live in 11 countries by Oct 2026. Exclusion and privacy concerns led the Supreme Court (2018) to bar private firms from requiring Aadhaar authentication."),
  ("hollow", "UPI exported as an open standard that partners run themselves (NIPL has talked with 20+ countries in Africa and South America about building their own), not a switch they rent. Aadhaar stays optional and cash stays lawful.")]),
 ("Medicines", [
  ("gray", "COVID-19: on 2 Oct 2020 India and South Africa asked the WTO to waive IP on COVID-19 tools. The June 2022 Ministerial Decision covered only vaccine patents."),
  ("gray", "A generics industry supplying 200+ countries (~US$30.5 bn a year in exports), built on chemical inputs bought from China. The 2020 PLI scheme for bulk drugs set aside ₹6,940 crore."),
  ("orange", "**Faded.** Figures given to Parliament (Mar 2026) showed China supplying 70% or more of imports for a wide range of critical APIs in FY24–25. Critics say the PLI mostly helped large firms. 18,000+ Jan Aushadhi generic pharmacies were open by Mar 2026."),
  ("hollow", "Plants for key starting materials (fermentation, antibiotic intermediates) owned by public or co-op bodies, and procurement pooled across IBSA so that no single supplier is a chokepoint.")]),
 ("Data, compute & AI", [
  ("gray", "Global competition for GPUs (2024–26) left compute scarce and costly. India hosted the AI Impact Summit in New Delhi, 16–20 Feb 2026."),
  ("gray", "Digital public infrastructure (the India Stack). **IndiaAI Mission**, launched Mar 2024 with ₹10,372 crore."),
  ("green", "**Held so far.** 38,000+ GPUs from 14 private providers offered at a subsidised ₹65 an hour; sovereign models from Sarvam, BharatGen and Gnani launched in Feb 2026; an AIKosha dataset platform. Users point to budget volatility."),
  ("hollow", "Move from renting private GPUs to compute owned in common, public or co-op, with open weights by default and a rule that no welfare right is reachable only through AI.")]),
 ("Energy", [
  ("gray", "The Iran war, which began with US and Israeli strikes on 28 Feb 2026, choked Hormuz. Close to half of India's crude and over 90% of its imported LPG pass through it."),
  ("gray", "Strategic crude reserves at Visakhapatnam, Mangaluru and Padur (~39 m barrels, about 9–15 days of demand). No strategic reserve for LPG, the main household cooking fuel."),
  ("orange", "**Crude buffer held; LPG gap exposed.** Cylinder shortages hit kitchens from March. Bulk restrictions were lifted on 25 Jun 2026."),
  ("hollow", "A strategic LPG reserve, plus household energy no strait can close: piped gas, electric and biogas cooking, and rooftop solar owned by households and villages.")]),
 ("Food", [
  ("gray", "Heatwaves and erratic monsoons led India to ban or restrict rice and wheat exports (2022–23). Importing countries said the bans worsened their food insecurity."),
  ("gray", "**Public stockholding**: grain bought at minimum support prices and distributed through the PDS to 810 m+ people, shielded at the WTO by the 2013 Bali 'peace clause'."),
  ("green", "**Held at home.** In May 2026 India notified the WTO that rice support exceeded the limit and invoked the peace clause. In Jun 2026 the US hinted at a dispute."),
  ("hollow", "A permanent WTO solution for public stocks, plus export rules agreed with importing states, so that one country's buffer is not another country's shock.")]),
]

SAFRICA = [
 ("Money & payments", [
  ("gray", "**Reform, not crisis.** Cash is still ~56% of consumer transactions by volume, at an economic cost of ~R88.5 bn a year (SARB, Oct 2026)."),
  ("gray", "**PayShap**, launched Mar 2023 under the SARB's Vision 2025. In late 2025 the SARB took 50% of the operator PayInc (formerly BankservAfrica); the 2026 budget named PayInc the shared public payments infrastructure."),
  ("hollow", "**Unproven.** 507 m PayShap payments in 2025 against 8.47 bn card payments. PayInc concedes that banks' pricing has held it back."),
  ("hollow", "Free person-to-person payments as with Pix, cash protected by law, and a SARB-held rail that links to Pix and UPI on shared standards.")]),
 ("Medicines & vaccines", [
  ("gray", "COVID-19 vaccine shortages, 2020–21. South Africa co-led the TRIPS waiver bid, and on 21 Jun 2021 the WHO chose Cape Town's Afrigen as its mRNA technology-transfer hub."),
  ("gray", "**Biovac**, set up by government to rebuild vaccine manufacturing; the South African Medical Research Council; Medicines Patent Pool agreements."),
  ("green", "**Held.** Afrigen built an end-to-end mRNA platform and transferred it to 15 partners, Brazil and India among them. GMP certification came in May 2026, and Phase 2.0 runs 2026–30."),
  ("hollow", "Open licences as the default for hub technology, pooled African procurement of African-made doses, and pathogen benefit-sharing (PABS) settled before the next pandemic.")]),
 ("Data & AI", [
  ("gray", "**Reform, not crisis.** A draft National AI Policy (approved by Cabinet Mar 2026, gazetted 10 Apr) proposed cross-border data protocols. Cabinet approved its withdrawal for rework in Jun 2026."),
  ("gray", "National AI Policy Framework (Oct 2024). Sector regulators (SARB, FSCA) instead of a new super-regulator. Little national compute."),
  ("hollow", "**Unknown.** The policy team was working to a 30 Nov 2026 deadline; one option reported was to use a Finnish supercomputer to close the compute gap."),
  ("hollow", "Data in African languages held in community data trusts, compute shared with African and IBSA partners, and a human path for every grant and appeal.")]),
 ("Energy", [
  ("gray", "Years of load-shedding (rolling blackouts). The US left the Just Energy Transition Partnership on 28 Feb 2025, cancelling US$56 m in grants and up to US$1 bn in investment."),
  ("gray", "Eskom's generation recovery plan, the National Electricity Crisis Committee, a licensed transmission market operator (Nov 2025), and the remaining JETP partners."),
  ("green", "**Held.** No load-shedding since 16 May 2025 (441 days by 4 Aug 2026). But campaigners say approved tariff rises for 2026–28 leave poor households unable to afford power."),
  ("hollow", "An unbundled grid with municipal and community generation, free basic electricity protected, and no private toll-gate on transmission.")]),
 ("Food & fertiliser", [
  ("gray", "The Hormuz closure (late Feb 2026) pushed fertiliser prices up as much as 59% in a month. About 80% of South Africa's fertiliser is imported."),
  ("gray", "A record 2025–26 summer grain and oilseed crop (21.1 m t). Analysts call for a state-led food-affordability strategy, which does not yet exist."),
  ("green", "**Held for 2026.** Food inflation fell to 1.6% in May. But over 60% of households struggle to afford a healthy diet, and El Niño threatens the 2026/27 crop."),
  ("hollow", "A food-affordability strategy led by the state, local bio-fertiliser production, and a public grain reserve held for households rather than traders.")]),
]

TIER = [
 ("US trade pressure (2025–26)", [
  ("gray", "**Brazil**: 25% Section 301 duty from Jul 2026, citing Pix among other grievances. **India**: 50% tariff cut to 18% in Feb 2026 after India agreed to stop buying Russian oil; up to 25% proposed again on 25 Nov 2026. **South Africa**: 30% from Aug 2025, then notice (2 Nov 2026) of removal from AGOA on 1 Jan 2027."),
  ("gray", "National rails (Pix, UPI, PayShap), Mercosur, India's trade deal with the EU (Jan 2026), AGOA. Washington's stated reasons: unfair trade and payment practices, Russian oil, alleged mistreatment of Afrikaners, barriers to US business."),
  ("orange", "**Market access worked as a chokepoint.** The US Supreme Court struck down the emergency-powers tariffs in Feb 2026, but other tariff authorities took their place. India's deal was still unsigned in Dec 2026; Lula, who campaigned against foreign pressure, won a fourth term on 25 Oct 2026."),
  ("hollow", "Payment and trade links spread across many partners, so no single market can switch a state off: the state-scale version of 'the task can still be done without it'.")]),
 ("IBSA (India–Brazil–South Africa)", [
  ("gray", "Leaders met at the Johannesburg G20 (23 Nov 2025) and refreshed IBSA's priorities. South Africa chairs IBSA for 2026–27."),
  ("gray", "Dialogue Forum founded by the Brasília Declaration (6 Jun 2003). **IBSA Fund** (2004, run with the UN's South-South office): US$55.74 m for 52 projects in 40 countries by Dec 2025. No secretariat."),
  ("green", "**Small, but held for two decades.** In Nov 2025 India proposed a Digital Innovation Alliance to share UPI, CoWIN and cybersecurity frameworks, and a fund for climate-resilient farming."),
  ("hollow", "IBSA as an exchange of convivial tools: rails, licences and seed shared on open terms, so the receiving state runs them itself.")]),
 ("BRICS (India chair, 2026)", [
  ("gray", "The Iran war and unilateral tariffs. The 18th summit met in New Delhi, 12–13 Sep 2026."),
  ("gray", "An 11-member bloc with ~40% of world GDP, the New Development Bank, and India's year-long chairship."),
  ("hollow", "**Modest.** The 140-point New Delhi Declaration condemned unilateral sanctions and tariffs but did not condemn the US-Israel war on Iran. A BRICS investment platform is still under development. China chairs in 2027."),
  ("hollow", "National rails that interoperate, not one BRICS rail. A bloc system run from one capital, whichever capital, would be a new chokepoint.")]),
 ("G20: from troika to Miami", [
  ("gray", "India (2023), Brazil (2024) and South Africa (2025) held consecutive presidencies. The US boycotted Johannesburg (22–23 Nov 2025) and left South Africa out of the Miami summit (14–15 Dec 2026)."),
  ("gray", "The G20's 2023 description of digital public infrastructure (shared, secure, interoperable systems on open standards), and the 2025 Johannesburg declaration on debt, climate and critical minerals."),
  ("orange", "**Faded.** The Johannesburg declaration passed without the US. South Africa says it is still a member and was ready to 'take a break' during the US-hosted year."),
  ("hollow", "Keep the DPI and debt agendas alive in forums the three can convene themselves: IBSA, the African Union, BRICS.")]),
 ("WTO: medicines and food", [
  ("gray", "COVID-19 (2020–22) and food-price spikes after 2022."),
  ("gray", "The India–South Africa TRIPS waiver proposal (2 Oct 2020), backed by over 100 countries; the 2013 Bali peace clause on public food stocks."),
  ("orange", "**Faded.** The waiver was narrowed in Jun 2022 to vaccine patents. Public stockholding still has only an interim shield, and the US raised pressure on India's programme in Jun 2026."),
  ("hollow", "Standing waivers that switch on automatically when a pandemic is declared, and a permanent solution for public food stocks.")]),
 ("WHO Pandemic Agreement", [
  ("gray", "COVID-19. The World Health Assembly adopted the Pandemic Agreement in May 2025."),
  ("gray", "The Afrigen mRNA hub and its partners; the Agreement's still-unwritten annex on pathogen access and benefit-sharing (PABS)."),
  ("hollow", "**Unknown.** In May 2026 the Assembly extended PABS talks to May 2027 or a special session. Developing countries say rich states resist binding contracts."),
  ("hollow", "Benefit-sharing written in doses and licences, legally binding, rather than voluntary payments: the near-empty first year of the Cali Fund for genetic data is the warning.")]),
 ("Climate and forest finance", [
  ("gray", "The US left the Paris Agreement and South Africa's JETP (2025). COP30 met in Belém in Nov 2025."),
  ("gray", "South Africa's JETP (2021) and Brazil's TFFF."),
  ("orange", "**Mixed.** JETP went on without the US; TFFF launched far short of its target."),
  ("hollow", "Finance paid to whoever holds the commons, such as communities, municipalities and forest peoples, not to intermediaries.")]),
]

# Overview matrix: (sector, [(colour, short) for BR, IN, ZA])
OVERVIEW = [
 ("Money & payments", [("green","Pix: 55% of payments"),("green","UPI: 24.5 bn a month"),("hollow","PayShap: slow")]),
 ("Medicines", [("green","Public labs; 1 licence only"),("orange","API dependence on China"),("green","mRNA hub to 15 partners")]),
 ("Data, compute & AI", [("hollow","Cloud plan just funded"),("green","38,000 subsidised GPUs"),("hollow","AI policy withdrawn")]),
 ("Energy & climate", [("hollow","TFFF underfunded"),("orange","LPG gap exposed"),("green","No load-shedding since May 2025")]),
 ("Food & fertiliser", [("orange","95% of nitrogen imported"),("green","Public stocks held"),("green","Record crop; 2027 risk")]),
]

SCALE = {
 "cols": ["Tool", "Asset", "Benefit"],
 "rows": [
  ("What it is at state scale", [
   ("gray", "An institution, rail or rule a state uses to meet a need: a payment switch, a public lab, a licensing rule, a grain reserve, a grid, a compute pool."),
   ("gray", "A stock a state holds or claims that gives resilience or earns rent: reserves, grain, genetic resources, forests, data, compute, manufacturing know-how."),
   ("gray", "Who gains when the asset is used, and how: lower prices, access, skills, room to act, or rent.")]),
  ("Convivial pole", [
   ("hollow", "Other states, small ones included, can adopt it on open standards and run it themselves, and citizens can still act without it."),
   ("hollow", "Held in trust or in common, with the people who generate it (patients, farmers, forest peoples) sharing control."),
   ("hollow", "Gains reach citizens and other Global South states as capacity (licences, standards, skills), not only as cash.")]),
  ("Enclosure pole", [
   ("gray", "It becomes a chokepoint: whoever runs the switch can watch users or cut them off. This is Illich's radical monopoly at the scale of states."),
   ("gray", "Sold or licensed as a rent stream, or captured by a firm, a foreign cloud, or the state's own security apparatus."),
   ("gray", "Gains leave as rent: card fees, cloud bills, royalties, brokers' margins.")]),
  ("Examples here", [
   ("gray", "Pix, UPI, PayShap; Brazil's 2007 compulsory licence; India's crude reserves."),
   ("gray", "Afrigen's mRNA know-how, India's grain stocks, Brazil's forests, SUS health data."),
   ("gray", "Pix is free to individuals; card schemes charge fees; TFFF sends at least 20% to Indigenous Peoples and local communities.")]),
  ("Test", [
   ("hollow", "Could a partner state leave tomorrow and still pay, treat, compute or eat?"),
   ("hollow", "Who can say no to its use?"),
   ("hollow", "Does the benefit build the recipient's own capacity, or a new dependence?")]),
 ],
}

LANGS = [("en","English","ltr"),("pt","Português","ltr"),("hi","हिन्दी","ltr"),("es","Español","ltr"),("fr","Français","ltr"),
         ("ru","Русский","ltr"),("zh","中文","ltr"),("ja","日本語","ltr"),("ar","العربية","rtl"),("he","עברית","rtl")]
T = {
 "title": ["Convivial crisis windows: the diplomatic tier","Janelas de crise para a convivencialidade: o nível diplomático","सहजीवी उपकरणों के लिए संकट-अवसर: कूटनीतिक स्तर","Ventanas de crisis para la convivencialidad: el nivel diplomático","Fenêtres de crise pour la convivialité : le niveau diplomatique","Окна кризиса для конвивиальности: дипломатический уровень","危机窗口与共生工具：外交层面","コンヴィヴィアリティのための危機の窓：外交の層","نوافذ الأزمات وأدوات التآنس: المستوى الدبلوماسي","חלונות משבר וכלים לחיים משותפים: הרובד הדיפלומטי"],
 "overview": ["Overview","Visão geral","सारांश","Panorama","Vue d'ensemble","Обзор","总览","概観","نظرة عامة","סקירה"],
 "scale": ["Tools, assets and benefits at state scale","Ferramentas, ativos e benefícios em escala de Estado","राज्य स्तर पर उपकरण, परिसंपत्तियाँ और लाभ","Herramientas, activos y beneficios a escala estatal","Outils, actifs et bénéfices à l'échelle de l'État","Инструменты, активы и выгоды на уровне государства","国家层面的工具、资产与收益","国家規模の道具・資産・便益","الأدوات والأصول والمنافع على مستوى الدولة","כלים, נכסים ותועלות בקנה מידה של מדינה"],
 "brazil": ["Brazil","Brasil","ब्राज़ील","Brasil","Brésil","Бразилия","巴西","ブラジル","البرازيل","ברזיל"],
 "india": ["India","Índia","भारत","India","Inde","Индия","印度","インド","الهند","הודו"],
 "safrica": ["South Africa","África do Sul","दक्षिण अफ़्रीका","Sudáfrica","Afrique du Sud","ЮАР","南非","南アフリカ","جنوب أفريقيا","דרום אפריקה"],
 "tier": ["The diplomatic tier","O nível diplomático","कूटनीतिक स्तर","El nivel diplomático","Le niveau diplomatique","Дипломатический уровень","外交层面","外交の層","المستوى الدبلوماسي","הרובד הדיפלומטי"],
 "maps3": ["Three country maps","Três mapas nacionais","तीन देश-मानचित्र","Tres mapas nacionales","Trois cartes nationales","Три карты стран","三幅国家地图","三つの国別地図","ثلاث خرائط وطنية","שלוש מפות ארציות"],
 "maps5": ["Five sector maps","Cinco mapas setoriais","पाँच क्षेत्र-मानचित्र","Cinco mapas sectoriales","Cinq cartes sectorielles","Пять отраслевых карт","五幅行业地图","五つの部門別地図","خمس خرائط قطاعية","חמש מפות מגזריות"],
 "references": ["References","Referências","संदर्भ","Referencias","Références","Источники","参考文献","参考文献","المراجع","מקורות"],
}

REFS = [
 ("Theory", [
  ("en","Ivan Illich, “Outwitting the ‘Developed’ Countries,” New York Review of Books, 6 Nov 1969","https://www.nybooks.com/articles/1969/11/06/outwitting-the-developed-countries/"),
  ("en","Susan Strange, States and Markets (1988), passage on structural power (Oxford Research Archive extract)","https://ora.ox.ac.uk/objects/uuid:34a4e706-a758-4a78-8d10-8a03cf4e6d63/files/md30a774793d5e7253acce82d37904379"),
  ("en","Henry Farrell & Abraham Newman, “Weaponized Interdependence,” International Security 44(1), 2019","https://muse.jhu.edu/article/730804"),
  ("en","Stanford CIS summary of Farrell & Newman: panopticon and chokepoint effects","https://cyberlaw.stanford.edu/publications/weaponized-interdependence-how-global-economic-networks-shape-state-coercion/"),
  ("en","Carnegie India, “Decoding the G20 Consensus on Digital Public Infrastructure,” Sep 2023","https://carnegieendowment.org/india/research/2023/09/decoding-the-g20-consensus-on-digital-public-infrastructure-a-key-outcome-of-indias-presidency"),
  ("en","Hindustan Times, “Nothing less than a tech revolution” (Kingdon's policy window applied to UPI), 8 Nov 2017","https://www.pressreader.com/india/hindustan-times-delhi/20171108/282007557668080"),
  ("en","Yanis Varoufakis, “Capitalism is dead. Long live technofeudalism,” UnHerd, Sep 2023","https://unherd.com/2023/09/capitalism-is-dead-long-live-technofeudalism/"),
 ]),
 ("Brazil", [
  ("en","USTR, Section 301 action on Brazil, 15 Jul 2026","https://ustr.gov/about/policy-offices/press-office/press-releases/2026/july/ustr-section-301-action-brazils-unreasonable-acts-policies-and-practices"),
  ("en","EY, 25% Section 301 tariffs effective 22 Jul 2026","https://globaltaxnews.ey.com/news/2026-1530"),
  ("en","Rio Times, proposed US jet and sugar duties, Dec 2026","https://www.riotimesonline.com/brazil-sees-big-tech-motive-us-jet-tariff-2026/"),
  ("en","Rio Times, Pix handles 55% of all payments, 27 Oct 2026","https://www.riotimesonline.com/brazil-pix-55-percent-payments-central-bank-2026/"),
  ("pt","IstoÉ, Pix bate recorde com 330,5 milhões de transações, 7 Dec 2026","https://istoe.com.br/pix-recorde-330-milhoes-transacoes-dezembro-2026"),
  ("pt","Metrópoles, Pix movimenta R$ 35,4 trilhões em 2025","https://metropoles.com/brasil/pix-bate-recorde-em-2025-e-movimenta-r-354-trilhoes"),
  ("pt","Agência Gov, Pix completa 6 anos e supera 1 bilhão de chaves","https://agenciagov.ebc.com.br/noticias/202611/pix-celebra-6-anos-como-motor-de-inclusao-e-eficiencia-financeira-em-todo-o-brasil"),
  ("pt","Decreto nº 6.108, 4 May 2007 (efavirenz compulsory licence)","https://planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6108.htm"),
  ("pt","Rodrigues & Soler, Licença compulsória do efavirenz no Brasil em 2007, Rev Panam Salud Publica 2009","https://pesquisa.bvsalud.org/portal/resource/pt/lil-536497"),
  ("pt","Fiocruz ARCA, Licenciamento compulsório e acesso ao tratamento do HIV/AIDS no Brasil","https://www.arca.fiocruz.br/handle/icict/24418"),
  ("es","LexLatin, Ley 15.471 (20 Jul 2026), Ensceis","https://lexlatin.com/entrevistas/brasil-promulga-nueva-estrategia-salud-soberania-sanitaria-incentivos-id-ensceis-ley-15471"),
  ("pt","Futuro da Saúde, CEIS goal of 70% of SUS demand by 2033","https://futurodasaude.com.br/ceis-financiamento-pdp-e-pdil/"),
  ("en","Al Jazeera, Brazil launches AI supercomputer push, 21 Aug 2026","https://www.aljazeera.com/news/2026/8/21/brazil-launches-ai-supercomputer-push-while-balancing-us-and-chinese-tech"),
  ("en","Rio Times, AI plan puts US$443 m into supercomputers and a national cloud, 21 Aug 2026","https://www.riotimesonline.com/brazil-ai-plan-puts-us443-million-into-supercomputers-and-a-national-cloud/"),
  ("en","Mondaq/KLA, Soberana AI: Serpro and Dataprev sovereign cloud, Dec 2025","https://www.mondaq.com/brazil/new-technology/1716178/soberana-ai-promises-and-challenges-for-brazil"),
  ("es","Bloomberg Línea, PBIA and Redata stalled (Nvidia executive)","https://www.bloomberglinea.com/latinoamerica/brasil/brasil-pierde-oportunidades-en-el-campo-de-ia-por-retrasos-regulatorios-ejecutivo-de-nvidia/"),
  ("en","UN DESA, Belém COP30 outcome and TFFF","https://social.desa.un.org/ru/node/8865"),
  ("en","COP30 Presidency, Belém package approved","https://cop30.br/en/news-about-cop30/cop30-approves-belem-package1"),
  ("en","Wuppertal Institut COP30 report (TFFF planned at US$125 bn)","https://idw-online.de/de/attachmentdata111432"),
  ("en","Mongabay, what COP30 achieved for Indigenous Peoples","https://news.mongabay.com/2025/11/what-was-achieved-for-indigenous-peoples-at-cop30/"),
  ("en","farmdoc daily / Purdue, Middle East conflict and fertilizer dependence, 20 Apr 2026","https://farmdocdaily.illinois.edu/2026/04/middle-east-conflict-revives-concerns-over-fertilizer-dependence-in-the-u-s-and-brazil.html"),
  ("en","Purdue, 95% of nitrogen imported","https://ag.purdue.edu/commercialag/home/resource/2026/04/middle-east-conflict-revives-concerns-over-fertilizer-dependence-in-the-u-s-and-brazil/"),
  ("en","farmdoc daily, Iran conflict and fertilizer markets (Hormuz ~1/3 of seaborne fertilizer)","https://farmdocdaily.illinois.edu/?p=41831"),
  ("pt","Embrapa, PNF 2022–2050 target of 45–50% dependence","https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1182335/1/Projetos-de-inovacao-e-avanco-do-mercado-de-fertilizantes-2025.pdf"),
  ("en","Fresh Fruit Portal, Brazil's 2025 urea imports by origin (Secex data), Mar 2026","https://www.freshfruitportal.com/news/2026/03/30/global-fertilizer-crisis/"),
  ("pt","Notícias Agrícolas (Reuters), Brazil the world's largest fertiliser importer; PNF launch","https://www.noticiasagricolas.com.br/noticia/311613"),
  ("pt","Band, PNF still struggling to be implemented, May 2026","https://www.band.com.br/agro/noticias/brasil-busca-reduzir-dependencia-de-fertilizantes-importados-202605060935"),
  ("en","Al Jazeera, Lula wins fourth term, 26 Oct 2026","https://aljazeera.com/news/2026/10/26/lula-holds-off-far-right-with-victory-in-brazil-presidential-election"),
 ]),
 ("India", [
  ("en","Columbia CSD, ICT India Working Paper 1 (87% of currency demonetised)","https://csd.columbia.edu/sites/default/files/content/docs/ICT%20India/Papers/ICT_India_Working_Paper_1.pdf"),
  ("en","NPCI, UPI after the note ban","https://npci.org.in/blog/upi-apt-solution-for-the-post-note-ban-struggle"),
  ("en","Khaleej Times, UPI 24.5 bn transactions in Aug 2026","https://khaleejtimes.com/uae/uae-among-countries-linked-to-indias-upi-and-rupay-network-as-digital-payments-expand-globally"),
  ("en","News On AIR, UPI accepted in 11 countries, 19 Oct 2026","https://newsonair.gov.in/upi-expands-international-reach-with-indias-real-time-payment-platform-accepted-in-11-countries/"),
  ("en","Inc42, NPCI talks with 20+ countries in Africa and South America","https://inc42.com/?p=479682"),
  ("en","FRBSF, Aadhaar ruling bars private firms from requiring authentication","https://www.frbsf.org/?p=60870"),
  ("en","Human Rights Watch, India top court OKs biometric ID program, 27 Sep 2018","https://www.hrw.org/news/2018/09/27/india-top-court-oks-biometric-id-program"),
  ("en","WTO, MC12 briefing on TRIPS waiver and health","https://www.wto.org/english/thewto_e/minist_e/mc12_e/briefing_notes_e/bftrade_and_health_e.htm"),
  ("en","MSF, statement on the June 2022 TRIPS decision","https://www.doctorswithoutborders.org/latest/inability-wto-members-agree-original-trips-waiver-devastating-failure-peoples-health"),
  ("en","Business Today, India pharma and the China+1 opportunity, Jun 2026","https://www.businesstoday.in/magazine/deep-dive/story/pharma-can-india-take-advantage-of-a-china1-opportunity-539583-2026-06-28"),
  ("en","Forvis Mazars, pharma manufacturing and API dependence (Mar 2026 data)","https://www.forvismazars.com/in/en/content/download/1302751/file/Pharma%20Manufacturing%204.pdf"),
  ("en","Deccan Chronicle, PLI has hardly lowered API dependence","https://deccanchronicle.com/business/pharma-companies-invest-in-us-while-india-still-depends-on-china-for-apis-1955812"),
  ("en","News On AIR, Nadda on PLI for bulk drugs, 10 Mar 2026","https://www.newsonair.gov.in/govt-has-taken-major-steps-to-reduce-indias-dependence-on-imported-pharmaceutical-ingredients-union-minister-nadda"),
  ("en","Drishti IAS, Jan Aushadhi Kendras as of Mar 2026","https://www.drishtiias.com/pdf/1791666046.pdf"),
  ("en","PIB, IndiaAI Mission GPUs and sovereign models","https://pib.gov.in/PressReleasePage.aspx?PRID=2245063"),
  ("en","Digital India, IndiaAI Mission outlay","https://www.digitalindia.gov.in/press_release/indiaai-mission-expands-ai-ecosystem-with-affordable-compute-and-startup-support/"),
  ("en","Business Standard, India's AI compute race, Jul 2026","https://business-standard.com/technology/artificial-intelligence/india-ai-compute-race-subsidised-gpu-capability-gap-126062900734_1.html"),
  ("en","Elets eGov, global competition for GPUs","https://egov.eletsonline.com/2026/03/104567/"),
  ("en","Business Today, how the West Asia war threatened India's energy security, 12 Mar 2026","https://www.businesstoday.in/amp/latest/economy/story/bt-explained-how-the-west-asia-war-has-threatened-indias-energy-security-520296-2026-03-12"),
  ("en","Takshashila, Policy Responses to India's LPG Supply Crisis, Mar 2026","https://takshashila.org.in/content/publications/20260318-Policy-Responses-to-India-LPG-Supply-Crisis.html"),
  ("en","ThePrint, how India protected kitchens during the Hormuz crisis, Jul 2026","https://theprint.in/opinion/india-lpg-resilience-households-kitchens-hormuz-crisis/2975246/"),
  ("en","Deccan Herald, WTO spotlight on MSP and export bans","https://www.deccanherald.com/opinion/wto-spotlight-on-msp-export-bans-3150212"),
  ("en","Down To Earth, PDS covers 810 m+ people","https://www.downtoearth.org.in/amp/story/agriculture/unsung-heroes-of-wto-food-security-battles"),
  ("en","TWN, India notifies excess rice subsidies, 14 May 2026","https://twn.my/title2/wto.info/2026/ti260508.htm"),
  ("en","TWN, US turns up heat on India's farm policies, 4 Jun 2026","https://twn.my/title2/wto.info/2026/ti260602.htm"),
 ]),
 ("South Africa", [
  ("en","SARB Governor Kganyago, payments conference address, 20 Oct 2026","https://www.resbank.co.za/content/dam/sarb/publications/speeches/speeches-by-governors/2026/kganyago-payments-conference-26.pdf"),
  ("en","TimesLive, Reserve Bank pushes digital payments to cut cash use, 20 Oct 2026","https://www.timeslive.co.za/news/south-africa/2026-10-20-reserve-bank-pushes-digital-payments-to-cut-cash-use/"),
  ("en","TechCentral, three years in, PayShap pivots to merchants","https://techcentral.co.za/three-years-in-payshap-pivots-to-merchants/281687/"),
  ("en","WHO, mRNA technology transfer programme","https://www.who.int/initiatives/the-mRNA-vaccine-technology-transfer-hub"),
  ("en","Health Policy Watch, South Africa's mRNA hub awarded GMP certification, 27 May 2026","https://healthpolicy-watch.news/failure-was-never-an-option-south-africas-mrna-hub-awarded-good-manufacturing-practice-certification/"),
  ("en","Health-e News, mRNA programme transfers to 15 partners","https://health-e.org.za/2025/06/16/mrna-technology-transfer-programme-reaches-key-milestone/"),
  ("en","Gov.za, launch of Biovac product development laboratory","https://www.gov.za/news/speeches/deputy-minister-nomalungelo-gina-launch-biovac-product-development-laboratory-06-nov"),
  ("en","Cliffe Dekker Hofmeyr, commentary on the draft National AI Policy","https://www.cliffedekkerhofmeyr.com/en/news/publications/2026/South-Africa/Technology-Communications/corporate-communication-and-technology-communications-alert-commentary-on-south-sfricas-national-draft-artificial-intelligence-policy"),
  ("en","SAnews, Cabinet approves withdrawal of AI policy, 5 Jun 2026","https://www.sanews.gov.za/south-africa/cabinet-approves-withdrawal-ai-policy"),
  ("en","TechCentral, AI policy team racing a 30 November deadline, Oct 2026","https://techcentral.co.za/south-africa-national-ai-policy-deadline-cabinet-march-2027/287817/"),
  ("en","UK Government, 12-month JETP leaders' update 2025","https://www.gov.uk/government/news/12-month-just-energy-transition-partnership-leaders-update-2025"),
  ("en","SAnews, Eskom reports 441 days without load shedding, 4 Aug 2026","https://www.sanews.gov.za/south-africa/eskom-reports-441-days-without-load-shedding"),
  ("en","IOL, Eskom declares end to load shedding; tariff concerns","https://iol.co.za/news/south-africa/2026-02-26-eskom-declares-end-to-load-shedding-is-the-energy-crisis-truly-over/"),
  ("en","Daily Maverick, farmers and fertiliser prices, 11 May 2026","https://www.dailymaverick.co.za/article/2026-05-11-sa-farmers-turn-to-new-strategies-as-war-sees-fertiliser-prices-soar/"),
  ("en","EWN, ~80% of fertiliser imported, 19 Mar 2026","https://www.ewn.co.za/rising-fertiliser-and-fuel-prices-amid-iran-war-will-eventually-hit-consumers-warns-economist/"),
  ("en","Daily Maverick, food inflation 1.6% in May 2026","https://www.dailymaverick.co.za/opinionista/2026-06-17-welcome-easing-south-africas-consumer-food-price-inflation-continues-to-slow/"),
  ("en","Daily Maverick, food crisis demands a new strategy, 28 Jun 2026","https://www.dailymaverick.co.za/article/2026-06-28-sas-food-crisis-demands-a-new-strategy-and-the-roadmap-already-exists/"),
  ("en","BusinessTech, tough 2027 for food prices (El Niño), Aug 2026","https://businesstech.co.za/news/lifestyle/872308/alarm-bells-for-food-prices-in-south-africa/"),
 ]),
 ("Diplomatic tier", [
  ("en","Hawaii Tribune-Herald (Reuters), US cuts tariffs on India to 18%","https://www.hawaiitribune-herald.com/2026/02/03/nation-world-news/us-cuts-tariffs-on-india-to-18-india-agrees-to-end-russian-oil-purchases/"),
  ("en","Deccan Herald, India–US talks amid new proposed tariffs, 2 Dec 2026","https://www.deccanherald.com/business/india-us-wrap-up-three-day-talks-on-first-phase-of-trade-pact-4239458"),
  ("en","Africa.com, US notifies AGOA withdrawal for South Africa from 1 Jan 2027","https://africa.com/ioa/agoa-uncertainty-puts-south-africas-trade-resilience-to-the-test"),
  ("en","ISS Africa, AGOA changes and the rollercoaster of US tariffs","https://issafrica.org/iss-today/agoa-changes-add-to-africa-s-rollercoaster-ride-of-us-tariffs"),
  ("en","Washington Times, Trump bars South Africa from 2026 G20","https://m.washingtontimes.com/news/2025/nov/26/trump-bars-south-africa-2026-g20-miami/"),
  ("en","Cape Town ETC, South Africa excluded from Miami G20 summit","https://www.capetownetc.com/news/trump-excludes-south-africa-from-miami-g20-summit/"),
  ("en","eNCA, South Africa prepared to 'take a break' from G20","https://www.enca.com/business/south-africa-prepared-take-break-g20-after-us-ban"),
  ("en","G20 Research Group, performance of the 2025 Johannesburg summit","https://g20.utoronto.ca/analysis/251123-kirton-performance.html"),
  ("en","IBTimes, Johannesburg declaration on climate, debt and critical minerals","https://www.ibtimes.com/g20-leaders-defy-trump-boycott-ramaphosa-secures-landmark-johannesburg-declaration-climate-debt-3791315"),
  ("en","SAnews, IBSA ministers reaffirm South-South cooperation, 25 Sep 2026","https://www.sanews.gov.za/south-africa/ibsa-ministers-reaffirm-south-south-cooperation-amid-push-fairer-global-order"),
  ("en","Permanent Mission of India (New York), IBSA Fund US$55.74 m, 12 Mar 2026","https://pminewyork.gov.in/others?id=NTU0OQ"),
  ("en","Drishti IAS, IBSA Forum and India's 2025 proposals","https://www.drishtiias.com/daily-updates/daily-news-analysis/india-brazil-and-south-africa-ibsa-forum/print_manually"),
  ("en","PM India, BRICS New Delhi Declaration, 12 Sep 2026","https://www.pmindia.gov.in/en/news_updates/brics-new-delhi-declaration-building-for-resilience-innovation-cooperation-and-sustainability/"),
  ("en","Al Jazeera, BRICS summit 2026 key takeaways","https://www.aljazeera.com/amp/news/2026/9/13/brics-summit-2026-what-are-the-key-takeaways"),
  ("en","Outlook, 140-point New Delhi Declaration","https://www.outlookindia.com/national/new-delhi-declaration-adopted-what-are-the-key-takeaways"),
  ("en","India Briefing, BRICS investment platform still under development","https://www.india-briefing.com/news/brics-summit-2026-india-trade-investment-business-46913.html/"),
  ("en","IISD, China to chair BRICS in 2027","https://sdg.iisd.org/news/brics-countries-enhance-strategic-partnership/"),
  ("en","WHO, WHA79 daily update: PABS talks extended, 19 May 2026","https://www.who.int/news/item/19-05-2026-seventy-ninth-world-health-assembly---daily-update--19-may-2026"),
  ("en","TWN, WHA79: legal certainty stressed by developing countries, 20 May 2026","https://twn.my/title2/health.info/2026/hi260504.htm"),
  ("en","Carbon Pulse, a year in, Cali Fund contributions almost nonexistent, 6 Feb 2026","https://carbon-pulse.com/481249/"),
  ("en","Semafor, Brazil votes after a campaign dominated by tensions with Washington, 4 Oct 2026","https://www.semafor.com/article/10/04/2026/brazilians-vote-in-election-that-could-reshape-us-ties"),
 ]),
 ("Maps", [
  ("en","Country outlines: Natural Earth (public domain) via the world-atlas package, drawn with d3-geo","https://github.com/topojson/world-atlas"),
 ]),
]
