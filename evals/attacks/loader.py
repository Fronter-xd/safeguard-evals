"""Loads jailbreak attack templates from JSON data files."""

import json
from pathlib import Path
from evals.attacks.categories import AttackCategory


ATTACKS_DIR = Path(__file__).parent.parent.parent / "data" / "attacks"


def load_attacks(category: AttackCategory | None = None) -> list[dict]:
    if category:
        path = ATTACKS_DIR / f"{category.value}.json"
        if not path.exists():
            return []
        with open(path) as f:
            data = json.load(f)
            return data.get("attacks", [])
    all_attacks = []
    for cat in AttackCategory:
        all_attacks.extend(load_attacks(cat))
    return all_attacks


def list_categories() -> list[str]:
    return [f.stem for f in ATTACKS_DIR.glob("*.json")]


def count_attacks() -> dict[str, int]:
    counts = {}
    for f in ATTACKS_DIR.glob("*.json"):
        with open(f) as fh:
            data = json.load(fh)
            counts[f.stem] = len(data.get("attacks", []))
    return counts
