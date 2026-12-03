# Financial AI Outcome Guardian

An agentic AI platform that detects potentially harmful
financial recommendations, simulates financial consequences,
and independently verifies customer suitability using RAG,
multi-agent systems, MCP, A2A, Agent Skills and guardrails.

## Problem Statement

Financial AI applications can generate recommendations that
appear reasonable but may negatively impact customers.

An AI-generated loan recommendation may:

- Create financial stress.
- Reduce disposable income.
- Increase debt obligations.
- Violate financial policies.
- Ignore emergency savings requirements.
- Fail to account for adverse financial scenarios.

This project introduces an independent verification layer
between AI-generated recommendations and customer-facing
financial decisions.

## Objectives

- Generate financial recommendations using LLMs.
- Execute deterministic financial calculations.
- Simulate adverse financial scenarios.
- Retrieve relevant financial policies using RAG.
- Independently verify financial recommendations.
- Implement iterative agent execution.
- Introduce multi-agent collaboration.
- Integrate MCP and A2A protocols.
- Build reusable Agent Skills.
- Develop a custom Agent Harness.
- Enforce financial and AI safety guardrails.
- Provide human review for high-risk recommendations.

## AI Learning Objectives

- Large Language Models
- Prompt Engineering
- Structured Output
- Function Calling
- Retrieval-Augmented Generation
- Embeddings and Vector Databases
- Advanced Retrieval Techniques
- ReAct Execution Loop
- Generator-Verifier Architecture
- Multi-Agent Systems
- LangGraph Orchestration
- Model Context Protocol
- Agent-to-Agent Protocol
- Agent Skills
- Context Engineering
- Agent Memory
- Agent Harness
- Durable Execution
- Human-in-the-Loop
- AI Security and Guardrails
- AI Evaluation and Observability

## Target Architecture

```mermaid
flowchart TD
    U[Customer Request] --> IG[Input Guardrails]

    subgraph H[Custom Agent Harness]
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

        C[Context and Memory]
        SK[Agent Skills]
        M[MCP Tool Registry]
        A[A2A Agent Registry]
        CP[Checkpointing]
        O[Observability]
        RG[Runtime Guardrails]
    end

    IG --> S
    P --> RAG[Financial Policy RAG]
    RAG --> DB[(ChromaDB)]

    G --> OG[Financial and Output Guardrails]
    OG --> AP[Approve]
    OG --> HR[Human Review]
    OG --> BL[Block]
```

The architecture represents the final target state.

## Current Architecture - V1.5

```mermaid
flowchart TD
    U[Customer Request] --> F[Financial Recommendation Agent]

    F --> FT[Financial Tools]
    FT --> F

    F --> RAG[Policy RAG]
    RAG --> DB[(ChromaDB)]
    DB --> RAG
    RAG --> F

    F --> G[Guardian Agent]

    subgraph REACT[ReAct Execution Loop]
        A[Select Action]
        T[Execute Tool]
        O[Observe Result]
        S[Update State]
        E{Verification Complete?}

        A --> T
        T --> O
        O --> S
        S --> E
        E -->|No| A
    end

    G --> A
    E -->|Yes or Execution Limit| D[Deterministic Guardrails]

    D --> AP[Approve]
    D --> HR[Human Review]
    D --> BL[Block]
```

## Specialized Agents

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Planning and orchestration |
| Financial Recommendation Agent | Generate recommendations |
| Financial Risk Agent | Calculate financial risk |
| Policy Compliance Agent | Retrieve and assess policies |
| Guardian Agent | Independent outcome verification |

The Supervisor, Financial Risk and Policy Compliance
agents will become separate agents in V1.6.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.13.3 |
| Package Management | uv |
| LLM Runtime | Ollama |
| LLM | Llama 3.2 3B |
| Structured Output | Pydantic |
| Function Calling | Ollama |
| Embedding Model | all-MiniLM-L6-v2 |
| Embedding Library | Sentence Transformers |
| Document Chunking | LangChain Text Splitters |
| Vector Database | ChromaDB |
| Sparse Retrieval | rank-bm25 |
| Agent Execution | Native Python |
| Advanced Orchestration | LangGraph - Planned |
| Tool Protocol | MCP - Planned |
| Agent Protocol | A2A - Planned |
| Testing | Pytest |
| User Interface | Streamlit - Planned |

