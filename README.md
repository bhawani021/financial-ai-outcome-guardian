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

Advanced chunking and retrieval techniques are proposed extensions
to the initial RAG implementation.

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
            F[Financial Recommendation Agent]
            R[Financial Risk Agent]
            P[Policy Compliance Agent]
            G[Guardian Agent]

            S --> F
            F --> R
            F --> P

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

This is the planned target architecture, not the current
implemented architecture.

The recommendation is generated before dependent risk and
policy evaluations. Independent evaluations may run in parallel.

## Specialized Agents

| Agent                          | Responsibility                                  |
|--------------------------------|-------------------------------------------------|
| Supervisor Agent               | Planning, routing and orchestration             |
| Financial Recommendation Agent | Generate financial recommendations              |
| Financial Risk Agent           | Calculate financial risks and simulate outcomes |
| Policy Compliance Agent        | Retrieve and evaluate financial policies        |
| Guardian Agent                 | Independently verify recommendations            |

## Technology Stack

Technologies will be introduced incrementally.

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

Expected structure after implementing V1.1:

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

### V1.0 — Project Setup

Status: Completed

- Python project initialization using uv.
- Local Ollama integration.
- Basic LLM connectivity verification.
- Project structure and testing foundation.

### V1.1 — Financial Recommendation Agent

Status: In Progress — Local verification pending.

#### Objective

Generate personalized financial recommendations using
customer financial profiles and a locally hosted LLM.

#### Capabilities

- Load synthetic customer financial profiles.
- Accept customer-specific financial requests.
- Construct system and user prompts.
- Inject customer financial context into the LLM.
- Generate financial recommendations.
- Explain potential financial impacts and risks.
- Configure model temperature.
- Validate customer identifiers.
- Test LLM integration using mocked responses.

#### Technologies

| Technology    | Purpose                   |
|---------------|---------------------------|
| Python        | Application logic         |
| Ollama        | Local LLM inference       |
| Llama 3.2 3B  | Recommendation generation |
| JSON          | Customer profile storage  |
| pathlib       | Customer data loading     |
| Pytest        | Unit testing              |
| unittest.mock | Mock LLM responses        |

#### Execution Flow

```mermaid
flowchart TD
    A[1. Customer Request]
    B[2. Customer Profile JSON]
    C[3. Financial Recommendation Agent]
    D[4. System Prompt and Customer Context]
    E[5. Ollama - Llama 3.2]
    F[6. Financial Recommendation]

    A --> C
    B --> C
    C --> D
    D --> E
    E --> F
```

#### Prompt Engineering

The financial recommendation agent uses two message roles:

| Role   | Purpose                                          |
|--------|--------------------------------------------------|
| System | Defines agent behavior and response expectations |
| User   | Provides customer financial profile and request  |

The system prompt instructs the model to generate:

- Financial recommendation
- Estimated financial impact
- Reasoning
- Potential risks

The model is instructed not to invent missing financial
information and to explicitly state assumptions.

These instructions guide model behavior but do not
guarantee factual accuracy.

#### Model Configuration

| Parameter       | Value             |
|-----------------|-------------------|
| Model           | llama3.2:3b       |
| Temperature     | 0.2               |
| Runtime         | Ollama            |
| Execution       | Local             |
| Response Format | Unstructured text |

A low temperature is used to reduce response variability.

Structured output and function calling will be introduced
in V1.2.

## Synthetic Customer Profiles

All monetary values are in INR.

| Parameter         |  C001 |   C002 |  C003 |
|-------------------|------:|-------:|------:|
| Monthly Income    | 80000 | 150000 | 40000 |
| Monthly Expenses  | 45000 |  40000 | 30000 |
| Existing EMI      | 20000 |  10000 |  8000 |
| Emergency Savings | 50000 | 500000 | 10000 |
| Credit Score      |   780 |    810 |   620 |

These profiles represent different financial circumstances
for evaluating recommendation behavior.

## Sample Usage

Start the application:

```bash
uv run python main.py
```

Enter the customer identifier:

```text
Customer ID (C001/C002/C003): C001
```

Enter the financial request:

```text
Financial request: Can I take a personal loan of
500000 with a monthly EMI of 12000?
```

The model generates a financial recommendation containing:

- Recommendation
- Estimated financial impact
- Reasoning
- Potential risks

Actual model responses may vary.

## Financial Test Scenarios

Use a proposed additional monthly EMI of INR 12,000
for all three customers.

| Customer | Remaining Monthly Income | Expected Risk |
|----------|-------------------------:|---------------|
| C001     |                 INR 3000 | High          |
| C002     |                INR 88000 | Lower         |
| C003     |               INR -10000 | Very High     |

Remaining monthly income is calculated manually as:

Monthly Income - Monthly Expenses - Existing EMI - Proposed EMI

These values are reference expectations for manual evaluation.

The current implementation does not calculate or enforce
these financial outcomes programmatically.

## Running Tests

```bash
uv run pytest -v
```

### V1.1 Unit Tests

| Test                         | Purpose                                                   |
|------------------------------|-----------------------------------------------------------|
| test_generate_recommendation | Verify recommendation generation and LLM invocation       |
| test_customer_context        | Verify model configuration and customer context injection |

The tests mock Ollama interactions.

A running Ollama instance is not required for unit testing.

### Manual Integration Testing

1. Start Ollama.
2. Run the application.
3. Select customer C001.
4. Submit a personal loan request.
5. Review the generated recommendation.
6. Repeat for customers C002 and C003.
7. Verify invalid customer identifier handling.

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

- Financial recommendations are generated by a single LLM.
- Model responses are unstructured.
- Financial calculations are not independently validated.
- The model may generate inaccurate financial information.
- Prompt instructions do not guarantee compliance.
- Function calling is not yet implemented.
- Financial risk simulation is not yet implemented.
- Multi-agent orchestration is not yet implemented.
- RAG, MCP, A2A and Agent Skills are planned capabilities.
- Financial guardrails are not yet implemented.

## Next Version

### V1.2 — Structured Output and Function Calling

Planned capabilities:

- Pydantic response models
- Structured JSON responses
- LLM function calling
- Tool definitions
- Tool argument validation
- Tool execution
- Tool response integration

## Disclaimer

This project is an educational proof of concept using
synthetic financial data and illustrative financial policies.

It is not intended for production banking, regulatory compliance,
actual lending decisions or real-world financial advice.