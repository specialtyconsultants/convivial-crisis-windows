"""Command-line interface: `ccw <command>` or `python -m ccw <command>`."""
import argparse
import json
import os
import sys

from . import __version__
from .agentic import AgentTask, TIER_NAMES, assess, stage_guidance
from .aiaudit import AIAudit
from .assessment import Readiness
from .casefile import Case
from .glossary import Glossary
from .importers import load_diplomatic
from .methodology import TIERS, Methodology, load_profiles, min_tier
from ._data import read_text


def _write(text: str, out: str = None) -> None:
    if out:
        with open(out, "w", encoding="utf-8") as f:
            f.write(text + ("" if text.endswith("\n") else "\n"))
        print(f"wrote {out}")
    else:
        print(text)


def cmd_glossary(a) -> int:
    g = Glossary.load()
    if a.term:
        t = g.find(a.term)
        if not t:
            print(f"No term '{a.term}'. Try: ccw glossary --search {a.term.split()[0]}", file=sys.stderr)
            return 1
        print(t.to_markdown())
        return 0
    terms = list(g)
    if a.stage:
        terms = g.by_stage(a.stage)
    if a.family:
        terms = [t for t in terms if t.family == a.family]
    if a.search:
        terms = [t for t in terms if t in g.search(a.search)]
    for t in terms:
        print(f"{t.id:40s} {t.term}  [{t.family}; {', '.join(t.stages)}]")
    return 0


def cmd_profiles(a) -> int:
    for p in load_profiles().values():
        print(f"{p.id:20s} {p.name}: {p.summary}")
    return 0


def cmd_plan(a) -> int:
    plan = Methodology.load().adapt(a.profile)
    if a.json:
        _write(json.dumps(plan.to_dict(), indent=2, ensure_ascii=False), a.out)
    else:
        _write(plan.to_markdown(Glossary.load()), a.out)
    return 0


def cmd_assess(a) -> int:
    with open(a.file, encoding="utf-8") as f:
        data = json.load(f)
    title = data.get("title", os.path.basename(a.file))
    entries = data["indicators"] if "indicators" in data else {k: v for k, v in data.items() if k != "title"}
    report = Readiness.load().score(entries, title=title)
    _write(json.dumps(report.to_dict(), indent=2) if a.json else report.to_markdown(), a.out)
    return 0 if report.window_ready else 2


def cmd_agent_check(a) -> int:
    with open(a.file, encoding="utf-8") as f:
        data = json.load(f)
    tasks = data["tasks"] if isinstance(data, dict) else data
    profile = a.profile or (data.get("profile") if isinstance(data, dict) else None) or "domestic_national"
    plan = Methodology.load().adapt(profile)
    decisions = [assess(AgentTask.from_dict(t), plan=plan) for t in tasks]
    if a.json:
        _write(json.dumps([d.to_dict() for d in decisions], indent=2, ensure_ascii=False), a.out)
    else:
        lines = [f"# Agentic-tool decisions ({plan.profile.name})", "", "| Stage | Task | Ceiling |", "|---|---|---|"]
        lines += [f"| {d.task.stage} | {d.task.purpose} | {d.max_tier} · {d.tier_name} |" for d in decisions]
        lines += [""] + [d.to_markdown() for d in decisions]
        _write("\n".join(lines), a.out)
    return 0


def cmd_validate(a) -> int:
    worst = 0
    for path in a.files:
        case = Case.load(path)
        problems = case.validate()
        if problems:
            worst = 1
            print(f"{path}: {len(problems)} problem(s)")
            for p in problems:
                print(f"  - {p}")
        else:
            print(f"{path}: ok")
    return worst


def cmd_import(a) -> int:
    os.makedirs(a.out, exist_ok=True)
    for case in load_diplomatic(a.source):
        path = os.path.join(a.out, f"{case.id}.json")
        case.save(path)
        print(f"wrote {path} ({len(case.rows)} rows)")
    return 0


def cmd_init(a) -> int:
    os.makedirs(a.dir, exist_ok=True)
    plan = Methodology.load().adapt(a.profile)
    files = {
        "plan.md": plan.to_markdown(Glossary.load()),
        "readiness.json": json.dumps({"title": os.path.basename(os.path.abspath(a.dir)),
                                      "indicators": Readiness.load().blank()}, indent=2, ensure_ascii=False),
        "case.json": read_text("templates", "case_crisis_windows.json"),
        "agent_tasks.json": read_text("templates", "agent_tasks.json").replace('"profile": "domestic_national"', f'"profile": "{a.profile}"'),
    }
    for name, text in files.items():
        path = os.path.join(a.dir, name)
        if os.path.exists(path) and not a.force:
            print(f"skip {path} (exists; use --force to overwrite)")
            continue
        _write(text, path)
    print(f"\nNext: fill readiness.json, then `ccw assess {os.path.join(a.dir, 'readiness.json')}`")
    return 0