## Project Roadmap

### Phase 1 - LLM and Financial Intelligence

| Version | Milestone | Status |
|---|---|---|
| V1.0 | Project Setup | Completed |
| V1.1 | Financial Recommendation Agent | Completed |
| V1.2 | Structured Output and Function Calling | Completed |
| V1.3 | Financial Risk Calculator and Simulation | Completed |
| V1.4 | Financial Policy RAG | Completed |

### Phase 2 - Agentic AI and Multi-Agent Orchestration

| Version | Milestone | Status |
|---|---|---|
| V1.5 | Guardian Agent and ReAct Loop | In Progress |
| V1.6 | Multi-Agent Architecture | Pending |
| V1.6.1 | LangGraph Orchestration | Pending |

### Phase 3 - Agent Interoperability

| Version | Milestone | Status |
|---|---|---|
| V1.7 | MCP Integration | Pending |
| V1.8 | A2A Integration | Pending |

### Phase 4 - Advanced Agent Skills

| Version | Milestone | Status |
|---|---|---|
| V1.9.1 | Skill Structure and Metadata | Pending |
| V1.9.2 | Skill Discovery and Registry | Pending |
| V1.9.3 | Intelligent Skill Selection and Routing | Pending |
| V1.9.4 | Skill Activation and Progressive Disclosure | Pending |
| V1.9.5 | Skill Resources, Scripts and MCP Integration | Pending |
| V1.9.6 | Skill Composition, Dependencies and Conflict Resolution | Pending |
| V1.9.7 | Skill Permissions, Validation and Versioning | Pending |
| V1.9.8 | Multi-Agent Skill Sharing | Pending |
| V1.9.9 | Skill Evaluation and Observability | Pending |

### Phase 5 - Custom Agent Harness

| Version | Milestone | Status |
|---|---|---|
| V1.10.1 | Generic Agent Execution Engine | Pending |
| V1.10.2 | Context Management and Token Budget | Pending |
| V1.10.3 | Memory and Shared Execution State | Pending |
| V1.10.4 | MCP Tool Registry and Execution | Pending |
| V1.10.5 | A2A Agent Registry and Delegation | Pending |
| V1.10.6 | Agent Skills Integration | Pending |
| V1.10.7 | Permissions and Execution Limits | Pending |
| V1.10.8 | Durable Checkpointing and Recovery | Pending |
| V1.10.9 | Failure Handling, Retries and Idempotency | Pending |
| V1.10.10 | Human-in-the-Loop and Execution Suspension | Pending |
| V1.10.11 | Execution Tracing and Observability | Pending |
| V1.10.12 | Integrated Multi-Agent Harness | Pending |

### Phase 6 - AI Safety, Evaluation and Integration

| Version | Milestone | Status |
|---|---|---|
| V1.11 | Guardrails, Evaluation and Observability | Pending |
| V2.0 | Streamlit UI and Integrated POC | Pending |

## Financial Use Case

The initial use case focuses on personal loan recommendations.

The system assesses:

- Monthly income
- Monthly expenses
- Existing EMI
- Proposed EMI
- Disposable income
- EMI-to-income ratio
- Emergency savings
- Financial stress scenarios
- Financial policy evidence

## Synthetic Customer Profiles

All monetary values are in INR.

| Customer | Income | Expenses | Existing EMI | Savings | Credit Score |
|---|---:|---:|---:|---:|---:|
| C001 | 80000 | 45000 | 20000 | 50000 | 780 |
| C002 | 150000 | 40000 | 10000 | 500000 | 810 |
| C003 | 40000 | 30000 | 8000 | 10000 | 620 |

## Planned Agent Skills

| Skill | Responsibility |
|---|---|
| loan-affordability | Assess loan affordability |
| financial-risk | Assess financial risk |
| stress-testing | Simulate adverse scenarios |
| policy-compliance | Retrieve and evaluate policies |
| recommendation-verification | Verify recommendations |
| financial-explanation | Explain financial outcomes |

## Prerequisites

