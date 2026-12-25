"""The eight-stage methodology, profiles that adapt it, and the adapted plan a team works from."""
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from ._data import load_json

TIERS = ["A0", "A1", "A2", "A3", "A4"]


def min_tier(*tiers: Optional[str]) -> str:
    """The most restrictive of the given agentic tiers (None is ignored)."""
    present = [t for t in tiers if t]
    return min(present, key=TIERS.index) if present else "A0"


@dataclass(frozen=True)
class Gate:
    name: str
    criteria: List[str]
    decided_by: str = "human"


@dataclass(frozen=True)
class AgenticDefault:
    default_max_tier: str
    suitable: List[str]
    never: List[str]
    drilled_max_tier: Optional[str] = None  # ceiling for a tool approved and drilled in Stage 5 (operational stages only)


@dataclass(frozen=True)
class Stage:
    id: str
    phase: str
    name: str
    purpose: str
    key_question: str
    glossary: List[str]
    inputs: List[str]
    activities: List[str]
    outputs: List[str]
    gate: Gate
    guardrails: List[str]
    agentic: AgenticDefault

    @classmethod
    def from_dict(cls, d: dict) -> "Stage":
        d = dict(d)
        d["gate"] = Gate(**d["gate"])
        d["agentic"] = AgenticDefault(**d["agentic"])
        return cls(**d)


@dataclass(frozen=True)
class Profile:
    id: str
    name: str
    audience: str
    summary: str
    default_classification: str
    allowed_hosting: List[str]
    global_max_tier: str
    stage_max_tier: Dict[str, str]
    skip_stages: List[str]
    evidence_standard: str
    additions: Dict[str, Dict[str, List[str]]]
    sandbox: bool = False

    @classmethod
    def from_dict(cls, d: dict) -> "Profile":
        return cls(**d)


def load_profiles() -> Dict[str, Profile]:
    raw = load_json("profiles.json")
    return {p["id"]: Profile.from_dict(p) for p in raw["profiles"]}


def get_profile(profile_id: str) -> Profile:
    profiles = load_profiles()
    if profile_id not in profiles:
        raise KeyError(f"Unknown profile {profile_id!r}. Choose one of: {', '.join(profiles)}")
    return profiles[profile_id]


@dataclass
class AdaptedStage:
    """A stage as one profile runs it."""
    stage: Stage
    activities: List[str]
    outputs: List[str]
    guardrails: List[str]
    max_tier: str

    @property
    def id(self) -> str:
        return self.stage.id


@dataclass
class Plan:
    profile: Profile
    phases: List[dict]
    stages: List[AdaptedStage]
    skipped: List[str] = field(default_factory=list)
    loops: List[dict] = field(default_factory=list)

    def stage(self, stage_id: str) -> AdaptedStage:
        for s in self.stages:
            if s.id == stage_id:
                return s
        raise KeyError(f"Stage {stage_id} is not in this plan (skipped: {self.skipped})")

    def to_dict(self) -> dict:
        return {
            "profile": self.profile.id,
            "skipped": self.skipped,
            "stages": [{"id": s.id, "name": s.stage.name, "phase": s.stage.phase, "max_agentic_tier": s.max_tier,
                        "activities": s.activities, "outputs": s.outputs, "guardrails": s.guardrails,
                        "gate": {"name": s.stage.gate.name, "criteria": s.stage.gate.criteria}} for s in self.stages],
        }

    def to_markdown(self, glossary=None) -> str:
        p = self.profile
        out = [f"# Plan: {p.name}", "", p.summary, "", f"**Audience:** {p.audience}", "",
               f"**Evidence standard:** {p.evidence_standard}", "",
               f"**Agentic tools:** default data classification `{p.default_classification}`; allowed hosting: "
               f"{', '.join(p.allowed_hosting)}; highest tier for real work: {min_tier(p.global_max_tier, 'A3')}. "
               "Sandbox exercises on public or synthetic data may use A4.", ""]
        if self.skipped:
            out += [f"**Skipped stages:** {', '.join(self.skipped)}", ""]
        by_phase = {ph["id"]: ph for ph in self.phases}
        current = None
        for s in self.stages:
            if s.stage.phase != current:
                current = s.stage.phase
                out += [f"## Phase {current}: {by_phase[current]['name']}", ""]
            st = s.stage
            out += [f"### {st.id} · {st.name}", "", st.purpose, "", f"**Key question:** {st.key_question}", ""]
            if glossary is not None:
                names = [glossary.get(g).term for g in st.glossary]
                out += [f"**Concepts:** {', '.join(names)}", ""]
            out += ["**Activities**", ""] + [f"- {a}" for a in s.activities] + [""]
            out += ["**Outputs**", ""] + [f"- {o}" for o in s.outputs] + [""]
            out += [f"**Gate: {st.gate.name}** (decided by a {st.gate.decided_by})", ""] + [f"- [ ] {c}" for c in st.gate.criteria] + [""]
            out += ["**Guardrails**", ""] + [f"- {g}" for g in s.guardrails] + [""]
            out += [f"**Agentic tools: up to {s.max_tier}**", ""]
            out += [f"- Suitable: {u}" for u in st.agentic.suitable]
            out += [f"- Never: {n}" for n in st.agentic.never] + [""]
        if self.loops:
            out += ["## Loops", ""] + [f"- {l['from']} → {l['to']}: {l['why']}" for l in self.loops] + [""]
        return "\n".join(out)


