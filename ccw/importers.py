"""Import the repository's existing boards as case files, so the SDK starts from sourced material."""
import runpy
from typing import Dict, List

from .casefile import Case, Cell, Row

_COLOUR_TO_STATUS = {"gray": "fact", "green": "held", "orange": "faded", "hollow": "unknown"}
_SECTIONS = {"BRAZIL": "Brazil", "INDIA": "India", "SAFRICA": "South Africa", "TIER": "Diplomatic tier"}


def load_diplomatic(path: str, as_of: str = "2026-12") -> List[Case]:
    """
    Read scripts/dip_content.py (this repository's own data file) and return one Case per section.
    Hollow cells in the last column are proposals; hollow cells elsewhere are unknowns.
    Sources are attached at case level from the matching REFS section.
    """
    ns = runpy.run_path(path)
    refs: Dict[str, List[str]] = {sec: [f"{label} <{url}>" for _lang, label, url in items] for sec, items in ns.get("REFS", [])}
    cases = []
    for var, name in _SECTIONS.items():
        rows = []
        for label, cells in ns[var]:
            converted = []
            for i, (colour, text) in enumerate(cells):
                status = _COLOUR_TO_STATUS.get(colour, "unknown")
                if colour == "hollow" and i == len(cells) - 1:
                    status = "proposal"
                converted.append(Cell(text=text.replace("**", ""), status=status))
            rows.append(Row(label, converted))
        cases.append(Case(id=name.lower().replace(" ", "-"), title=f"{name}: crisis windows by sector", jurisdiction=name,
                          template="diplomatic", rows=rows, profile="foreign_ministry", as_of=as_of,
                          sources=refs.get(name, []), notes="Imported from scripts/dip_content.py; sources are listed per country, not per cell."))
    return cases
