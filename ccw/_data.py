"""Access to the JSON data files shipped inside the package."""
import json
from importlib import resources


def load_json(name: str):
    """Load ccw/data/<name> as JSON."""
    return json.loads(resources.files("ccw").joinpath("data", name).read_text(encoding="utf-8"))


def read_text(*parts: str) -> str:
    return resources.files("ccw").joinpath("data", *parts).read_text(encoding="utf-8")