def cmd_docs(a) -> int:
    os.makedirs(a.out, exist_ok=True)
    g, m = Glossary.load(), Methodology.load()
    _write(g.to_markdown(), os.path.join(a.out, "GLOSSARY.md"))
    lines = ["# Methodology reference", "", "Generated from `ccw/data/methodology.json` by `ccw docs`. Edit the JSON, not this file.",
             "See [METHODOLOGY.md](METHODOLOGY.md) for the narrative guide.", "", m.summary, ""]
    lines += ["## Agentic ceilings by stage and profile", "", "| Stage | " + " | ".join(p.name for p in load_profiles().values()) + " |",
              "|---|" + "---|" * len(load_profiles())]
    plans = {pid: m.adapt(pid) for pid in load_profiles()}
    for s in m.stages:
        row = []
        for pid, plan in plans.items():
            if s.id in plan.skipped:
                row.append("skipped")
                continue
            base = plan.stage(s.id).max_tier
            if s.agentic.drilled_max_tier:
                drilled = min_tier(s.agentic.drilled_max_tier, plan.profile.global_max_tier, plan.profile.stage_max_tier.get(s.id))
                row.append(f"{base} / {max(base, drilled, key=TIERS.index)}")
            else:
                row.append(base)
        lines.append(f"| {s.id} {s.name} | " + " | ".join(row) + " |")
    lines += ["", "Where a cell shows two tiers: default ceiling / ceiling for a tool approved and drilled in Stage 5 (operational stages only). "
              "A4 applies only to sandbox exercises on public or synthetic data. Tiers: "
              + "; ".join(f"{k} {v}" for k, v in TIER_NAMES.items()) + ".", ""]
    lines += [plans["domestic_national"].to_markdown(g).replace("# Plan: Domestic: national government", "## Base stages (as run by the domestic national profile)")]
    _write("\n".join(lines), os.path.join(a.out, "METHODOLOGY_REFERENCE.md"))
    _write(AIAudit.load().reference_markdown(), os.path.join(a.out, "GOV_AI_CATEGORY_AUDIT.md"))
    return 0


def cmd_ai_audit(a) -> int:
    audit = AIAudit.load()
    if a.action == "list":
        for cid, c in audit.categories.items():
            g = c["at_a_glance"]
            print(f"{cid}  {c['name']:40s} start: {g['start']}")
        return 0
    if a.action == "show":
        if not a.target:
            print("Name a category, e.g. ccw ai-audit show CAT-03", file=sys.stderr)
            return 1
        _write(audit.category_markdown(a.target), a.out)
        return 0
    if a.action == "questions":
        _write("\n".join(f"{i}. {q}" for i, q in enumerate(audit.questions, 1)), a.out)
        return 0
    if a.action == "init":
        if not a.target:
            print("Name a category, e.g. ccw ai-audit init CAT-08 --out permits.json", file=sys.stderr)
            return 1
        ws = audit.worksheet(a.target, profile=a.profile, system=a.system or "")
        _write(json.dumps(ws, indent=2, ensure_ascii=False), a.out)
        return 0
    if a.action == "check":
        if not a.target:
            print("Give a worksheet file, e.g. ccw ai-audit check permits.json", file=sys.stderr)
            return 1
        with open(a.target, encoding="utf-8") as f:
            result = audit.check(json.load(f))
        _write(json.dumps(result.to_dict(), indent=2, ensure_ascii=False) if a.json else result.to_markdown(), a.out)
        return 0 if result.ok else 1
    return 1


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ccw", description="Convivial Crisis Windows SDK")
    p.add_argument("--version", action="version", version=f"ccw {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("glossary", help="list or look up glossary terms")
    s.add_argument("term", nargs="?")
    s.add_argument("--stage"); s.add_argument("--family"); s.add_argument("--search")
    s.set_defaults(func=cmd_glossary)

    s = sub.add_parser("profiles", help="list profiles")
    s.set_defaults(func=cmd_profiles)

    s = sub.add_parser("plan", help="print the methodology adapted to a profile")
    s.add_argument("--profile", default="domestic_national"); s.add_argument("--out"); s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_plan)

    s = sub.add_parser("assess", help="score a readiness file (exit 2 if not window-ready)")
    s.add_argument("file"); s.add_argument("--out"); s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_assess)

    s = sub.add_parser("agent-check", help="decide the agentic-tool ceiling for proposed tasks")
    s.add_argument("file"); s.add_argument("--profile"); s.add_argument("--out"); s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_agent_check)

    s = sub.add_parser("validate", help="check case files against the evidence rule")
    s.add_argument("files", nargs="+")
    s.set_defaults(func=cmd_validate)

    s = sub.add_parser("import-diplomatic", help="convert scripts/dip_content.py into case files")
    s.add_argument("source", nargs="?", default="scripts/dip_content.py"); s.add_argument("--out", default="cases/diplomatic")
    s.set_defaults(func=cmd_import)

    s = sub.add_parser("init", help="start a project folder for a profile")
    s.add_argument("dir"); s.add_argument("--profile", default="domestic_national"); s.add_argument("--force", action="store_true")
    s.set_defaults(func=cmd_init)

    s = sub.add_parser("ai-audit", help="audit government AI categories: list | show CAT | questions | init CAT | check FILE")
    s.add_argument("action", choices=["list", "show", "questions", "init", "check"])
    s.add_argument("target", nargs="?", help="a category id (show, init) or a worksheet file (check)")
    s.add_argument("--profile", default="domestic_municipal"); s.add_argument("--system", help="name of the system or process (init)")
    s.add_argument("--out"); s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_ai_audit)

    s = sub.add_parser("docs", help="regenerate the generated references in docs/")
    s.add_argument("--out", default="docs")
    s.set_defaults(func=cmd_docs)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
