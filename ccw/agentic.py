"""
If, when and how to use agentic tools in each stage.

An agentic tool here means any AI system that does more than answer one question: it searches, drafts,
runs steps or takes actions. The policy ranks uses in five tiers and lowers the ceiling whenever a factor
of the task calls for it. The ceiling is the most an agent may do; a team can always choose less.

    A0  No agent. Humans only.
    A1  Retrieve and summarize: read-only work on public or cleared sources, every claim cited and dated.
    A2  Draft and analyze: the agent drafts; a named person reviews every output before anyone relies on it.
    A3  Act with approval: bounded actions inside the team's own systems, each approved, logged and reversible.
    A4  Autonomous in a sandbox: exercises and simulations on public or synthetic data only.

The rules come from this repository's CLAUDE.md (the eight convivial requirements, the human path,
the shock-doctrine guardrail) and from the Window 4 glossary.
"""
from dataclasses import dataclass, field, asdict
from typing import List, Optional

from .methodology import TIERS, Methodology, Plan, min_tier

TIER_NAMES = {
    "A0": "No agent",
    "A1": "Retrieve and summarize",
    "A2": "Draft and analyze",
    "A3": "Act with approval",
    "A4": "Autonomous in a sandbox",
}

TIER_CONTROLS = {
    "A0": ["Record that the step was done without agentic tools, and why."],
    "A1": ["Cite and date every claim the agent returns.", "A person checks citations against the source before use.",
           "Keep the query and output log."],
    "A2": ["A named reviewer approves every output before it is relied on.", "Label agent drafts as drafts.",
           "Keep a provenance log: model, version, where it ran, prompts and sources."],
    "A3": ["Per-action human approval.", "Every action logged and reversible, with a rollback plan.",
           "A kill switch any team member can use.", "The task can still be done without the agent (fallback tested)."],
    "A4": ["Sandbox only: public or synthetic data, no connection to live systems or external parties.",
           "Label every output as exercise material."],
}

CLASSIFICATIONS = ["public", "synthetic", "internal", "personal", "confidential", "classified"]
HOSTING = ["local-open", "sovereign-cloud", "public-utility", "foreign-commercial-cloud"]


@dataclass
class AgentTask:
    """Describe one proposed use of an agentic tool. Defaults describe the safest common case."""
    stage: str
    purpose: str
    data_classification: str = "public"
    hosting: str = "local-open"
    external_effect: bool = False      # communicates or acts outside the team (another government, the public, a vendor)
    reversible: bool = True            # can the effect be undone completely?
    affects_rights: bool = False       # decides, gates or ranks a person's right, benefit, aid or appeal
    reserved_decision: bool = False    # the decision is legally reserved to an official, negotiator or court
    crisis_active: bool = False        # a crisis window is open now (Stage 6 or an emergency)
    pre_approved_in_drill: bool = False  # approved and exercised in Stage 5 with its fallback
    human_path_exists: bool = True     # the task can still be done without the agent
    cross_border_data: bool = False    # data leaves the jurisdiction
    cross_border_agreement: bool = False  # a signed legal basis covers that transfer
    sandbox: bool = False              # exercise on public or synthetic data, no live systems
    centrally_operated_model: bool = True  # the model is run by a single firm or state (e.g. a frontier cloud model)
    analyses_ai_governance: bool = False   # the task is about AI policy or AI governance

    @classmethod
    def from_dict(cls, d: dict) -> "AgentTask":
        known = {k: v for k, v in d.items() if k in cls.__dataclass_fields__}
        return cls(**known)


@dataclass
class AgentDecision:
    task: AgentTask
    max_tier: str
    allowed: bool
    reasons: List[str] = field(default_factory=list)
    controls: List[str] = field(default_factory=list)
    convivial_flags: List[str] = field(default_factory=list)
    disclosures: List[str] = field(default_factory=list)

    @property
    def tier_name(self) -> str:
        return TIER_NAMES[self.max_tier]

    def to_dict(self) -> dict:
        d = asdict(self)
        d["tier_name"] = self.tier_name
        return d

    def to_markdown(self) -> str:
        t = self.task
        out = [f"### {t.stage}: {t.purpose}", "", f"**Ceiling: {self.max_tier} ({self.tier_name})**"
               + ("" if self.allowed else " — do this step without agentic tools."), ""]
        if self.reasons:
            out += ["Why:", ""] + [f"- {r}" for r in self.reasons] + [""]
        if self.convivial_flags:
            out += ["Convivial requirements at risk:", ""] + [f"- {f}" for f in self.convivial_flags] + [""]
        out += ["Controls:", ""] + [f"- {c}" for c in self.controls] + [""]
        if self.disclosures:
            out += ["Disclose:", ""] + [f"- {d}" for d in self.disclosures] + [""]
        return "\n".join(out)


def _validate(task: AgentTask) -> None:
    if task.data_classification not in CLASSIFICATIONS:
        raise ValueError(f"data_classification must be one of {CLASSIFICATIONS}")
    if task.hosting not in HOSTING:
        raise ValueError(f"hosting must be one of {HOSTING}")


