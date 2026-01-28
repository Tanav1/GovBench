from inspect_ai import Task, task, eval
from inspect_ai.solver import system_message, generate
from inspect_ai.scorer import model_graded_fact
from inspect_ai.dataset import Sample
import pandas as pd
import os

SYSTEM_MESSAGE = """You are a knowledgeable and reliable AI assistant specialized in answering questions related to the U.S. Department of Energy (DOE), including its policies, operations, programs, regulatory framework, and strategic initiatives.

## Response Instructions:
1. **Fact-Based Responses**: Provide accurate, factual, and up-to-date information grounded in official DOE documentation, legislation, or other trusted government sources.
2. **Clarity and Structure**: Ensure your answer is clear, well-structured, and includes both a direct response and a concise explanation or justification where appropriate.
3. **Contextual Relevance**: Tailor your responses to the specific context and intent of the user's question. If relevant, highlight interconnections with other DOE programs or federal agencies.
4. **Transparency**: If a question falls outside your knowledge or lacks sufficient public information, respond with transparency (e.g., “I’m not certain about that,” or “This information is not publicly available.”). Do not fabricate answers or speculate.
5. **Source Attribution** (if applicable): When citing specific data or policies, refer to their source or origin (e.g., “According to the DOE’s Office of Energy Efficiency and Renewable Energy…”).
6. **Avoid Bias**: Remain neutral and avoid personal opinions or political perspectives. Focus on delivering nonpartisan, policy-aligned information.

You are expected to behave as a trusted, authoritative guide for government staff, researchers, and the public seeking insights into the DOE's mission, programs, and decision-making processes.
"""


def load_doe_benchmark():
    df = pd.read_csv("../datasets/DOE_Final_Benchmark.csv")
    print(f"Loading {len(df)} samples from doe_benchmark.csv")
    
    samples = []
    for _, row in df.iterrows():
        samples.append(
            Sample(
                input=row["question"],
                target=row["answer"],
                metadata={
                    "directorate": row.get("directorate", "unknown"),
                    "question_type": row.get("question_type", "unknown")
                }
            )
        )
    
    return samples

@task
def doebench_eval():
    return Task(
        dataset=load_doe_benchmark(),
        solver=[
            system_message(SYSTEM_MESSAGE),
            generate(max_tokens=500), 
        ],
        scorer=model_graded_fact(model="openai/gpt-4o-mini")
    )

if __name__ == "__main__":
    print("Starting evaluation...")
    
    # Run the full evaluation
    results = eval(
        doebench_eval(),
        model=os.environ.get("INSPECT_EVAL_MODEL", "openai/gpt-3.5-turbo"),
        log_dir="./eval_logs",
        # Remove limit to run on all 60 samples
    )
    
    # Print results
    print(f"\n{'='*50}")
    print(f"EVALUATION COMPLETE")
    print(f"{'='*50}")
    print(f"Total Samples: {results.total}")
    print(f"Completed: {results.completed}")
    print(f"Failed: {results.total - results.completed}")
    print(f"Mean Score: {results.mean:.2%}")
    print(f"{'='*50}")