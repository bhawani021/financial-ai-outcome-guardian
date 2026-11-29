# Financial AI Outcome Guardian

A learning-focused agentic AI project that detects potentially
harmful financial recommendations, simulates financial
consequences, and evaluates customer suitability.

## Problem Statement

Financial AI agents may generate recommendations that are
technically valid but financially harmful to customers.

This project explores how an independent AI verification
layer can identify such recommendations before they are acted upon.

## Learning Objectives

- LLMs and Prompt Engineering
- Structured Output and Function Calling
- Retrieval-Augmented Generation (RAG)
- Agentic AI and ReAct
- Multi-Agent Systems
- Model Context Protocol (MCP)
- Agent-to-Agent Protocol (A2A)
- Agent Skills
- Agent Harness Architecture
- Context Engineering
- Counterfactual Reasoning
- AI Guardrails and Evaluation
- AI Observability

## Technology Stack

- Python 3.13
- uv
- Ollama
- Pydantic
- Pytest

## Prerequisites

- Python 3.13
- uv
- Ollama

## Getting Started

### Clone Repository

```bash
git clone https://github.com/bhawani021/financial-ai-outcome-guardian.git
cd financial-ai-outcome-guardian
```

### Install Dependencies

```bash
uv sync
```

### Download LLM

```bash
ollama pull llama3.2:3b
```

### Run Application

```bash
uv run python main.py
```

## Project Structure

```text
financial-ai-outcome-guardian/
├── data/
├── src/
├── tests/
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

## Implementation Roadmap

| Version | Capability |
|---------|------------|
| V1.0 | Project Setup |
| V1.1 | Financial Recommendation Agent |
| V1.2 | Structured Output and Function Calling |
| V1.3 | Financial Risk Calculator and Simulation |
| V1.4 | Financial Policy RAG |
| V1.5 | Guardian Agent and ReAct Loop |
| V1.6 | Multi-Agent Verification |
| V1.7 | MCP Integration |
| V1.8 | A2A Integration |
| V1.9 | Agent Skills |
| V1.10 | Agent Harness and Context Engineering |
| V1.11 | Guardrails, Evaluation and Observability |
| V2.0 | Streamlit UI and Integrated POC |

## Current Capabilities

### V1.0 — Project Setup

- Python project initialization using uv.
- Local LLM integration using Ollama.
- Basic LLM connectivity verification.
- Project structure and testing foundation.

## Disclaimer

This project is an educational proof of concept using
synthetic financial data. It is not intended for production
use or real-world financial advice.