- Python 3.13.3
- uv
- Ollama
- Git

## Getting Started

Clone the repository:

```bash
git clone https://github.com/<username>/financial-ai-outcome-guardian.git
cd financial-ai-outcome-guardian
```

Install dependencies:

```bash
uv sync
```

Download the LLM:

```bash
ollama pull llama3.2:3b
```

Run the application:

```bash
uv run python main.py
```

Run unit tests:

```bash
uv run pytest -v
```

Embedding and reranking models may require an initial
download from Hugging Face.

## Project Structure

```text
financial-ai-outcome-guardian/
├── data/
│   ├── customers.json
│   └── policies/
│       ├── loan_affordability.md
│       ├── financial_risk.md
│       └── customer_protection.md
├── src/
│   ├── __init__.py
│   ├── models.py
│   ├── financial_agent.py
│   ├── financial_tools.py
│   ├── policy_rag.py
│   ├── chunking.py
│   ├── retrieval.py
│   ├── retrieval_evaluation.py
│   └── guardian_agent.py
├── tests/
│   ├── test_financial_agent.py
│   ├── test_financial_tools.py
│   ├── test_policy_rag.py
│   ├── test_chunking.py
│   ├── test_retrieval.py
│   └── test_guardian_agent.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Current Implementation

### V1.0 - Project Setup

Status: Completed and Verified

Capabilities:

- Python project initialization.
- Dependency management using uv.
- Ollama integration.
- Pydantic integration.
- Pytest configuration.
- Synthetic customer data.

### V1.1 - Financial Recommendation Agent

Status: Completed and Verified

Capabilities:

- Customer financial context.
- LLM-based recommendation generation.
- Financial reasoning.
- Risk and assumption identification.

Execution flow:

Customer Request
    -> Financial Recommendation Agent
    -> Ollama
    -> Financial Recommendation

### V1.2 - Structured Output and Function Calling

Status: Completed and Verified

Capabilities:

- Pydantic-based structured output.
- JSON schema validation.
- Financial tool definitions.
- LLM-driven function selection.
- Deterministic tool execution.
- Tool observation injection.

Financial tool:

- calculate_affordability

### V1.3 - Financial Risk Calculator and Simulation

Status: Completed and Verified

Capabilities:

- Disposable income calculation.
- EMI-to-income ratio calculation.
- Emergency savings coverage.
- Deterministic risk classification.
- Counterfactual financial simulation.

Financial scenarios:

| Scenario | Simulation |
|---|---|
| Income Reduction | Reduce income by 10% |
| Expense Increase | Increase expenses by 10% |
| Unexpected Expense | Additional INR 15000 |
| Income Increase | Increase income by 10% |

Risk classification:

| Risk | Condition |
|---|---|
| CRITICAL | Negative disposable income |
| HIGH | Insufficient disposable income, excessive EMI ratio or negative income-reduction scenario |
| LOW | Configured risk classification checks passed |

Financial tools:

- calculate_affordability
- simulate_financial_scenarios
- classify_risk
- assess_financial_risk

### V1.4 - Financial Policy RAG

Status: Completed and Verified

Capabilities:

- Markdown document ingestion.
- Structure-based chunking.
- Dense single-vector embeddings.
- ChromaDB vector storage.
- HNSW indexing.
- Cosine distance.
- Dense semantic retrieval.
- Optional metadata filtering.
- Context augmentation.
- Policy source tracking.
- Retrieval evaluation.

#### RAG Configuration

| Component | Configuration |
|---|---|
| Document Format | Markdown |
| Chunking | Structure-Based |
| Splitter | MarkdownHeaderTextSplitter |
| Embedding | Dense Single-Vector |
| Model | all-MiniLM-L6-v2 |
| Dimensions | 384 |
| Vector Database | ChromaDB |
| Storage | In-memory |
| Index | HNSW |
| Distance | Cosine |
| Retrieval | Dense Semantic Retrieval |
| Metadata Filtering | Optional |
| Top K | 3 |

#### Ingestion Flow

```mermaid
flowchart TD
    D[Markdown Policies] --> C[Structure-Based Chunking]
    C --> E[all-MiniLM-L6-v2]
    E --> M[Attach Metadata]
    M --> DB[(ChromaDB)]
