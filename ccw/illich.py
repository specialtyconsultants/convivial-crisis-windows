"""
Illich's tests, as used in this repository's CLAUDE.md.

- The eight requirements for an AI or digital deployment to count as convivial (CLAUDE.md §2).
- The multiple balance: six ways a tool or institution crosses the second watershed (Tools for Conviviality, ch. III).
"""
from dataclasses import dataclass, field
from typing import Dict, List

EIGHT_REQUIREMENTS = [
    ("anyone-can-use", "Anyone can use it", "Does it run on affordable hardware, work offline, and need no account or subscription?"),
    ("user-sets-purpose", "The user sets the purpose", "Is it free of engagement, upsell or state goals, and can the user stop at any time?"),
    ("stays-optional", "It stays optional", "Can the task still be done without it?"),
    ("human-path", "A human path stays open (non-negotiable)", "Is every right, benefit, appeal or medical decision reachable without it?"),
    ("builds-competence", "It builds competence", "Does it leave people more capable, rather than training them to phrase things for the machine?"),
    ("held-in-common", "It is held in common", "Are weights, data and code open, or is governance member-held or public, with no single firm or state in control?"),
    ("inspectable", "It can be inspected", "Are training data and code open to audit?"),
    ("amplifies-no-one", "It amplifies no one by default", "Is the operator unable to decide whose voice is heard?"),
]

MULTIPLE_BALANCE = [
    ("biological-degradation", "Biological degradation", "Does it overuse energy, water or other resources?"),
    ("radical-monopoly", "Radical monopoly", "Does it make people dependent on one industrial mode of meeting the need?"),
    ("overprogramming", "Overprogramming", "Are people trained to fit the tool instead of using their own competence?"),
    ("polarization", "Polarization", "Does power over the tool concentrate in a few hands?"),
    ("obsolescence", "Obsolescence", "Does it force replacement of tools and know-how?"),
    ("frustration", "Frustration", "Are several of the above happening at once?"),
]


@dataclass
class TestResult:
    verdict: str
    failures: List[str] = field(default_factory=list)
    unanswered: List[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        out = [f"**Verdict:** {self.verdict}"]
        if self.failures:
            out += ["", "Fails:"] + [f"- {f}" for f in self.failures]
        if self.unanswered:
            out += ["", "Not yet answered:"] + [f"- {u}" for u in self.unanswered]
        return "\n".join(out)


def evaluate_ai(answers: Dict[str, bool]) -> TestResult:
    """answers: requirement id -> True if the requirement holds. A deployment failing any one is manipulative."""
    failures = [label for rid, label, _ in EIGHT_REQUIREMENTS if answers.get(rid) is False]
    missing = [label for rid, label, _ in EIGHT_REQUIREMENTS if rid not in answers]
    if failures:
        verdict = "Manipulative tool, however useful: fails " + "; ".join(failures)
    elif missing:
        verdict = "Not yet determined"
    else:
        verdict = "Convivial on all eight requirements"
    return TestResult(verdict, failures, missing)


def evaluate_balance(answers: Dict[str, bool]) -> TestResult:
    """answers: dimension id -> True if the problem IS present. Any present dimension means past the second watershed on that axis."""
    present = [label for did, label, _ in MULTIPLE_BALANCE if answers.get(did) is True]
    missing = [label for did, label, _ in MULTIPLE_BALANCE if did not in answers]
    if len(present) >= 2 and "Frustration" not in present:
        present.append("Frustration (several dimensions at once)")
    if present:
        verdict = "Past the second watershed on: " + "; ".join(present)
    elif missing:
        verdict = "Not yet determined"
    else:
        verdict = "Within balance on all six dimensions"
    return TestResult(verdict, present, missing)
