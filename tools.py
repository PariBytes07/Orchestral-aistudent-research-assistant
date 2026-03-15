import json
import re
from datetime import datetime


def simple_token_estimate(text: str) -> int:
    """
    Rough token estimate based on whitespace splitting.
    This is not exact, but is enough for a classroom demo.
    """
    if not text:
        return 0
    return len(text.split())


def load_knowledge_base(filepath: str) -> list[str]:
    """
    Load paragraphs from a text file and return them as a list.
    Blank lines separate entries.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read().strip()

    paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]
    return paragraphs


def normalize_text(text: str) -> list[str]:
    """
    Lowercase and split into keyword-like terms.
    """
    text = text.lower()
    words = re.findall(r"[a-zA-Z0-9\-]+", text)
    return words


def retrieve_relevant_passages(query: str, knowledge_base: list[str], top_k: int = 3) -> list[dict]:
    """
    Very simple keyword-overlap retrieval.
    Returns the top_k passages with overlap scores.
    """
    query_terms = set(normalize_text(query))
    scored = []

    for passage in knowledge_base:
        passage_terms = set(normalize_text(passage))
        overlap = len(query_terms.intersection(passage_terms))
        scored.append({
            "passage": passage,
            "score": overlap
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return [item for item in scored[:top_k] if item["score"] > 0]


def summarize_passages(passages: list[dict]) -> str:
    """
    Create a simple bullet-like summary from retrieved passages.
    """
    if not passages:
        return "No relevant passages were found."

    lines = []
    for idx, item in enumerate(passages, start=1):
        lines.append(f"{idx}. {item['passage']}")
    return "\n".join(lines)


def build_final_report(user_query: str, summary_text: str) -> str:
    """
    Turn the summary into a short final report.
    """
    report = f"""
Final Report
============

User Query:
{user_query}

Key Findings:
{summary_text}

Reflection:
This multi-agent workflow shows how an AI system can divide a larger task into smaller roles.
A retrieval agent finds relevant information, a summarizer agent condenses it, and a report
agent presents the result in a readable form. This makes the system more modular, easier to
debug, and easier to extend in future versions.
""".strip()

    return report


def save_run_log(filepath: str, log_data: dict) -> None:
    """
    Save the run log as JSON for reproducibility.
    """
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(log_data, f, indent=2)


def current_timestamp() -> str:
    return datetime.now().isoformat()
