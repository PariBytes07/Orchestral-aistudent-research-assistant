from pathlib import Path
from agents import RetrievalAgent, SummarizerAgent, ReportAgent, CoordinatorAgent
from tools import load_knowledge_base, save_run_log


def main():
    project_dir = Path(__file__).resolve().parent
    kb_path = project_dir / "sample_knowledge_base.txt"
    log_path = project_dir / "run_log.json"

    knowledge_base = load_knowledge_base(kb_path)

    retrieval_agent = RetrievalAgent(knowledge_base)
    summarizer_agent = SummarizerAgent()
    report_agent = ReportAgent()

    coordinator = CoordinatorAgent(
        retrieval_agent=retrieval_agent,
        summarizer_agent=summarizer_agent,
        report_agent=report_agent,
    )

    print("=== Orchestral AI Student Research Assistant ===")
    user_query = input("Enter your research question: ").strip()

    result = coordinator.run(user_query)

    print("\n--- FINAL OUTPUT ---\n")
    print(result["final_output"])

    save_run_log(log_path, result)

    print("\n--- RUN SUMMARY ---")
    print(f"Estimated total tokens: {result['total_token_estimate']}")
    print(f"Run log saved to: {log_path}")


if __name__ == "__main__":
    main()