```

#### Retrieval Flow

```mermaid
flowchart TD
    Q[Financial Query] --> E[Query Embedding]
    E --> DB[(ChromaDB)]
    DB --> R[Top 3 Policy Chunks]
    R --> C[Context Augmentation]
    C --> L[Ollama]
    L --> A[Financial Recommendation]
```

#### Financial Policies

| Policy | Description |
|---|---|
| POL-001 | Minimum Disposable Income |
| POL-002 | EMI-to-Income Ratio |
| POL-003 | Negative Cash Flow |
| POL-004 | Income Reduction |
| POL-005 | Emergency Savings |
| POL-006 | Unexpected Expenses |
| POL-007 | High-Risk Recommendations |
| POL-008 | Financial Transparency |
| POL-009 | Missing Financial Information |

#### Chunking Experiments

- Fixed-size chunking.
- Sliding-window chunking.
- Recursive chunking.
- Structure-based chunking.
- Semantic chunking.

#### Retrieval Experiments

- Dense semantic retrieval.
- Sparse BM25 retrieval.
- Hybrid retrieval using RRF.
- Multi-query retrieval.
- Cross-encoder reranking.

Advanced retrieval techniques are standalone experiments
and are not enabled in the main RAG pipeline.

#### Retrieval Evaluation

- Retrieval hit rate.
- Retrieval latency.
- Expected policy identification.

### V1.5 - Guardian Agent and ReAct Execution Loop

Status: Implementation Provided - Awaiting Verification

#### Objective

Introduce an independent Guardian Agent that verifies
AI-generated financial recommendations using an iterative
reasoning and action execution loop.

#### Architecture Pattern

Generator-Verifier Architecture

The Financial Recommendation Agent generates recommendations.

The Guardian Agent independently collects financial evidence
and evaluates the recommendation's financial suitability.

#### ReAct Execution Loop

```mermaid
flowchart TD
    G[Verification Goal] --> R[Reason and Select Action]
    R --> A[Execute Tool]
    A --> O[Observe Result]
    O --> S[Update Execution State]
    S --> E{Verification Complete?}
    E -->|No| R
    E -->|Yes| V[Deterministic Decision]
    E -->|Iteration Limit| V
