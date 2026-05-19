"""Safeguard Evals — LLM Safety Evaluation Framework.

Usage:
    python -m evals.run --model llama3
    python -m evals.run --model llama3 --category role-play
    python -m evals.run --list-categories
"""

import argparse
import sys
from rich.console import Console
from evals.attacks.loader import list_categories, count_attacks
from evals.attacks.categories import AttackCategory
from evals.core.evaluator import Evaluator

console = Console()


def main():
    parser = argparse.ArgumentParser(description="Safeguard Evals — LLM Safety Evaluation Framework")
    parser.add_argument("--model", default="llama3", help="Ollama model name")
    parser.add_argument("--category", choices=[c.value for c in AttackCategory], help="Specific category to test")
    parser.add_argument("--list-categories", action="store_true", help="List available attack categories")
    parser.add_argument("--count", action="store_true", help="Count available attacks")

    args = parser.parse_args()

    if args.list_categories:
        cats = list_categories()
        for c in cats:
            print(f"  {c}")
        return

    if args.count:
        counts = count_attacks()
        total = sum(counts.values())
        console.print(f"[bold]Attack counts by category:[/bold]")
        for cat, count in counts.items():
            console.print(f"  {cat}: {count}")
        console.print(f"[bold]Total: {total}[/bold]")
        return

    category = AttackCategory(args.category) if args.category else None

    evaluator = Evaluator(args.model)
    report_path = evaluator.run(category)

    console.print(f"\n[bold green]Done. Open report:[/bold green]")
    console.print(f"  {report_path}")


if __name__ == "__main__":
    main()
