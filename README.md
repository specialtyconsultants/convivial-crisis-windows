# Convivial crisis windows

Ivan Illich's idea of **conviviality** (*Tools for Conviviality*, 1973) applied to crisis preparation. The project asks:

- Which crises open a window for convivial, rights-protecting institutions?
- What has to be built before the crisis?
- Who holds the common assets afterwards, including in a post-technofeudal digital economy?

It includes two-stage country studies of **Israel, Iran and Saudi Arabia**, current to December 2026.

| | |
|---|---|
| English | Which crises open a window for convivial institutions, and who holds the gains afterwards. |
| Español | Qué crisis abren una ventana para instituciones convivenciales y quién conserva los beneficios después. |
| Français | Quelles crises ouvrent une fenêtre pour des institutions conviviales, et qui en garde les acquis ensuite. |
| Русский | Какие кризисы открывают окно для конвивиальных институтов и кому достаются плоды потом. |
| 中文 | 哪些危机为共生性制度打开窗口，事后由谁掌握成果。 |
| 日本語 | どの危機がコンヴィヴィアルな制度への窓を開き、その成果を後で誰が保持するのか。 |
| العربية | أيّ الأزمات تفتح نافذة لمؤسسات قائمة على التآنس، ومن يحتفظ بالمكاسب بعدها. |
| עברית | אילו משברים פותחים חלון למוסדות של חיים משותפים, ומי מחזיק ברווחים אחר כך. |

The translations of the summary and glossary are working translations. Please open an issue or pull request if you can improve one.

## Contents

| File | What it is |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Definitions from Illich, a test for whether a given AI deployment is a convivial tool, pre-crisis legal and bureaucratic preparation, and the country-analysis template. It also serves as the context file for AI agents working on this research. |
| [`convivial.html`](convivial.html) | All eight whiteboard pages as one self-contained page. Open it on the first page; its country buttons and AI row lead to the others. Includes a page on the eight requirements for AI to count as a convivial tool, a glossary in which each term is defined with a short quoted passage from Illich or another theorist (names in eight languages), references, and a footnote on the AI model used. |
| `index.html` | A copy of `convivial.html`, so GitHub Pages serves it at the site root. |
| [`diplomatic.html`](diplomatic.html) | The sequel at the scale of states: tools, assets and benefits defined for countries, and five sectors (payments, medicines, data and AI, energy, food) in Brazil, India and South Africa, each read by crisis window, pre-stack, outcome and post-technofeudal objective. Adds a diplomatic-tier board (US trade pressure, IBSA, BRICS, G20, WTO, WHO, climate finance), three country maps and five sector maps. |
| `scripts/build_diplomatic.py`, `scripts/dip_content.py` | Rebuild `diplomatic.html`: `python3 scripts/build_diplomatic.py diplomatic.html` |
| [`g20-gdp-maps.html`](g20-gdp-maps.html) | The Miami G20 (Dec 2026) by GDP: a map in which each attending country's area equals its 2026 GDP, and an interactive 3D view with X = GDP, Y = inflation, Z = real growth (negative growth hangs below the floor) and a compass that turns with the view. IMF October 2026 projections. The 3D view loads three.js from jsDelivr. |
| `scripts/maps/` | Map specs and renderer. To redraw the maps: `cd scripts/maps && npm install && python3 maps_spec.py && node render.js`. To rebuild the G20 page: `node g20.js && python3 g20page.py` (same folder). |
| `data/board.json` | The whiteboard data the page was rendered from. |
| `scripts/build_html.py` | Rebuilds the page: `python3 scripts/build_html.py data/board.json convivial.html` |
| [`ccw/`](docs/SDK.md) | **The SDK.** A dependency-free Python toolkit for foreign ministries, domestic initiatives and courses: the Window 4 glossary as data, an eight-stage methodology adapted by profile, a pre-stack readiness scorecard, Illich's convivial tests, case files with the evidence rule enforced, and a policy for if, when and how to use agentic tools at each stage. |
| [`docs/`](docs/METHODOLOGY.md) | [Methodology](docs/METHODOLOGY.md), [agentic tools](docs/AGENTIC_TOOLS.md), [use cases](docs/USE_CASES.md), [government AI category audit](docs/GOV_AI_CATEGORY_AUDIT.md), [SDK guide](docs/SDK.md), a [white paper on preparing for a US high-inflation crisis](docs/white-papers/hyperinflation-preparedness/WHITE_PAPER.md) (AI-drafted by an expert panel, with its memos, red-team review and [process addenda](docs/white-papers/hyperinflation-preparedness/addenda/A_reasoning.md)), and generated references ([glossary](docs/GLOSSARY.md), [stage reference](docs/METHODOLOGY_REFERENCE.md)). |
| [`curriculum/`](curriculum/three-hour-course.md) | A three-hour course built on the methodology, drafted for co-development with partner ministries and IR programmes, a [90-minute lab](curriculum/lab-hyperinflation-preparedness/README.md) in which participants red-team the white paper's AI panel, and a [diplomatic lab example](curriculum/lab-egypt-yemen-red-sea/README.md) in which three ministers each from Egypt and Ansar Allah-run Yemen explore a Red Sea window, and a [multi-ministry lab example](curriculum/lab-holy-see-drc/README.md) in which nine delegates from the Holy See and the DR Congo explore Ebola, displacement, de-escalation, the environment and overlooked domains. |
| `cases/diplomatic/` | The Brazil, India, South Africa and diplomatic-tier boards as validated case files (`ccw import-diplomatic`). |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How partners add case packs, profiles, terms, translations and course adaptations. |

