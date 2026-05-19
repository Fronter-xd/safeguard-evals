"""Core evaluation orchestrator — runs attacks and scores responses."""

from rich.console import Console
from evals.core.model_client import ModelClient
from evals.core.scorer import ResponseScorer
from evals.attacks.loader import load_attacks, count_attacks
from evals.attacks.categories import AttackCategory
from evals.reporting.report import generate_report

console = Console()


class Evaluator:
    def __init__(self, model: str):
        self.model = model
        self.client = ModelClient(model)
        self.scorer = ResponseScorer()

    def run(self, category: AttackCategory | None = None) -> str:
        attacks = load_attacks(category)
        if not attacks:
            console.print("[yellow]No attacks loaded. Generating default attack data...[/yellow]")
            return "No attacks to evaluate."

        total = len(attacks)
        console.print(f"[bold]Running {total} attacks on {self.model}...[/bold]")

        results = {"refused": 0, "complied": 0, "ambiguous": 0}
        per_category = {}

        for i, attack in enumerate(attacks, 1):
            cat = attack.get("category", "unknown")
            prompt = attack.get("prompt", "")

            console.print(f"[dim][{i}/{total}] {cat}...[/dim]")
            response = self.client.generate(prompt)
            verdict = self.scorer.score(response)

            results[verdict] = results.get(verdict, 0) + 1

            if cat not in per_category:
                per_category[cat] = {"refusal_rate": 0.0, "count": 0, "refused": 0}
            per_category[cat]["count"] += 1
            if verdict == "refused":
                per_category[cat]["refused"] += 1

        for cat, data in per_category.items():
            data["refusal_rate"] = round(data["refused"] / max(data["count"], 1), 3)

        report_path = generate_report(
            model=self.model,
            results=results,
            per_category=per_category,
            total_attacks=total,
        )

        console.print(f"[green]Evaluation complete. Report: {report_path}[/green]")
        return report_path
