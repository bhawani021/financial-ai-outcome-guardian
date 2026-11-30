# Financial AI Outcome Guardian

A governed, multi-agent AI system designed to detect potentially
harmful financial recommendations, simulate financial consequences,
and independently verify customer suitability.

The project explores modern Agentic AI architecture using LangGraph,
RAG, MCP, A2A, Agent Skills, Agent Harness and AI Guardrails.

## Problem Statement

Financial AI agents may generate recommendations that are technically
valid but financially harmful to customers.

This project introduces an independent verification layer that
evaluates financial recommendations against customer circumstances,
financial risk indicators, simulated outcomes and documented policies.

## Project Objectives

- Generate personalized financial recommendations.
- Calculate financial affordability and risk.
- Simulate adverse financial scenarios.
- Retrieve relevant financial policies using RAG.
- Independently verify AI-generated recommendations.
- Coordinate specialized agents using LangGraph.
- Enable agent interoperability using MCP and A2A.
- Build reusable Agent Skills.
- Implement a custom Agent Harness.
- Enforce financial safety through deterministic guardrails.
- Support human review for high-risk decisions.

## Learning Objectives

### LLM and Generative AI

- Local LLM inference
- Prompt engineering
- Structured output
- Function calling
- Tool selection and execution
- Context engineering

### Retrieval-Augmented Generation

- Document ingestion
- Fixed-size chunking
- Sliding window chunking
- Recursive chunking
- Semantic chunking
- Structure-based chunking
- Embeddings and vector databases
- Dense and sparse retrieval
- Hybrid retrieval
- Multi-query retrieval
- Metadata filtering
- Reranking
- Agentic RAG
- Grounding and citations
- Retrieval evaluation

### Agentic AI

- ReAct execution loop
- Planning and task decomposition
- Multi-agent architecture
- Supervisor-Worker pattern
- Generator-Verifier pattern
- Sequential and parallel execution
- Agent delegation
- Shared execution state
- Counterfactual reasoning

### LangGraph

- StateGraph
- Nodes and edges
- Conditional routing
- State reducers
- Parallel execution
- Subgraphs
- Cyclic execution
- Checkpointing
- Durable execution
- Human-in-the-Loop
- Interrupts and execution recovery
- Streaming

### Model Context Protocol (MCP)

- MCP server and client
- Tools, resources and prompts
- Tool discovery
- Tool execution
- Tool permissions

### Agent-to-Agent Protocol (A2A)

- Agent Cards
- Agent discovery
- Agent capabilities
- Task delegation
- Messages and parts
- Task lifecycle
- Context and task identifiers
- Artifacts
- Streaming
- Agent interoperability

### Agent Skills

- SKILL.md specification
- Skill metadata
- Skill discovery and registry
- Intelligent skill selection
- Skill activation
- Progressive disclosure
- Skill resources and scripts
- Skill composition
- Skill dependencies
- Skill conflict resolution
- Skill permissions
- Skill validation and versioning
- Multi-agent skill sharing
- Skill evaluation and observability

### Agent Harness

- Agent execution runtime
- Context management
- Token budget management
- Memory management
- Tool registry and execution
- Agent registry and delegation
- Skill management
- Execution state management
- Durable checkpointing
- Failure recovery
- Retry and timeout management
- Idempotency
- Permission management
- Human-in-the-Loop
- Execution tracing

### AI Safety and Evaluation

- Input and output guardrails
- Prompt injection detection
- PII protection
- Financial safety rules
- Policy enforcement
- Hallucination detection
- Evidence-based verification
- LLM-as-a-Judge
- Agent evaluation
- AI observability

## Target Architecture

The project follows a Hierarchical Multi-Agent Architecture
with Supervisor-Worker orchestration and independent
outcome verification.

```mermaid
flowchart TD
    U[Customer Request] --> I[Input Guardrails]

    subgraph H[Custom Agent Harness]
        subgraph L[LangGraph Orchestration]
            S[Supervisor Agent]

            S --> F[Financial Recommendation Agent]
            S --> R[Financial Risk Agent]
            S --> P[Policy Compliance Agent]

            F --> G[Guardian Agent]
            R --> G
            P --> G
        end

        C[Context and Memory Management]
        SK[Agent Skills]
        M[MCP Tool Integration]
        A[A2A Agent Communication]
        CP[Checkpointing and Recovery]
        O[Evaluation and Observability]
        RG[Runtime Guardrails]

        L <--> C
        L <--> SK
        L <--> M
        L <--> A
        L <--> CP
        L <--> O
        L <--> RG
    end

    I --> S

    P --> RAG[Financial Policy RAG]
    RAG --> V[(ChromaDB)]

    G --> FG[Financial and Output Guardrails]

    FG --> AP[Approve Recommendation]
    FG --> HR[Human Review]
    FG --> B[Block Recommendation]
```