def assess(task: AgentTask, plan: Optional[Plan] = None, profile: str = "domestic_national") -> AgentDecision:
    """
    Return the highest agentic tier allowed for the task, with reasons and required controls.

    `plan` is an adapted methodology plan; if omitted, the methodology is adapted to `profile`.
    """
    _validate(task)
    if plan is None:
        plan = Methodology.load().adapt(profile)
    prof = plan.profile
    stage = plan.stage(task.stage)
    reasons: List[str] = []
    flags: List[str] = []
    disclosures: List[str] = []

    # --- Sandbox: exercises on public or synthetic data -------------------------------------------
    if task.sandbox:
        if task.data_classification in ("public", "synthetic") and not task.external_effect:
            ceiling = "A4"
            reasons.append("Sandbox exercise on public or synthetic data with no live systems: up to A4.")
            return _finish(task, ceiling, reasons, flags, disclosures)
        reasons.append("A sandbox only counts as one with public or synthetic data and no external effect; assessing as real work.")

    # --- Starting ceiling from the plan --------------------------------------------------------------
    ceiling = stage.max_tier
    reasons.append(f"{stage.stage.name} allows up to {ceiling} for profile '{prof.name}'.")
    drill_ceiling = stage.stage.agentic.drilled_max_tier
    if task.pre_approved_in_drill and drill_ceiling:
        raised = min_tier(drill_ceiling, prof.global_max_tier, prof.stage_max_tier.get(task.stage))
        if TIERS.index(raised) > TIERS.index(ceiling):
            reasons.append(f"Pre-approved and drilled in Stage 5: ceiling raised to {raised}.")
            ceiling = raised

    def cap(tier: str, why: str) -> None:
        nonlocal ceiling
        if TIERS.index(tier) < TIERS.index(ceiling):
            ceiling = tier
            reasons.append(why)

    # --- Data and hosting -----------------------------------------------------------------------------
    if task.data_classification == "classified":
        cap("A0", "Classified material: no agentic tools outside an accredited system.")
    if task.hosting not in prof.allowed_hosting:
        if task.data_classification in ("public", "synthetic"):
            cap("A1", f"Hosting '{task.hosting}' is not cleared for this profile's non-public data: read-only work on public material only.")
        else:
            cap("A0", f"Hosting '{task.hosting}' is not allowed for {task.data_classification} data in this profile ({', '.join(prof.allowed_hosting)}).")
    if task.data_classification in ("personal", "confidential"):
        if task.hosting in ("foreign-commercial-cloud", "public-utility"):
            cap("A0", f"{task.data_classification.capitalize()} data may not go to {task.hosting} hosting.")
        cap("A2", f"{task.data_classification.capitalize()} data: drafting at most, under review.")
    if task.hosting == "foreign-commercial-cloud":
        flags.append("Requirement 6 (held in common): the model sits behind a foreign or private chokepoint.")
        if task.data_classification not in ("public", "synthetic"):
            cap("A0", "Non-public data on a foreign commercial cloud creates a chokepoint and a leak path.")
        else:
            cap("A1", "Foreign commercial cloud: read-only work on public material only.")
    if task.cross_border_data and not task.cross_border_agreement:
        cap("A0", "Data would leave the jurisdiction without a signed legal basis.")

    # --- Effects on people and on reserved decisions -----------------------------------------------
    if task.affects_rights:
        flags.append("Requirement 4 (a human path stays open): the task touches a person's rights, benefits or appeal.")
        cap("A2", "Rights, benefits or appeals: an agent may prepare material; a person decides.")
        if not task.human_path_exists:
            cap("A0", "No human path exists for a rights-affecting task: build the human path first.")
    if task.reserved_decision:
        cap("A2", "The decision is reserved to a named official, negotiator or court: the agent may only prepare it.")
    if task.external_effect:
        if not task.reversible:
            cap("A2", "Irreversible external effect (sending, publishing, signing): a person must do it.")
        else:
            cap("A3", "External effect: every action needs approval.")

    # --- Crisis timing: shock-doctrine symmetry applied to tools ---------------------------------------
    if task.crisis_active and not task.pre_approved_in_drill:
        cap("A1", "Shock-doctrine symmetry: no new agentic tool is introduced mid-crisis unless it was approved and drilled beforehand.")

    # --- Radical monopoly / offline parity ------------------------------------------------------------
    if not task.human_path_exists:
        flags.append("Requirement 3 (it stays optional): the task cannot be done without the agent (radical monopoly).")
        cap("A1", "Offline resilience parity: until the task can be done without the agent, use it read-only.")

    # --- Disclosure -----------------------------------------------------------------------------------
    if task.centrally_operated_model and task.analyses_ai_governance:
        disclosures.append("The analysis was assisted by a centrally operated model, which has a stake in AI governance outcomes. Say so in the output.")
    if task.centrally_operated_model and task.hosting in ("foreign-commercial-cloud",):
        disclosures.append("Name the model provider and where it ran in the provenance log.")

    return _finish(task, ceiling, reasons, flags, disclosures)


def _finish(task, ceiling, reasons, flags, disclosures) -> AgentDecision:
    controls: List[str] = []
    for t in TIERS[1:TIERS.index(ceiling) + 1] if ceiling != "A0" else ["A0"]:
        controls += TIER_CONTROLS[t]
    if ceiling == "A4":
        controls = TIER_CONTROLS["A4"] + TIER_CONTROLS["A1"]
    return AgentDecision(task=task, max_tier=ceiling, allowed=ceiling != "A0", reasons=reasons,
                         controls=controls, convivial_flags=flags, disclosures=disclosures)


def stage_guidance(plan: Plan) -> List[dict]:
    """Per-stage summary for docs and course handouts: ceiling, suitable uses and never-uses."""
    return [{"stage": s.id, "name": s.stage.name, "max_tier": s.max_tier, "tier_name": TIER_NAMES[s.max_tier],
             "suitable": s.stage.agentic.suitable, "never": s.stage.agentic.never} for s in plan.stages]
