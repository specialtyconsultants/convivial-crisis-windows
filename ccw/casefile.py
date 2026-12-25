"""
Case files in the repository's board format, with the evidence rule enforced:
every claim is sourced, or labelled as unknown, a guess or a proposal.

Statuses map to the board colours (CLAUDE.md §4):
    held -> green, faded -> orange, unknown / proposal -> hollow, fact -> gray
"""
import json
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional

STATUSES = {"held": "green", "faded": "orange", "unknown": "hollow", "proposal": "hollow", "fact": "gray"}
NEEDS_SOURCE = {"held", "faded", "fact"}

TEMPLATES = {
    "crisis-windows": ["Before", "Crisis window", "After"],
    "assets": ["Asset", "Who holds it", "Who gains, and how", "Risks and upkeep"],
    "diplomatic": ["Crisis window", "Pre-stack", "Outcome", "Post-technofeudal objective"],
}


@dataclass
class Cell:
    text: str
    status: str = "fact"
    sources: List[str] = field(default_factory=list)
    date: str = ""

    @property
    def colour(self) -> str:
        return STATUSES.get(self.status, "?")


@dataclass
class Row:
    label: str
    cells: List[Cell]


@dataclass
class Case:
    id: str
    title: str
    jurisdiction: str
    template: str
    rows: List[Row]
    profile: str = ""
    as_of: str = ""
    sources: List[str] = field(default_factory=list)
    notes: str = ""

    @property
    def columns(self) -> List[str]:
        return TEMPLATES[self.template]

    # ---- validation ------------------------------------------------------------------------------
    def validate(self) -> List[str]:
        problems = []
        if self.template not in TEMPLATES:
            return [f"Unknown template '{self.template}'. Use one of {list(TEMPLATES)}."]
        if not self.as_of:
            problems.append("Case has no 'as_of' date: date the whole case file.")
        n = len(self.columns)
        for r in self.rows:
            if len(r.cells) != n:
                problems.append(f"Row '{r.label}': {len(r.cells)} cells, template '{self.template}' needs {n}.")
            for col, c in zip(self.columns, r.cells):
                where = f"Row '{r.label}', column '{col}'"
                if c.status not in STATUSES:
                    problems.append(f"{where}: unknown status '{c.status}'.")
                elif c.status in NEEDS_SOURCE and not (c.sources or self.sources):
                    problems.append(f"{where}: status '{c.status}' needs a source, or relabel it unknown or proposal.")
                if not c.text.strip():
                    problems.append(f"{where}: empty cell.")
            if self.template in ("crisis-windows", "diplomatic"):
                last = r.cells[-2] if self.template == "diplomatic" else r.cells[-1]
                if last.status not in ("held", "faded", "unknown"):
                    problems.append(f"Row '{r.label}': the outcome column must be held, faded or unknown.")
        return problems

    # ---- I/O -------------------------------------------------------------------------------------
    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "Case":
        rows = [Row(r["label"], [Cell(**c) for c in r["cells"]]) for r in d.get("rows", [])]
        fields = {k: v for k, v in d.items() if k in cls.__dataclass_fields__ and k != "rows"}
        return cls(rows=rows, **fields)

    def save(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path: str) -> "Case":
        with open(path, encoding="utf-8") as f:
            return cls.from_dict(json.load(f))

    def to_markdown(self) -> str:
        cols = self.columns
        out = [f"# {self.title}", "", f"{self.jurisdiction} · template `{self.template}`" + (f" · as of {self.as_of}" if self.as_of else ""), "",
               "| Row | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
        for r in self.rows:
            cells = [f"[{c.colour}] {c.text}".replace("|", "\\|").replace("\n", " ") for c in r.cells]
            out.append(f"| {r.label} | " + " | ".join(cells) + " |")
        if self.sources:
            out += ["", "**Sources**", ""] + [f"- {s}" for s in self.sources]
        return "\n".join(out)