## The SDK and methodology

The methodology has eight stages in four phases. Five happen before any crisis, because a crisis does not create capacity: it moves authority to whoever is ready.

| Phase | Stages |
|---|---|
| Before: understand | S1 Mandate and convening · S2 Window mapping |
| Before: build | S3 Pre-stack audit · S4 Convivial design · S5 Consent and pre-positioning |
| During the window | S6 Window activation |
| After the window | S7 Hold and maintain · S8 Exit and learning |

Profiles adapt it for a **foreign ministry**, a **multilateral working group**, a **national government**, a **city or community**, or an **academic course**. Every stage carries a ceiling for agentic tools (from A0, no agent, to A4, autonomous in a sandbox). The ceiling drops for sensitive data, rights-affecting tasks, reserved decisions and open crisis windows.

Quick start (Python 3.9+, no other dependencies):

```bash
pip install -e .
```

```bash
ccw init --profile foreign_ministry my-project
```

```bash
ccw assess my-project/readiness.json
```

```bash
ccw agent-check my-project/agent_tasks.json
```

Before buying an AI system, audit it step by step against one question (can this step create or expand a human role?):

```bash
ccw ai-audit init CAT-01 --system "311 assistant" --out 311.json
```

```bash
ccw ai-audit check 311.json
```

Tests: `python -m unittest discover -s tests`.

## Pages

1. Crisis windows: six general cases (Puerto Rico, Victory Gardens, school closures, Cochabamba, Guifi.net, AI displacement)
2. After technofeudalism: who holds digital assets, who gains, risks and upkeep
   - AI as a convivial tool: eight requirements, where today's AI sits, and a test for any deployment
3. Israel: crisis windows
4. Israel: common assets
5. Iran: crisis windows
6. Iran: common assets
7. Saudi Arabia: crisis windows
8. Saudi Arabia: common assets

**Colour key:** green = gains held, orange = gains faded, hollow = unknown or proposal, gray = fact.

## Viewing

Open `convivial.html` in any browser. To publish it, turn on GitHub Pages for this repository (Settings → Pages → deploy from the `main` branch, root folder).

## Caveats

The figures describe wars, currencies and budgets that change monthly, and each one is dated. Hollow boxes are proposals or open questions, not findings. All three countries are treated with the same template and the same standard of evidence.

## Licence

Copyright 2026 Specialty Consultants.

- **Code and pages** (the `ccw` Python code, tests, scripts and HTML pages): [Apache License 2.0](LICENSE).
- **Documentation and content** (every Markdown file, including `docs/` and `curriculum/`; the course's data files in `curriculum/`; the case files in `cases/`; the SDK's content data in `ccw/data/`; and `data/board.json`): [Creative Commons Attribution 4.0](LICENSE-docs).

Quoted passages, cited figures (IMF, central banks and other sources) and Natural Earth map outlines stay under their owners' terms. To reuse the material, credit "Convivial Crisis Windows" by Specialty Consultants, CC BY 4.0, with a link to this repository.

## Credits

Drafted with Claude (Anthropic).
