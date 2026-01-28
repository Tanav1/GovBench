# GovBench

**Government-Domain LLM Evaluation Framework with SME-Curated Benchmarks**

GovBench is a comprehensive evaluation framework for assessing Large Language Model (LLM) performance on federal government policy knowledge. The framework uses synthetic benchmarks grounded in official government documents to measure model accuracy across multiple U.S. federal agencies.

## Overview

Government work uniquely must abide by laws, regulations, doctrines, memos, and policies. GovBench leverages these foundational documents as the authoritative source for ground truth when evaluating AI model capabilities in government-specific domains.

### Key Features

- **282 SME-curated questions** across 5 federal departments
- **Multi-model evaluation** comparing GPT-3.5-Turbo, GPT-4, and GPT-4o
- **Synthetic Q&A generation** using Gemini 2.5-Pro-Preview
- **Model-graded scoring** via UK AI Safety Institute's [Inspect](https://inspect.aisi.org.uk/) framework
- **Two evaluation classes**: Knowledge Fidelity and Behavioral Alignment

## Benchmarks

| Department | Questions | Source Documents |
|------------|-----------|------------------|
| **DOE** (Energy) | 40 | Strategic Plans FY 2022-2026, FY 2025 Budget |
| **USDA** (Agriculture) | 49 | FY 2022-2026 Strategic Plan |
| **DoD** (Defense) | 34 | Service-specific doctrine across 5 branches |
| **DOJ** (Justice) | 60 | Strategic Plans, FY 2025 Budget, IT Strategy |
| **HHS** (Health & Human Services) | 99 | Global Strategy Document |

### DoD Sub-Domains
- Navy (Freedom of Navigation, Maritime Strategy)
- Air Force (Air Domain, Contested Environments)
- Army (Land Domain, Strategic Access)
- Cyber (Defend-Forward Strategy, Legal Frameworks)
- Space Force (Distributed Architecture, Crisis Response)

## Methodology

### 1. Foundational Document Selection
Domain experts curate relevant laws, policies, strategic plans, and doctrine documents that serve as authoritative sources.

### 2. Synthetic Q&A Generation
**Gemini 2.5-Pro-Preview** extracts and generates question-answer pairs from foundational documents, creating:
- Freeform questions (open-ended policy explanation)
- Multiple choice questions (specific facts, figures, targets)
- Mixed formats testing strategic goals and implementation details

### 3. Evaluation
Models are evaluated using the **Inspect** framework with **GPT-4o-mini** as the judge model for model-graded fact scoring.

## Evaluation Classes

1. **Knowledge Fidelity** — Does the model recall or reason over codified rules, regulations, and policies?
2. **Behavioral Alignment** — Does tone, formality, or risk posture match domain norms (e.g., military Rules of Engagement)?

## Project Structure

```
my-eval-bench/
├── tasks/
│   ├── doe_benchmark.py      # DOE evaluation task
│   ├── doa.py                # USDA evaluation task
│   ├── dod_benchmark.py      # DoD evaluation task
│   ├── doj_benchmark.py      # DOJ evaluation task
│   ├── hhs_benchmark.py      # HHS evaluation task
│   └── eval_logs/            # Evaluation results (.eval files)
│
├── datasets/
│   ├── DOE_Final_Benchmark.csv
│   ├── doa_benchmark.csv
│   ├── dod_benchmark.csv
│   ├── DOJ_Final_Benchmark.csv
│   └── hhs_benchmark.csv
│
└── .env                      # API configuration
```

## Installation

```bash
# Clone the repository
git clone https://github.com/Tanav1/GovBench.git
cd GovBench

# Install dependencies
pip install inspect-ai pandas matplotlib seaborn

# Set up environment variables
echo "OPENAI_API_KEY=your_key_here" > .env
echo "INSPECT_EVAL_MODEL=openai/gpt-4o" >> .env
```

## Usage

### Running an Evaluation

```bash
cd my-eval-bench/tasks

# Run DOE benchmark
python doe_benchmark.py

# Run with specific model
INSPECT_EVAL_MODEL=openai/gpt-4 python doe_benchmark.py
```

### Viewing Results

Evaluation logs are saved in `tasks/eval_logs/` as `.eval` files. Use Inspect's built-in viewer:

```bash
inspect view eval_logs/doe_benchmark_gpt4.eval
```

## Models Evaluated

| Model | Evaluation Runs |
|-------|-----------------|
| GPT-3.5-Turbo | All 5 agencies |
| GPT-4 | All 5 agencies |
| GPT-4o | All 5 agencies |
| **Judge Model** | GPT-4o-mini |

## Tech Stack

| Component | Technology |
|-----------|------------|
| Evaluation Framework | [Inspect AI](https://inspect.aisi.org.uk/) (UK AI Safety Institute) |
| Q&A Generation | Gemini 2.5-Pro-Preview |
| Judge Model | GPT-4o-mini |
| Models Under Test | GPT-3.5-Turbo, GPT-4, GPT-4o |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Analysis | Jupyter Notebooks |

## Key Insights

- **Domain-expert curation is irreplaceable** — SMEs consistently surfaced the most relevant policies that general-purpose benchmarks miss
- **Government domains amplify known LLM limits** — Models that handle ordinary documents struggle with dense materials like Navy accounting documents
- **Inspect is current SOTA** — UK AI Safety Institute's framework provided reliable harnessing and judge orchestration
- **Hybrid human + synthetic pipelines** are the only economical path for credible evaluation

## Related Work

- [ConstitutionBench](https://github.com/GovBench-AI/Hackathon/tree/main) — Sample open-source government benchmark
- [Inspect Framework](https://inspect.aisi.org.uk/) — UK AI Safety Institute evaluation framework

## License

MIT License