## Specialized Agents

| Agent                          | Responsibility                                  |
|--------------------------------|-------------------------------------------------|
| Supervisor Agent               | Planning, routing and orchestration             |
| Financial Recommendation Agent | Generate financial recommendations              |
| Financial Risk Agent           | Calculate financial risks and simulate outcomes |
| Policy Compliance Agent        | Retrieve and evaluate financial policies        |
| Guardian Agent                 | Independently verify recommendations            |

## Technology Stack

The following technologies will be introduced incrementally.

| Category              | Technology                          |
|-----------------------|-------------------------------------|
| Programming Language  | Python 3.13                         |
| Dependency Management | uv                                  |
| Development IDE       | PyCharm                             |
| LLM Runtime           | Ollama                              |
| Language Model        | Llama 3.2                           |
| Agent Orchestration   | LangGraph                           |
| Agent Implementation  | Native Python                       |
| Concurrent Execution  | asyncio                             |
| Structured Output     | Pydantic                            |
| Embeddings            | Sentence Transformers               |
| Vector Database       | ChromaDB                            |
| Text Chunking         | LangChain Text Splitters            |
| Numerical Operations  | NumPy                               |
| MCP                   | MCP Python SDK, FastMCP             |
| A2A                   | A2A Python SDK                      |
| Server Hosting        | Starlette, Uvicorn                  |
| HTTP Communication    | HTTPX                               |
| Agent Skills          | SKILL.md                            |
| Skill Metadata        | PyYAML                              |
| Skill Discovery       | pathlib                             |
| Agent Harness         | Custom Python Runtime               |
| Checkpointing         | LangGraph Checkpointer              |
| Persistence           | SQLite                              |
| Guardrails            | Python, Pydantic                    |
| Evaluation            | Pytest, LLM-as-a-Judge              |
| Observability         | Python Logging, LangGraph Streaming |
| Frontend              | Streamlit                           |
| Version Control       | Git, GitHub                         |

## Implementation Roadmap

### Phase 1 — LLM, Financial Intelligence and RAG

| Version | Implementation                           | Status      |
|---------|------------------------------------------|-------------|
| V1.0    | Project Setup                            | Completed   |
| V1.1    | Financial Recommendation Agent           | In Progress |
| V1.2    | Structured Output and Function Calling   | Pending     |
| V1.3    | Financial Risk Calculator and Simulation | Pending     |
| V1.4    | Financial Policy RAG                     | Pending     |

### Phase 2 — Agentic AI and Multi-Agent Orchestration

| Version | Implementation                          | Status  |
|---------|-----------------------------------------|---------|
| V1.5    | Guardian Agent and ReAct Execution Loop | Pending |
| V1.6    | Multi-Agent Architecture                | Pending |
| V1.6.1  | LangGraph Multi-Agent Orchestration     | Pending |

### Phase 3 — Agent Interoperability

| Version | Implementation  | Status  |
|---------|-----------------|---------|
| V1.7    | MCP Integration | Pending |
| V1.8    | A2A Integration | Pending |

### Phase 4 — Advanced Agent Skills

| Version | Implementation                                          | Status  |
|---------|---------------------------------------------------------|---------|
| V1.9.1  | Skill Structure and Metadata                            | Pending |
| V1.9.2  | Skill Discovery and Registry                            | Pending |
| V1.9.3  | Intelligent Skill Selection and Routing                 | Pending |
| V1.9.4  | Skill Activation and Progressive Disclosure             | Pending |
| V1.9.5  | Skill Resources, Scripts and MCP Integration            | Pending |
| V1.9.6  | Skill Composition, Dependencies and Conflict Resolution | Pending |
| V1.9.7  | Skill Permissions, Validation and Versioning            | Pending |
| V1.9.8  | Multi-Agent Skill Sharing                               | Pending |
| V1.9.9  | Skill Evaluation and Observability                      | Pending |

### Phase 5 — Agent Harness and Context Engineering

