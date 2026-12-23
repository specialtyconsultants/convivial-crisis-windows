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

Run the tests before opening a pull request:

```bash
python -m unittest discover -s tests
```

## Design choices

- **No dependencies.** Ministry and university machines often cannot install packages freely.
- **Data first.** The JSON files are the source of truth; the Python code reads them, and the docs are generated from them.
- **People pass gates.** The SDK scores, checks and drafts. Every stage gate is decided by a named person.
- **Proposals stay labelled.** A case file cannot mark a cell as a fact, held or faded without a source.
