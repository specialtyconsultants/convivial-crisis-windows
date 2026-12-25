# Contributing

This project is being developed with foreign ministries, international relations programmes and domestic partners. Contributions of every size are welcome: a corrected figure, a translation, a case pack, a profile, or a whole course adaptation.

## Ground rules

These come from `CLAUDE.md` §4 and apply to everything in the repository:

1. **Source every claim, or label it.** A cell marked as a fact, held or faded needs a source. Anything else is unknown, a guess or a proposal. `ccw validate` checks this.
2. **Date every figure.** Wars, currencies, elections and budgets change monthly.
3. **Be evenhanded.** Use the same template, tone and standard of evidence for every country, your own included.
4. **State-built is not convivial by default.** Say who governs an asset, whether its use is optional, and whether a person can act without it.
5. **Never post confidential or classified material** in an issue, pull request or case file. Case packs are public.

## What to contribute, and how

| Contribution | Where | Check before submitting |
|---|---|---|
| A case pack for your country, region or city | `cases/<pack-name>/*.json` | `ccw validate cases/<pack-name>/*.json` passes |
| A glossary term | `ccw/data/glossary.json` | Give the source, the stages that use it and a practical question; run `ccw docs` and the tests |
| A profile for your institution type | `ccw/data/profiles.json` | `ccw plan --profile <id>` reads well; tests pass |
| A readiness indicator | `ccw/data/readiness.json` | Linked to glossary terms; critical only if a window cannot be used without it |
| A use case | `docs/USE_CASES.md` | Every field filled; a case file attached |
| A translation | `translations/<lang>/` (create it) | Name the source file and its version |
| A course adaptation | `curriculum/` | Say which audience and how long |

Run the tests:

```bash
python -m unittest discover -s tests
```

## Proposing changes to the methodology

Open an issue first. Describe the stage, the change, and a real case where the current version failed or would have failed. Changes to gates, guardrails and the agentic policy get the most scrutiny, because they decide what people may do during a crisis.

## Licence

No licence has been chosen yet, so all rights are reserved until one is added. Partners who need a licence before contributing should say so in an issue.
