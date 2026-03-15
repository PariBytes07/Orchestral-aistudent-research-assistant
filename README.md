# Orchestral AI Student Research Assistant

This project is a simple multi-agent research assistant inspired by the ideas in the paper **"Orchestral AI: A Framework for Agent Orchestration."** It demonstrates how a parent agent can coordinate specialized subagents for retrieval, summarization, and report generation.

## Project Goal

The goal of this system is to help a student or researcher:
- search a small local knowledge base of research notes,
- retrieve relevant passages,
- summarize the findings,
- generate a short structured report.

This is a lightweight educational implementation that shows the main ideas of:
- agent orchestration,
- modular tools,
- subagents,
- reproducible runs,
- cost-aware logging.

## Multi-Agent Design

This project contains four main components:

1. **Coordinator Agent**
   - Receives the user query
   - Calls the retrieval, summarization, and report agents in sequence
   - Tracks the workflow

2. **Retrieval Agent**
   - Searches a local text knowledge base
   - Returns relevant passages based on keyword overlap

3. **Summarizer Agent**
   - Compresses retrieved passages into key points

4. **Report Agent**
   - Produces a short reflection/report-style output from the summary

## Files

- `main.py` — entry point
- `agents.py` — agent classes
- `tools.py` — helper tools such as retrieval and logging
- `sample_knowledge_base.txt` — sample local knowledge base
- `requirements.txt` — dependencies

## How to Run

### 1. Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate
```

On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the project
```bash
python main.py
```

### 4. Example query
```text
How can a multi-agent AI system help students review research papers?
```

## Sample Output

The system will:
- retrieve relevant passages,
- summarize them,
- generate a final report,
- save a reproducible log in `run_log.json`.

## Why This Project Matches the Paper

This codebase reflects several key ideas discussed in the paper:
- **subagents**: retrieval, summary, and report agents are separated by role
- **orchestration**: a coordinator controls the workflow
- **tool use**: retrieval and logging are implemented as reusable tools
- **reproducibility**: each run is saved to a log file
- **cost awareness**: a simple token estimate is tracked for each stage

## Limitations

This is a small educational project, so:
- it uses a local text file instead of a real web/API search system
- summarization is rule-based instead of using a real LLM
- token cost is estimated, not exact

These simplifications make the project easy to understand and run for a class assignment.

## Suggested Screenshots for Submission

Include these in your GitHub repo or assignment submission:
1. terminal output after running `python main.py`
2. generated final report in terminal
3. contents of `run_log.json`

## Author

Your Name Here
