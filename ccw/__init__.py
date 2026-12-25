"""
Convivial Crisis Windows SDK.

Turns the research in this repository into tools a ministry, a city or a course can run:
the Window 4 glossary as data, an eight-stage methodology adapted by profile, a pre-stack readiness
scorecard, Illich's convivial tests, case files with the evidence rule enforced, and a policy for
if, when and how to use agentic tools at each stage.
"""
__version__ = "0.1.0"

from .glossary import Glossary, Term  # noqa: E402
from .methodology import Methodology, Plan, get_profile, load_profiles  # noqa: E402
from .agentic import AgentTask, AgentDecision, assess  # noqa: E402
from .assessment import Readiness  # noqa: E402
from .casefile import Case, Cell, Row  # noqa: E402
from .illich import evaluate_ai, evaluate_balance  # noqa: E402
from .aiaudit import AIAudit  # noqa: E402

__all__ = ["Glossary", "Term", "Methodology", "Plan", "get_profile", "load_profiles", "AgentTask", "AgentDecision",
           "assess", "Readiness", "Case", "Cell", "Row", "evaluate_ai", "evaluate_balance", "AIAudit", "__version__"]
