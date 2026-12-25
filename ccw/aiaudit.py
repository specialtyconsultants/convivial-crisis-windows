"""
Convivial audit of government AI procurement categories (CAT-01 to CAT-09).

Every step of every category answers one question: can this step be done in a way that creates a human role or
expands an existing one? Each step carries a verdict (automate, assist, keep human, don't build), the human role it
can create or expand, and the highest AI use it allows. A city copies a category into a worksheet, edits it for its
own process, and checks it: the checker enforces the audit's rules and cross-checks every step against the
agentic-tool policy in ccw.agentic, so a ceiling the policy would refuse is caught before procurement.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from ._data import load_json
from .agentic import AgentTask, TIER_NAMES, assess
from .methodology import TIERS, Methodology

VERDICT_LABEL = {"automate": "Automate", "assist": "Assist", "keep_human": "Keep human",
                 "dont_build": "Don't build", "per_category": "Audit again by category"}


@dataclass
class StepResult:
    step: str
    verdict: str
    declared: Optional[str]
    policy: Optional[str] = None
    role_created: bool = False
    role: str = ""
    errors: List[str] = field(default_factory=list)
    conditions: List[str] = field(default_factory=list)


@dataclass
class AuditCheck:
    system: str
    category: str
    profile: str
    results: List[StepResult]
    worksheet_errors: List[str] = field(default_factory=list)
    worksheet_conditions: List[str] = field(default_factory=list)

    @property
    def errors(self) -> List[str]:
        return self.worksheet_errors + [f"{r.step}: {e}" for r in self.results for e in r.errors]

    @property
    def conditions(self) -> List[str]:
        return self.worksheet_conditions + [f"{r.step}: {c}" for r in self.results for c in r.conditions]

    @property
    def ok(self) -> bool:
        return not self.errors

    @property
    def role_plan(self) -> List[Dict[str, str]]:
        return [{"step": r.step, "role": r.role} for r in self.results if r.role_created]

    def to_dict(self) -> dict:
        return {"system": self.system, "category": self.category, "profile": self.profile, "ok": self.ok,
                "errors": self.errors, "conditions": self.conditions, "role_plan": self.role_plan,
                "steps": [{"step": r.step, "verdict": r.verdict, "declared": r.declared, "policy": r.policy}
                          for r in self.results]}

    def to_markdown(self) -> str:
        out = [f"# AI audit check: {self.system}", "",
               f"Category {self.category} · profile `{self.profile}` · "
               + ("**passes** (no rule broken)" if self.ok else f"**{len(self.errors)} problem(s) to fix**"), ""]
        if self.errors:
            out += ["## Problems to fix", ""] + [f"- {e}" for e in self.errors] + [""]
        if self.conditions:
            out += ["## Conditions before go-live", ""] + [f"- {c}" for c in self.conditions] + [""]
        out += ["## Steps", "", "| Step | Verdict | Declared AI use | Policy allows | Creates or expands a role? |",
                "|---|---|---|---|---|"]
        for r in self.results:
            dec = "—" if r.declared is None else f"{r.declared} {TIER_NAMES[r.declared]}"
            pol = "—" if r.policy is None else f"{r.policy} {TIER_NAMES[r.policy]}"
            out.append(f"| {r.step} | {VERDICT_LABEL.get(r.verdict, r.verdict)} | {dec} | {pol} | {'yes' if r.role_created else 'no'} |")
        out += ["", "## Role plan", ""]
        out += [f"- **{p['step']}:** {p['role']}" for p in self.role_plan] or ["- No human role is created or expanded. Revisit the role question for each step."]
        return "\n".join(out)


class AIAudit:
    def __init__(self, raw: dict):
        self.raw = raw
        self.categories = {c["id"]: c for c in raw["categories"]}
        self.questions = raw["open_scope_questions"]
        self.role_question = raw["role_question"]

    @classmethod
    def load(cls) -> "AIAudit":
        return cls(load_json("ai_audit.json"))

    def category(self, cat_id: str) -> dict:
        key = cat_id.upper()
        if key not in self.categories:
            raise KeyError(f"Unknown category {cat_id!r}. Choose one of: {', '.join(self.categories)}")
        return self.categories[key]

    # ---- worksheet ---------------------------------------------------------------------------------
    def worksheet(self, cat_id: str, profile: str = "domestic_municipal", system: str = "",
                  hosting: str = "sovereign-cloud") -> dict:
        """A fill-in copy of a category: the city edits steps, verdicts, roles, ceilings and flags for its own process."""
        cat = self.category(cat_id)
        steps = []
        for s in cat["steps"]:
            steps.append({"step": s["step"], "who_today": "", "verdict": s["verdict"], "role_created": s["role_created"],
                          "role": s["role"], "ceiling": s["ceiling"], "flags": dict(s["flags"], human_path_exists=True),
                          "notes": s["verdict_text"]})
        ws = {"category": cat["id"], "system": system or cat["name"], "profile": profile,
              "stage": "S7", "hosting": hosting, "drilled": False,
              "note": ("Edit each step for your own process. verdict: automate | assist | keep_human | dont_build. "
                       "ceiling: A0 none, A1 retrieve and summarize, A2 draft and analyze, A3 act with approval. "
                       "Set drilled to true only after the tool has been approved and exercised in a drill. "
                       "Then run: ccw ai-audit check <this file>"),
              "steps": steps}
        if cat["id"] == "CAT-09":
            ws["open_scope_answers"] = {q: "" for q in self.questions}
        return ws

    # ---- check -------------------------------------------------------------------------------------
    def check(self, ws: dict) -> AuditCheck:
        profile = ws.get("profile", "domestic_municipal")
        plan = Methodology.load().adapt(profile)
        stage = ws.get("stage", "S7")
        ws_errors, ws_conditions = [], []
        if ws.get("category", "").upper() not in self.categories:
            ws_errors.append(f"Unknown category {ws.get('category')!r}.")
        if not ws.get("steps"):
            ws_errors.append("The worksheet has no steps.")
        unanswered_today = sum(1 for s in ws.get("steps", []) if not str(s.get("who_today", "")).strip())
        if unanswered_today:
            ws_conditions.append(f"Record who does the step today for {unanswered_today} step(s) (open-scope question 1).")
        if ws.get("category", "").upper() == "CAT-09":
            blank = [q for q, a in ws.get("open_scope_answers", {}).items() if not str(a).strip()]
            if blank:
                ws_errors.append(f"An open-scope bid must answer all nine questions; {len(blank)} unanswered.")
        results = [self._check_step(s, ws, plan, stage) for s in ws.get("steps", [])]
        return AuditCheck(ws.get("system", ""), ws.get("category", ""), profile, results, ws_errors, ws_conditions)

    def _check_step(self, s: dict, ws: dict, plan, stage: str) -> StepResult:
        verdict = s.get("verdict")
        ceiling = s.get("ceiling")
        flags = s.get("flags", {})
        r = StepResult(step=s.get("step", "(unnamed step)"), verdict=verdict, declared=ceiling,
                       role_created=bool(s.get("role_created")), role=str(s.get("role", "")).strip())
        if verdict not in VERDICT_LABEL:
            r.errors.append(f"Unknown verdict {verdict!r}.")
            return r
        if not r.role:
            r.errors.append("Answer the role question: can this step create or expand a human role? Name it, or say why not.")
        if verdict == "per_category":
            r.conditions.append("Audit this step again using the category the proposed system belongs to.")
            return r
        if ceiling not in TIERS[:4]:
            r.errors.append(f"Ceiling must be A0, A1, A2 or A3 (got {ceiling!r}).")
            return r
        if verdict in ("keep_human", "dont_build") and ceiling != "A0":
            r.errors.append(f"{VERDICT_LABEL[verdict]} means no AI in this step, so the ceiling must be A0 (got {ceiling}).")
        if verdict in ("automate", "assist") and ceiling == "A0":
            r.errors.append(f"{VERDICT_LABEL[verdict]} needs an AI ceiling above A0; otherwise mark the step keep_human.")
        if flags.get("affects_rights") and verdict == "automate":
            r.errors.append("This step touches a person's rights, benefits or appeal: assist or keep human, never automate.")
        if flags.get("affects_rights") and flags.get("reserved_decision") and verdict != "keep_human":
            r.errors.append("A decision about a person stays with a named person: mark it keep_human.")
        if flags.get("affects_rights") and not flags.get("human_path_exists", True) and verdict != "keep_human":
            r.errors.append("No human path exists for a rights-affecting step: build the human path first.")
        if ceiling == "A0":
            r.policy = "A0"
            return r
        # Cross-check with the agentic-tool policy.
        task = self._task(s, ws, stage, drilled=bool(ws.get("drilled") or s.get("drilled")))
        decision = assess(task, plan=plan)
        r.policy = decision.max_tier
        if TIERS.index(ceiling) > TIERS.index(decision.max_tier):
            drilled = assess(self._task(s, ws, stage, drilled=True), plan=plan)
            if TIERS.index(ceiling) <= TIERS.index(drilled.max_tier):
                r.conditions.append(f"{ceiling} requires the tool to be approved and drilled first (Stage 5), with its fallback running.")
            else:
                r.errors.append(f"Declared {ceiling} but the agentic policy allows {decision.max_tier}: {decision.reasons[-1]}")
        return r

    @staticmethod
    def _task(s: dict, ws: dict, stage: str, drilled: bool) -> AgentTask:
        f = s.get("flags", {})
        return AgentTask(stage=stage, purpose=s.get("step", ""),
                         data_classification=f.get("data_classification", "internal"),
                         hosting=s.get("hosting", ws.get("hosting", "sovereign-cloud")),
                         external_effect=bool(f.get("external_effect")), reversible=bool(f.get("reversible", True)),
                         affects_rights=bool(f.get("affects_rights")), reserved_decision=bool(f.get("reserved_decision")),
                         human_path_exists=bool(f.get("human_path_exists", True)), pre_approved_in_drill=drilled,
                         centrally_operated_model=bool(f.get("centrally_operated_model", True)))

    # ---- rendering ---------------------------------------------------------------------------------
    def category_markdown(self, cat_id: str) -> str:
        c = self.category(cat_id)
        out = [f"## {c['id']} · {c['name']}", "", c["lead"], "",
               "| Step | Verdict | Can it create or expand a human role? | Highest AI use |", "| --- | --- | --- | --- |"]
        out += [f"| {s['step']} | {s['verdict_text']} | {s['role']} | {s['ceiling_text']} |" for s in c["steps"]]
        if c["id"] == "CAT-09":
            out += ["", "### The nine questions every proposal must answer", ""] + [f"{i}. {q}" for i, q in enumerate(self.questions, 1)]
        out += ["", "| | Pros of automating | Cons of automating |", "| --- | --- | --- |",
                f"| In the service | {c['service']['pros']} | {c['service']['cons']} |",
                f"| In the build | {c['build']['pros']} | {c['build']['cons']} |"]
        if c.get("requirements_at_risk"):
            out += ["", f"**Convivial requirements at risk:** {c['requirements_at_risk']}"]
        return "\n".join(out)

    def reference_markdown(self) -> str:
        r = self.raw
        out = ["# Convivial audit of government AI procurement categories", "",
               "Generated from `ccw/data/ai_audit.json` by `ccw docs`. Edit the JSON, not this file. "
               "Run it on your own process with `ccw ai-audit init CAT-0X` and `ccw ai-audit check`.", "",
               r["intro"], "", "## At a glance", "",
               "| Category | Start here? | Must stay human | Human roles it can create or expand | Highest AI use |",
               "| --- | --- | --- | --- | --- |"]
        for c in self.categories.values():
            g = c["at_a_glance"]
            out.append(f"| {c['id']} {c['name']} | {g['start']} | {g['must_stay_human']} | {g['roles']} | {g['highest_ai_use']} |")
        out += ["", "## How to read the audit", "", f"Every step answers one question: *{self.role_question}*", "",
                "| Verdict | Meaning |", "| --- | --- |"]
        out += [f"| {VERDICT_LABEL[k]} | {v} |" for k, v in r["verdicts"].items()]
        out += ["", "AI ceilings: " + "; ".join(f"{k} {v}" for k, v in TIER_NAMES.items() if k != "A4")
                + ". Pros and cons are split into the **service** (the process residents and staff experience) and the "
                  "**build** (procurement, data, integration and upkeep).", ""]
        for cid in self.categories:
            out += [self.category_markdown(cid), ""]
        out += ["## Cross-cutting findings", ""] + [f"{i}. {f}" for i, f in enumerate(r["findings"], 1)]
        out += ["", "## Sources", ""] + [f"- [{s['label']}]({s['url']})" for s in r["sources"]]
        return "\n".join(out) + "\n"