class Methodology:
    def __init__(self, raw: dict):
        self.raw = raw
        self.name = raw["name"]
        self.version = raw["version"]
        self.summary = raw["summary"]
        self.phases = raw["phases"]
        self.loops = raw.get("loops", [])
        self.stages = [Stage.from_dict(s) for s in raw["stages"]]

    @classmethod
    def load(cls) -> "Methodology":
        return cls(load_json("methodology.json"))

    def stage(self, stage_id: str) -> Stage:
        for s in self.stages:
            if s.id == stage_id:
                return s
        raise KeyError(f"Unknown stage {stage_id!r}")

    def validate(self, glossary) -> List[str]:
        """Return problems: unknown glossary references, unknown phases, glossary terms pointing to unknown stages."""
        problems = []
        ids = {s.id for s in self.stages}
        phase_ids = {p["id"] for p in self.phases}
        for s in self.stages:
            if s.phase not in phase_ids:
                problems.append(f"{s.id}: unknown phase {s.phase}")
            if s.agentic.default_max_tier not in TIERS:
                problems.append(f"{s.id}: unknown tier {s.agentic.default_max_tier}")
            for g in s.glossary:
                if g not in glossary:
                    problems.append(f"{s.id}: unknown glossary term {g}")
        for t in glossary:
            for sid in t.stages:
                if sid not in ids:
                    problems.append(f"glossary {t.id}: unknown stage {sid}")
        return problems

    def adapt(self, profile, extra: Optional[dict] = None) -> Plan:
        """Apply a profile (id or Profile) and optional extra additions {stage_id: {activities|outputs|guardrails: [...]}}."""
        if isinstance(profile, str):
            profile = get_profile(profile)
        extra = extra or {}
        stages = []
        for s in self.stages:
            if s.id in profile.skip_stages:
                continue
            add = profile.additions.get(s.id, {})
            more = extra.get(s.id, {})
            stages.append(AdaptedStage(
                stage=s,
                activities=list(s.activities) + add.get("activities", []) + more.get("activities", []),
                outputs=list(s.outputs) + add.get("outputs", []) + more.get("outputs", []),
                guardrails=list(s.guardrails) + add.get("guardrails", []) + more.get("guardrails", []),
                max_tier=self._stage_tier(s, profile),
            ))
        return Plan(profile=profile, phases=self.phases, stages=stages,
                    skipped=list(profile.skip_stages), loops=self.loops)

    @staticmethod
    def _stage_tier(stage: Stage, profile: Profile) -> str:
        # Ceiling for real work. Sandbox exercises (public or synthetic data, no live systems) are handled
        # separately by ccw.agentic and may reach A4 whatever the stage.
        return min_tier(stage.agentic.default_max_tier, profile.stage_max_tier.get(stage.id), profile.global_max_tier)