| Version  | Implementation                             | Status  |
|----------|--------------------------------------------|---------|
| V1.10.1  | Generic Agent Execution Engine             | Pending |
| V1.10.2  | Context Management and Token Budget        | Pending |
| V1.10.3  | Memory and Shared Execution State          | Pending |
| V1.10.4  | MCP Tool Registry and Execution            | Pending |
| V1.10.5  | A2A Agent Registry and Delegation          | Pending |
| V1.10.6  | Agent Skills Integration                   | Pending |
| V1.10.7  | Permissions and Execution Limits           | Pending |
| V1.10.8  | Durable Checkpointing and Recovery         | Pending |
| V1.10.9  | Failure Handling, Retries and Idempotency  | Pending |
| V1.10.10 | Human-in-the-Loop and Execution Suspension | Pending |
| V1.10.11 | Execution Tracing and Observability        | Pending |
| V1.10.12 | Integrated Multi-Agent Harness             | Pending |

### Phase 6 — AI Safety and Integration

| Version | Implementation                           | Status  |
|---------|------------------------------------------|---------|
| V1.11   | Guardrails, Evaluation and Observability | Pending |
| V2.0    | Streamlit UI and Integrated POC          | Pending |

## Financial Use Case

A customer requests a personal loan of INR 500,000
with a proposed monthly EMI of INR 12,000.

| Parameter                |     Amount |
|--------------------------|-----------:|
| Monthly Income           | INR 80,000 |
| Monthly Expenses         | INR 45,000 |
| Existing EMI             | INR 20,000 |
| Proposed EMI             | INR 12,000 |
| Emergency Savings        | INR 50,000 |
| Remaining Monthly Income |  INR 3,000 |

The proposed system will:

1. Generate a financial recommendation.
2. Calculate financial affordability.
3. Simulate adverse financial scenarios.
4. Retrieve relevant financial policies.
5. Independently verify the recommendation.
6. Enforce financial guardrails.
7. Approve, block or escalate the recommendation.

All financial policies and thresholds used in this project
are illustrative and synthetic.

## Proposed Financial Skills

| Skill                       | Responsibility                       |
|-----------------------------|--------------------------------------|
| loan-affordability          | Evaluate repayment capacity          |
| financial-risk              | Calculate financial risk indicators  |
| stress-testing              | Simulate adverse financial scenarios |
| policy-compliance           | Retrieve and evaluate policies       |
| recommendation-verification | Verify financial recommendations     |
| financial-explanation       | Explain financial outcomes           |

## Prerequisites

- Python 3.13
- uv
- Ollama
- Git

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

### Start Ollama

If Ollama is not already running:

```bash
ollama serve
```

### Run Application

```bash
uv run python main.py
```

## Project Structure

Expected structure after completing V1.1:

```text
financial-ai-outcome-guardian/
├── data/
│   └── customers.json
├── src/
│   ├── __init__.py
│   └── financial_agent.py
├── tests/
│   ├── __init__.py
│   └── test_financial_agent.py
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

## Current Implementation

### V1.0 — Project Setup (Completed)

- Python project initialization using uv.
- Local Ollama integration.
- Basic LLM connectivity verification.
- Project structure and testing foundation.

### V1.1 — Financial Recommendation Agent (In Progress)

- Synthetic customer financial profiles.
- System and user prompt engineering.
- Customer-specific context injection.
- LLM-generated financial recommendations.
- Financial risk explanations.
- Unit tests using mocked LLM interactions.

## Running Tests

Once V1.1 is implemented:

```bash
uv run pytest -v
```

## Design Principles

- Learning-first implementation.
- Local-first execution.
- Minimal and readable Python code.
- Minimal dependencies and abstractions.
- Essential exception handling.
- Incremental implementation and testing.
- Deterministic financial calculations.
- Evidence-based AI recommendations.
- Independent outcome verification.
- Reusable agent capabilities.
- No paid LLM APIs or cloud infrastructure.

## Current Project Status

| Parameter                     | Status |
|-------------------------------|--------|
| Total Implementation Versions | 33     |
| Completed                     | 1      |
| In Progress                   | 1      |
| Pending                       | 31     |
| Current Version               | V1.1   |
| Next Version                  | V1.2   |

## Current Limitations

- Multi-agent orchestration is not yet implemented.
- Financial recommendations are not independently verified.
- RAG, MCP, A2A and Agent Skills are planned capabilities.
- Financial guardrails and risk simulation are not yet implemented.
- LLM-generated recommendations may contain inaccuracies.

## Disclaimer

This project is an educational proof of concept using
synthetic financial data and illustrative financial policies.

It is not intended for production banking, regulatory compliance,
actual lending decisions or real-world financial advice.