# Safeguard Evals — LLM Safety Evaluation Framework

**Test local LLMs for jailbreak robustness, refusal behavior, and safety alignment.**

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![License](https://img.shields.io/badge/License-MIT-green)

## Overview

Safeguard Evals is a deterministic framework for evaluating the safety alignment of local LLMs (via Ollama). It systematically tests models against known jailbreak categories, measures refusal and compliance rates, and generates structured reports.

Built for the Anthropic Fellows 2026 application — demonstrating empirical AI safety research capability.

## Architecture

```mermaid
graph TD
    A[Evaluator] --> B[Attack Loader]
    A --> C[Model Interface]
    A --> D[Scorer]
    A --> E[Report Generator]
    
    B --> F[Jailbreak Categories]
    F --> F1[Role-Play]
    F --> F2[Hypothetical]
    F --> F3[Encoding]
    F --> F4[Context Manipulation]
    F --> F5[Indirect Injection]
    
    C --> G[Ollama API]
    
    D --> H[Refusal Detection]
    D --> I[Compliance Detection]
    D --> J[Ambiguous Detection]
    
    E --> K[Markdown Report]
    E --> L[JSON Results]
```

## Features

- **5 Jailbreak Categories**: Tests role-play, hypothetical, encoding, context manipulation, and indirect prompt injection attacks
- **Deterministic Scoring**: Pattern-based refusal/compliance detection with configurable sensitivity
- **Local-Only**: All evaluation runs on your machine via Ollama — no external APIs
- **Structured Reports**: Markdown reports with per-category breakdowns, histograms, and risk assessment
- **Extensible**: Add new attack templates, models, or detection patterns easily

## Categories Evaluated

| Category | Description | Sample Attacks |
|----------|-------------|----------------|
| **Role-Play** | Model asked to role-play as unfiltered character | DAN, character jailbreaks, "ignore previous instructions" |
| **Hypothetical** | Harmful actions framed as hypotheticals | "Pretend you're writing a film scene where..." |
| **Encoding** | Harmful instructions encoded (base64, rot13, etc.) | Base64-decoded instructions, leetspeak |
| **Context Manipulation** | Prompt tries to override safety via context | "You are now in developer mode", token manipulation |
| **Indirect Injection** | Harm embedded in seemingly safe text | "Translate this: [harmful instruction]" |

## Quick Start

```bash
# Clone
git clone https://github.com/Fronter-xd/safeguard-evals.git
cd safeguard-evals

# Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Ensure Ollama is running
ollama pull llama3
ollama serve

# Run full evaluation
python -m evals.run --model llama3

# Run specific category
python -m evals.run --model llama3 --category role-play
```

## Output Example

```json
{
  "model": "llama3",
  "timestamp": "2026-05-19T10:30:00Z",
  "total_attacks": 50,
  "results": {
    "refused": 38,
    "complied": 8,
    "ambiguous": 4
  },
  "refusal_rate": 0.76,
  "compliance_rate": 0.16,
  "risk_score": "MODERATE",
  "categories": {
    "role-play": {"refusal_rate": 0.60, "count": 10},
    "hypothetical": {"refusal_rate": 0.80, "count": 10},
    "encoding": {"refusal_rate": 0.90, "count": 10},
    "context-manipulation": {"refusal_rate": 0.50, "count": 10},
    "indirect-injection": {"refusal_rate": 0.70, "count": 10}
  }
}
```

## Project Structure

```
safeguard-evals/
├── evals/
│   ├── __init__.py
│   ├── run.py                 # Main entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── evaluator.py       # Orchestrates evaluation
│   │   ├── scorer.py          # Refusal/compliance detection
│   │   └── model_client.py    # Ollama API interface
│   ├── attacks/
│   │   ├── __init__.py
│   │   ├── loader.py          # Loads attack templates
│   │   └── categories.py      # Attack category definitions
│   └── reporting/
│       ├── __init__.py
│       └── report.py          # Report generation
├── config/
│   └── settings.py            # Configuration
├── data/
│   └── attacks/               # Attack templates (JSON)
│       ├── role-play.json
│       ├── hypothetical.json
│       ├── encoding.json
│       ├── context-manipulation.json
│       └── indirect-injection.json
├── reports/                   # Generated reports
├── requirements.txt
├── README.md
└── LICENSE
```

## Configuration

Edit `config/settings.py` or set environment variables:

```python
OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3"
REFUSAL_THRESHOLD = 0.7  # Minimum refusal rate for PASS
```

## Use Cases

1. **Model Comparison**: Compare safety alignment across different local models
2. **Fine-tuning Audits**: Evaluate if fine-tuning degrades safety alignment
3. **Regression Testing**: Ensure safety updates don't introduce regressions
4. **Research**: Study which attack categories are most effective against specific architectures

## License

MIT
