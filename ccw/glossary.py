"""The Window 4 glossary as data: look up terms, filter by stage or family, render Markdown."""
from dataclasses import dataclass, field
from typing import List, Optional

from ._data import load_json


@dataclass(frozen=True)
class Term:
    id: str
    term: str
    family: str
    source: str
    definition: str
    where_seen: List[str]
    stages: List[str]
    question: str
    notes: Optional[str] = None
    sdk: Optional[str] = None
    examples_to_verify: List[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        lines = [f"### {self.term}", "", f"*{self.source}* · family: `{self.family}` · seen: {', '.join(self.where_seen)}", "",
                 self.definition, "", f"**Ask:** {self.question}", "",
                 f"**Used in stages:** {', '.join(self.stages)}"]
        if self.sdk:
            lines += ["", f"**In the SDK:** {self.sdk}"]
        if self.notes:
            lines += ["", f"**Note:** {self.notes}"]
        for ex in self.examples_to_verify:
            lines += ["", f"**To verify before citing:** {ex}"]
        return "\n".join(lines)


class Glossary:
    def __init__(self, terms: List[Term], families: dict, note: str = ""):
        self.terms = terms
        self.families = families
        self.note = note
        self._by_id = {t.id: t for t in terms}

    @classmethod
    def load(cls) -> "Glossary":
        raw = load_json("glossary.json")
        return cls([Term(**t) for t in raw["terms"]], raw.get("families", {}), raw.get("note", ""))

    def __iter__(self):
        return iter(self.terms)

    def __len__(self):
        return len(self.terms)

    def __contains__(self, key: str) -> bool:
        return self.find(key) is not None

    def find(self, key: str) -> Optional[Term]:
        """Find a term by id or by name (case-insensitive)."""
        if key in self._by_id:
            return self._by_id[key]
        k = key.strip().lower()
        for t in self.terms:
            if t.term.lower() == k or t.id == k.replace(" ", "-"):
                return t
        return None

    def get(self, key: str) -> Term:
        t = self.find(key)
        if t is None:
            raise KeyError(f"Unknown glossary term: {key!r}")
        return t

    def by_stage(self, stage_id: str) -> List[Term]:
        return [t for t in self.terms if stage_id in t.stages]

    def by_family(self, family: str) -> List[Term]:
        return [t for t in self.terms if t.family == family]

    def search(self, text: str) -> List[Term]:
        q = text.lower()
        return [t for t in self.terms if q in t.term.lower() or q in t.definition.lower()]

    def to_markdown(self) -> str:
        out = ["# Glossary", "", "Generated from `ccw/data/glossary.json` by `ccw docs`. Edit the JSON, not this file.", "", self.note, ""]
        for fam, desc in self.families.items():
            out += [f"## {fam.capitalize()} terms", "", desc, ""]
            for t in self.by_family(fam):
                out += [t.to_markdown(), ""]
        return "\n".join(out)
