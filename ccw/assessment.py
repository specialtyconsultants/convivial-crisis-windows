"""Pre-stack readiness scorecard (Stage 3): score indicators 0-3, find critical gaps, decide whether a plan is window-ready."""
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Union

from ._data import load_json

Level = Union[int, Dict[str, object]]


@dataclass(frozen=True)
class Indicator:
    id: str
    pillar: str
    critical: bool
    label: str
    question: str
    glossary: List[str]


@dataclass
class Score:
    indicator: Indicator
    level: Optional[int]
    evidence: str = ""
    owner: str = ""
    due: str = ""


@dataclass
class ReadinessReport:
    title: str
    scores: List[Score]
    pillars: Dict[str, str]
    levels: Dict[str, str]
    problems: List[str] = field(default_factory=list)

    def pillar_average(self, pillar: str) -> Optional[float]:
        vals = [s.level for s in self.scores if s.indicator.pillar == pillar and s.level is not None]
        return round(sum(vals) / len(vals), 2) if vals else None

    @property
    def critical_gaps(self) -> List[Score]:
        return [s for s in self.scores if s.indicator.critical and (s.level is None or s.level < 2)]

    @property
    def unscored(self) -> List[Score]:
        return [s for s in self.scores if s.level is None]

    @property
    def window_ready(self) -> bool:
        if self.critical_gaps or self.problems:
            return False
        return all((self.pillar_average(p) or 0) >= 1.5 for p in self.pillars)

    def gaps(self) -> List[Score]:
        """All indicators below level 2, critical first, lowest level first."""
        low = [s for s in self.scores if s.level is None or s.level < 2]
        return sorted(low, key=lambda s: (not s.indicator.critical, -1 if s.level is None else s.level))

    def to_dict(self) -> dict:
        return {"title": self.title, "window_ready": self.window_ready,
                "pillars": {p: self.pillar_average(p) for p in self.pillars},
                "critical_gaps": [s.indicator.id for s in self.critical_gaps],
                "problems": self.problems}

    def to_markdown(self) -> str:
        out = [f"# Pre-stack readiness: {self.title}", "",
               f"**Window-ready: {'yes' if self.window_ready else 'no'}**", "",
               "| Pillar | Average (0–3) |", "|---|---|"]
        for pid, name in self.pillars.items():
            avg = self.pillar_average(pid)
            out.append(f"| {name} | {'—' if avg is None else avg} |")
        out += [""]
        if self.problems:
            out += ["## Problems with the scores", ""] + [f"- {p}" for p in self.problems] + [""]
        out += ["## Gaps (below level 2)", "", "| Indicator | Critical | Level | Owner | Due |", "|---|---|---|---|---|"]
        for s in self.gaps():
            lvl = "unscored" if s.level is None else f"{s.level} · {self.levels[str(s.level)]}"
            out.append(f"| {s.indicator.label} | {'yes' if s.indicator.critical else ''} | {lvl} | {s.owner or '—'} | {s.due or '—'} |")
        out += ["", "## All indicators", ""]
        for s in self.scores:
            lvl = "unscored" if s.level is None else s.level
            ev = f" Evidence: {s.evidence}" if s.evidence else ""
            out.append(f"- **{s.indicator.label}** ({s.indicator.pillar}): {lvl}.{ev}")
        return "\n".join(out)


class Readiness:
    def __init__(self, raw: dict):
        self.raw = raw
        self.levels = raw["levels"]
        self.pillars = {p["id"]: p["name"] for p in raw["pillars"]}
        self.indicators = [Indicator(**i) for i in raw["indicators"]]

    @classmethod
    def load(cls) -> "Readiness":
        return cls(load_json("readiness.json"))

    def blank(self) -> Dict[str, dict]:
        """A fill-in template: {indicator_id: {level, evidence, owner, due, question}}."""
        return {i.id: {"level": None, "evidence": "", "owner": "", "due": "", "question": i.question} for i in self.indicators}

    def score(self, entries: Dict[str, Level], title: str = "Untitled") -> ReadinessReport:
        problems = []
        known = {i.id for i in self.indicators}
        for k in entries:
            if k not in known:
                problems.append(f"Unknown indicator '{k}'.")
        scores = []
        for ind in self.indicators:
            e = entries.get(ind.id)
            if isinstance(e, dict):
                level, evidence, owner, due = e.get("level"), str(e.get("evidence") or ""), str(e.get("owner") or ""), str(e.get("due") or "")
            else:
                level, evidence, owner, due = e, "", "", ""
            if level is not None:
                if not isinstance(level, int) or not 0 <= level <= 3:
                    problems.append(f"{ind.label}: level must be 0, 1, 2 or 3 (got {level!r}).")
                    level = None
                elif level == 3 and not evidence:
                    problems.append(f"{ind.label}: level 3 needs a drill or event report as evidence.")
            scores.append(Score(ind, level, evidence, owner, due))
        return ReadinessReport(title, scores, self.pillars, self.levels, problems)
