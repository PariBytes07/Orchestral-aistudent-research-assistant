from dataclasses import dataclass, field
from typing import Any

from tools import (
    retrieve_relevant_passages,
    summarize_passages,
    build_final_report,
    simple_token_estimate,
    current_timestamp,
)


@dataclass
class AgentResult:
    agent_name: str
    input_text: str
    output_text: Any
    token_estimate: int
    timestamp: str = field(default_factory=current_timestamp)


class RetrievalAgent:
    def __init__(self, knowledge_base: list[str]):
        self.name = "RetrievalAgent"
        self.knowledge_base = knowledge_base

    def run(self, query: str) -> AgentResult:
        results = retrieve_relevant_passages(query, self.knowledge_base, top_k=3)
        output_text = "\n".join([r["passage"] for r in results]) if results else "No matches found."
        return AgentResult(
            agent_name=self.name,
            input_text=query,
            output_text=results,
            token_estimate=simple_token_estimate(query) + simple_token_estimate(output_text),
        )


class SummarizerAgent:
    def __init__(self):
        self.name = "SummarizerAgent"

    def run(self, retrieved_items: list[dict]) -> AgentResult:
        input_text = str(retrieved_items)
        summary = summarize_passages(retrieved_items)
        return AgentResult(
            agent_name=self.name,
            input_text=input_text,
            output_text=summary,
            token_estimate=simple_token_estimate(input_text) + simple_token_estimate(summary),
        )


class ReportAgent:
    def __init__(self):
        self.name = "ReportAgent"

    def run(self, query: str, summary_text: str) -> AgentResult:
        input_text = f"Query: {query}\nSummary: {summary_text}"
        final_report = build_final_report(query, summary_text)
        return AgentResult(
            agent_name=self.name,
            input_text=input_text,
            output_text=final_report,
            token_estimate=simple_token_estimate(input_text) + simple_token_estimate(final_report),
        )


class CoordinatorAgent:
    def __init__(self, retrieval_agent: RetrievalAgent, summarizer_agent: SummarizerAgent, report_agent: ReportAgent):
        self.name = "CoordinatorAgent"
        self.retrieval_agent = retrieval_agent
        self.summarizer_agent = summarizer_agent
        self.report_agent = report_agent

    def run(self, query: str) -> dict:
        retrieval_result = self.retrieval_agent.run(query)
        summarizer_result = self.summarizer_agent.run(retrieval_result.output_text)
        report_result = self.report_agent.run(query, summarizer_result.output_text)

        total_tokens = (
            retrieval_result.token_estimate
            + summarizer_result.token_estimate
            + report_result.token_estimate
        )

        return {
            "query": query,
            "steps": [
                {
                    "agent": retrieval_result.agent_name,
                    "input": retrieval_result.input_text,
                    "output": retrieval_result.output_text,
                    "token_estimate": retrieval_result.token_estimate,
                    "timestamp": retrieval_result.timestamp,
                },
                {
                    "agent": summarizer_result.agent_name,
                    "input": summarizer_result.input_text,
                    "output": summarizer_result.output_text,
                    "token_estimate": summarizer_result.token_estimate,
                    "timestamp": summarizer_result.timestamp,
                },
                {
                    "agent": report_result.agent_name,
                    "input": report_result.input_text,
                    "output": report_result.output_text,
                    "token_estimate": report_result.token_estimate,
                    "timestamp": report_result.timestamp,
                },
            ],
            "final_output": report_result.output_text,
            "total_token_estimate": total_tokens,
        }
