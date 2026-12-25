# Convivial Crisis Windows SDK (`ccw`)

A small, dependency-free Python toolkit that turns this repository's research into things a ministry, a city or a course can run:

| Module | What it does |
|---|---|
| `ccw.glossary` | The Window 4 glossary as data: look up a term, filter by stage or family, render Markdown |
| `ccw.methodology` | The eight-stage methodology and the profiles that adapt it (foreign ministry, multilateral, national, municipal, course) |
| `ccw.assessment` | Pre-stack readiness scorecard: 26 indicators in six pillars, scored 0–3, with a window-ready rule |
| `ccw.illich` | The eight convivial requirements for AI and digital tools, and the multiple-balance checklist |
| `ccw.casefile` | Case files in the board format (before / window / after; asset tables; the diplomatic template), with the evidence rule enforced |
| `ccw.agentic` | If, when and how to use agentic tools at each stage: a ceiling, the reasons and the required controls |
| `ccw.importers` | Converts the existing country boards (`scripts/dip_content.py`) into case files |
| `ccw.aiaudit` | The convivial audit of nine government AI procurement categories: a worksheet per category, and a checker that enforces the audit's rules and cross-checks every step against the agentic-tool policy |

Everything the SDK knows is in plain JSON under `ccw/data/`, so teams working in other languages can read the same glossary, methodology, profiles and indicators without Python.

## Install

Requires Python 3.9 or later and nothing else.

```bash
pip install -e .
```

Or run without installing, from the repository root:

```bash
python -m ccw --help
```

## Five-minute tour

List the profiles:

```bash
ccw profiles
```

Start a project for a city:

```bash
ccw init --profile domestic_municipal my-city
```

This writes `plan.md` (the methodology adapted to the profile), `readiness.json` (a blank scorecard), `case.json` (a case-file template) and `agent_tasks.json` (example agentic uses to edit).

Score the readiness file after filling in levels 0–3 with evidence:

```bash
ccw assess my-city/readiness.json
```

The command exits with code 2 while the plan is not window-ready, so it can gate a CI job.

Check proposed agentic uses against the policy:

```bash
ccw agent-check my-city/agent_tasks.json
```

Validate case files against the evidence rule:

```bash
ccw validate cases/diplomatic/*.json
```

Audit an AI system before buying it. Start from the closest of the nine categories, edit the worksheet for your own process, then check it:

```bash
ccw ai-audit init CAT-08 --system "Building permits" --out permits.json
```

```bash
ccw ai-audit check permits.json
```

The check fails (exit code 1) if a step automates a decision about a person, gives a "keep human" step an AI ceiling, or declares an AI use the agentic policy would refuse. It lists conditions to meet before go-live, such as drilling any tool that acts with approval, and ends with the role plan: every human role the system creates or expands. `ccw ai-audit list`, `show CAT-03` and `questions` print the categories, one category's audit, and the nine questions every open-scope bid must answer.

Look up a term:

```bash
ccw glossary "Offline Resilience Parity"
```

## Python API

```python
from ccw import Glossary, Methodology, Readiness, AgentTask, assess, evaluate_ai

g = Glossary.load()
print(g.get("Shock-Doctrine Symmetry").question)

plan = Methodology.load().adapt("foreign_ministry")
print(plan.stage("S5").max_tier)          # agentic ceiling for Stage 5 in this profile

report = Readiness.load().score({"trigger-statute": 2, "offline-parity": 1}, title="Payments")
print(report.window_ready, [s.indicator.label for s in report.critical_gaps])

decision = assess(AgentTask(stage="S6", purpose="Triage aid requests", data_classification="personal",
                            hosting="sovereign-cloud", affects_rights=True, crisis_active=True), plan=plan)
print(decision.max_tier, decision.reasons)

print(evaluate_ai({"anyone-can-use": True, "stays-optional": False}).verdict)
```

## Extending it

| To add | Edit | Then |
|---|---|---|
| A glossary term | `ccw/data/glossary.json` (give the source, the stages that use it, and a practical question) | `ccw docs` regenerates `docs/GLOSSARY.md`; tests check every stage reference resolves |
| A profile | `ccw/data/profiles.json` | `ccw plan --profile <id>` |
| A readiness indicator | `ccw/data/readiness.json` (link it to glossary terms; mark it critical only if a window cannot be used without it) | `ccw assess` |
| A stage activity for one project | `Methodology.adapt(profile, extra={...})` | no file change needed |
| A case pack | `cases/<pack>/*.json` | `ccw validate cases/<pack>/*.json` |
| A step or category in the AI audit | `ccw/data/ai_audit.json` (every step needs a verdict, a role answer, a ceiling and its flags) | `ccw docs` regenerates `docs/GOV_AI_CATEGORY_AUDIT.md`; tests check every default worksheet passes |

Run the tests before opening a pull request:

```bash
python -m unittest discover -s tests
```

## Design choices

- **No dependencies.** Ministry and university machines often cannot install packages freely.
- **Data first.** The JSON files are the source of truth; the Python code reads them, and the docs are generated from them.
- **People pass gates.** The SDK scores, checks and drafts. Every stage gate is decided by a named person.
- **Proposals stay labelled.** A case file cannot mark a cell as a fact, held or faded without a source.