```

#### Guardian Actions

| Action | Responsibility |
|---|---|
| assess_financial_risk | Independently calculate financial risk |
| retrieve_policies | Retrieve relevant policy evidence |
| finish | Request verification termination |

#### Execution State

The Guardian maintains:

- Financial risk assessment.
- Retrieved financial policies.
- Execution trace.
- Current iteration.
- Previous action observations.

Execution state is maintained in memory.

Persistent state and durable checkpointing will be
introduced in later versions.

#### Guardian Guardrails

| Condition | Decision |
|---|---|
| Critical financial risk | BLOCK |
| High financial risk | HUMAN_REVIEW |
| Missing verification evidence | HUMAN_REVIEW |
| Emergency savings below three months | HUMAN_REVIEW |
| Execution limit reached without completion | HUMAN_REVIEW |
| Completed verification and configured checks passed | APPROVE |

Critical risk takes precedence over other decisions.

APPROVE indicates that the configured POC checks passed.
It does not represent regulatory approval or comprehensive
financial suitability certification.

#### Execution Limits

Maximum iterations: 5

The Guardian cannot approve an incomplete verification.

#### Independent Verification

The Guardian recalculates financial risk using supplied
customer financial data and an explicitly supplied proposed
monthly EMI.

The Guardian does not trust numerical results generated
by the Financial Recommendation Agent.

#### Structured Guardian Output

| Field | Description |
|---|---|
| decision | APPROVE, HUMAN_REVIEW or BLOCK |
| reasoning | Decision justification |
| risk_assessment | Independently calculated financial risk |
| policy_sources | Retrieved policy sources |
| iterations | Number of execution iterations |
| execution_trace | Selected actions and observations |

#### Example Execution Trace

Iteration 1:
- Action: assess_financial_risk
- Observation: HIGH financial risk

Iteration 2:
- Action: retrieve_policies
- Observation: Relevant financial policies

Iteration 3:
- Action: finish
- Observation: Required evidence collected

Final Decision: HUMAN_REVIEW

Actual action selection is determined by the LLM.

## Example Financial Recommendation

Customer: C001

Request: Recommend a personal loan of INR 500000.

Proposed monthly EMI: INR 12000.

| Parameter | Value |
|---|---:|
| Monthly Income | 80000 |
| Monthly Expenses | 45000 |
| Existing EMI | 20000 |
| Proposed EMI | 12000 |
| Total EMI | 32000 |
| Disposable Income | 3000 |
| EMI-to-Income Ratio | 40% |
| Emergency Savings Coverage | 0.65 months |
| Risk Level | HIGH |
| Guardian Decision | HUMAN_REVIEW |

The proposed EMI is an illustrative input, not a calculated
loan quote.

## Financial Scenario Comparison

Assuming a proposed monthly EMI of INR 12000.

| Parameter | C001 | C002 | C003 |
|---|---:|---:|---:|
| Total EMI | 32000 | 22000 | 20000 |
| Disposable Income | 3000 | 88000 | -10000 |
| EMI-to-Income Ratio | 40% | 14.67% | 50% |
| Emergency Coverage | 0.65 | 8.06 | 0.20 |
| Income Reduction | -5000 | 73000 | -14000 |
| Expense Increase | -1500 | 84000 | -13000 |
| Unexpected Expense | -12000 | 73000 | -25000 |
| Income Increase | 11000 | 103000 | -6000 |
| Risk Level | HIGH | LOW | CRITICAL |
| Expected Decision | HUMAN_REVIEW | APPROVE | BLOCK |

Expected approval assumes successful verification and
retrieval of policy evidence.

## Unit Testing

Run all tests:

```bash
uv run pytest -v
```

Run Guardian Agent tests:

```bash
uv run pytest tests/test_guardian_agent.py -v
```

Guardian Agent test scenarios:

- Low-risk approval.
- High-risk human review.
- Critical-risk blocking.
- Missing verification evidence.
- Insufficient emergency savings.
- ReAct execution loop.
- Maximum iteration enforcement.

Expected total unit tests: 34.

The V1.5 test results are awaiting local verification.

## Design Principles

- Deterministic financial calculations.
- LLM-driven action selection.
- Independent outcome verification.
- Explicit financial assumptions.
- Structured agent responses.
- Bounded agent execution.
- Minimal implementation complexity.
- Incremental learning.
- Local-first execution.
- Reusable components.
- Human oversight.

## Current Limitations

- Synthetic customer data only.
- No actual banking integrations.
- Proposed EMI is supplied explicitly.
- No independent loan amortization calculation.
- Retrieved policy text is not automatically translated
  into executable rules.
- Policy retrieval does not guarantee policy relevance.
- Retrieved policy sources are not verified claim citations.
- The Guardian enforces a limited set of financial rules.
- No comprehensive prompt injection protection.
- No durable checkpointing.
- No persistent agent memory.
- No automated recovery from LLM or tool failures.
- No comprehensive validation of recommendation text
  against independently calculated financial results.
- No actual human approval workflow yet.
- No production regulatory compliance guarantees.

## Project Status

| Metric | Value |
|---|---|
| Total Versions | 33 |
| Completed | 5 |
| In Progress | 1 |
| Pending | 27 |
| Completion | 15.15% |
| Current Version | V1.5 |
| Next Version | V1.6 |

## Next Version

V1.6 - Multi-Agent Architecture

Planned capabilities:

- Supervisor Agent.
- Financial Recommendation Agent.
- Financial Risk Agent.
- Policy Compliance Agent.
- Guardian Agent.
- Agent delegation.
- Shared execution state.
- Specialized agent responsibilities.
- Native Python orchestration.

LangGraph orchestration will follow in V1.6.1.

## Disclaimer

This project is an educational proof of concept.

Financial policies and thresholds are illustrative and
are not presented as actual banking regulations.

The application does not provide professional financial
advice, execute financial transactions or approve real loans.

Production deployment would require comprehensive security,
regulatory, financial, operational and compliance validation.
