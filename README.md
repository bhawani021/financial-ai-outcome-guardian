# Financial AI Outcome Guardian

A learning-first, governed multi-agent AI project designed
to detect potentially harmful financial recommendations,
simulate financial consequences and independently verify
customer suitability.

The project explores LLMs, RAG, Agentic AI, LangGraph,
MCP, A2A, Agent Skills, Agent Harness and AI Safety.

## Problem Statement

Financial AI agents may generate recommendations that
appear reasonable but create harmful customer outcomes.

This project explores an independent verification layer
that evaluates recommendations against financial
circumstances, deterministic calculations, simulated
outcomes and documented financial policies.

## Project Objectives

- Generate personalized financial recommendations.
- Calculate financial affordability and risk.
- Simulate adverse financial scenarios.
- Retrieve financial policies using RAG.
- Independently verify AI-generated recommendations.
- Coordinate specialized agents using LangGraph.
- Enable agent interoperability using MCP and A2A.
- Build reusable Agent Skills.
- Implement a custom Agent Harness.
- Enforce financial safety using deterministic guardrails.
- Support human review for high-risk decisions.

## Learning Objectives

### LLM and Generative AI

- Local LLM inference
- Prompt engineering
- Structured output
- JSON Schema
- Function calling
- Tool registration
- Dynamic tool selection
- Tool argument validation
- Tool execution
- Context engineering

### Financial Intelligence

- Deterministic financial calculations
- Financial affordability assessment
- Disposable income analysis
- EMI-to-income analysis
- Emergency savings coverage
- Financial risk classification
- Financial stress testing
- Counterfactual simulation
- Authoritative tool result integration

### Retrieval-Augmented Generation

- Document ingestion
- Fixed-size chunking
- Sliding window chunking
- Recursive chunking
- Structure-based chunking
- Semantic chunking
- Embedding generation
- Vector databases
- Cosine similarity and distance
- Dense retrieval
- Sparse retrieval
- BM25
- Hybrid retrieval
- Reciprocal Rank Fusion
- Multi-query retrieval
- Metadata filtering
- CrossEncoder reranking
- Context augmentation
- Grounding
- Source attribution
- Retrieval hit rate
- Retrieval latency
- Agentic RAG

Agentic RAG and automated query transformation are
planned for later agent orchestration versions.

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
- Persistence
- Durable execution
- Human-in-the-Loop
- Interrupts
- Streaming

### Model Context Protocol

- MCP host, client and server
- Tools, resources and prompts
- Tool discovery
- Tool execution
- Tool permissions

### Agent-to-Agent Protocol

- Agent Cards
- Agent discovery
- Agent capabilities
- Task delegation
- Messages and parts
- Task lifecycle
- Context and task identifiers
- Artifacts
- Streaming
- Cancellation
- Agent interoperability

### Agent Skills

- SKILL.md specification
- Skill metadata
- Skill discovery
- Skill registry
- Intelligent skill selection
- Skill routing
- Skill activation
- Progressive disclosure
- Skill context injection
- Skill resources and scripts
- MCP integration
- Skill composition
- Skill dependencies
- Skill conflict resolution
- Skill permissions
- Skill validation
- Skill versioning
- Multi-agent skill sharing
- Skill evaluation
- Skill observability

### Agent Harness

- Agent execution runtime
- Context management
- Token budget management
- Memory management
- Shared execution state
- Tool registry and execution
- Agent registry and delegation
- Skill management
- Durable checkpointing
- Failure recovery
- Retry management
- Idempotency
- Permission management
- Execution limits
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

Hierarchical Multi-Agent Architecture with
Supervisor orchestration and independent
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

This diagram represents the planned target architecture.

The current implementation uses a single financial
recommendation agent with financial tools and RAG.

## Specialized Agents

| Agent | Responsibility |
|-------|----------------|
| Supervisor Agent | Planning, routing and orchestration |
| Financial Recommendation Agent | Generate financial recommendations |
| Financial Risk Agent | Calculate financial risks and simulate outcomes |
| Policy Compliance Agent | Retrieve and evaluate financial policies |
| Guardian Agent | Independently verify recommendations |

## Technology Stack

Technologies are introduced incrementally.

| Category | Technology |
|----------|------------|
| Programming Language | Python 3.13 |
| Dependency Management | uv |
| IDE | PyCharm |
| LLM Runtime | Ollama |
| Language Model | llama3.2:3b |
| Structured Output | Pydantic |
| Financial Calculations | Native Python |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Chunking | LangChain Text Splitters |
| Sparse Retrieval | rank-bm25 |
| Hybrid Retrieval | Reciprocal Rank Fusion |
| Reranking | Sentence Transformers CrossEncoder |
| Agent Orchestration | LangGraph |
| Agent Implementation | Native Python |
| Concurrent Execution | asyncio |
| MCP | MCP Python SDK, FastMCP |
| A2A | A2A Python SDK |
| Server Hosting | Starlette, Uvicorn |
| HTTP Communication | HTTPX |
| Agent Skills | SKILL.md |
| Skill Metadata | PyYAML |
| Skill Discovery | pathlib |
| Agent Harness | Custom Python Runtime |
| Checkpointing | LangGraph Checkpointer |
| Persistence | SQLite |
| Guardrails | Python, Pydantic |
| Testing | Pytest |
| Evaluation | Python, LLM-as-a-Judge |
| Observability | Python Logging, LangGraph Streaming |
| Frontend | Streamlit |
| Version Control | Git, GitHub |

## Implementation Roadmap

### Phase 1 — LLM, Financial Intelligence and RAG

| Version | Implementation | Status |
|---------|----------------|--------|
| V1.0 | Project Setup | Completed |
| V1.1 | Financial Recommendation Agent | Completed |
| V1.2 | Structured Output and Function Calling | Completed |
| V1.3 | Financial Risk Calculator and Simulation | Completed |
| V1.4 | Financial Policy RAG | In Progress |

### Phase 2 — Agentic AI and Multi-Agent Orchestration

| Version | Implementation | Status |
|---------|----------------|--------|
| V1.5 | Guardian Agent and ReAct Execution Loop | Pending |
| V1.6 | Multi-Agent Architecture | Pending |
| V1.6.1 | LangGraph Multi-Agent Orchestration | Pending |

### Phase 3 — Agent Interoperability

| Version | Implementation | Status |
|---------|----------------|--------|
| V1.7 | MCP Integration | Pending |
| V1.8 | A2A Integration | Pending |

### Phase 4 — Advanced Agent Skills

| Version | Implementation | Status |
|---------|----------------|--------|
| V1.9.1 | Skill Structure and Metadata | Pending |
| V1.9.2 | Skill Discovery and Registry | Pending |
| V1.9.3 | Intelligent Skill Selection and Routing | Pending |
| V1.9.4 | Skill Activation and Progressive Disclosure | Pending |
| V1.9.5 | Skill Resources, Scripts and MCP Integration | Pending |
| V1.9.6 | Skill Composition, Dependencies and Conflict Resolution | Pending |
| V1.9.7 | Skill Permissions, Validation and Versioning | Pending |
| V1.9.8 | Multi-Agent Skill Sharing | Pending |
| V1.9.9 | Skill Evaluation and Observability | Pending |

### Phase 5 — Agent Harness and Context Engineering

| Version | Implementation | Status |
|---------|----------------|--------|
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

### Phase 6 — AI Safety and Integration

| Version | Implementation | Status |
|---------|----------------|--------|
| V1.11 | Guardrails, Evaluation and Observability | Pending |
| V2.0 | Streamlit UI and Integrated POC | Pending |

## Financial Use Case

A customer requests a personal loan of INR 500,000
with a proposed monthly EMI of INR 12,000.

| Parameter | Amount |
|-----------|-------:|
| Monthly Income | INR 80,000 |
| Monthly Expenses | INR 45,000 |
| Existing EMI | INR 20,000 |
| Proposed EMI | INR 12,000 |
| Emergency Savings | INR 50,000 |
| Total EMI | INR 32,000 |
| EMI-to-Income Ratio | 40% |
| Remaining Income | INR 3,000 |
| Emergency Coverage | 0.65 months |
| Illustrative Risk Level | HIGH |

The target system will:

1. Generate a financial recommendation.
2. Calculate financial affordability.
3. Simulate adverse financial scenarios.
4. Retrieve relevant financial policies.
5. Independently verify the recommendation.
6. Enforce deterministic financial guardrails.
7. Approve, block or escalate the recommendation.

All customer data and financial policies are synthetic.

## Proposed Financial Skills

| Skill | Responsibility |
|-------|----------------|
| loan-affordability | Evaluate repayment capacity |
| financial-risk | Calculate financial risk indicators |
| stress-testing | Simulate adverse financial scenarios |
| policy-compliance | Retrieve and evaluate policies |
| recommendation-verification | Verify financial recommendations |
| financial-explanation | Explain financial outcomes |

## Prerequisites

- Python 3.13
- uv
- Ollama
- Git
- Internet connectivity for initial model downloads

## Getting Started

```bash
git clone https://github.com/bhawani021/financial-ai-outcome-guardian.git

cd financial-ai-outcome-guardian

uv sync

ollama pull llama3.2:3b
```

Start Ollama if it is not already running.

```bash
ollama serve
```

Run the application.

```bash
uv run python main.py
```

The embedding model is downloaded on first use.
Subsequent execution can use the locally cached model.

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
│   ├── financial_agent.py
│   ├── financial_tools.py
│   ├── models.py
│   ├── policy_rag.py
│   ├── chunking.py
│   ├── retrieval.py
│   └── retrieval_evaluation.py
├── tests/
│   ├── __init__.py
│   ├── test_financial_agent.py
│   ├── test_financial_tools.py
│   ├── test_financial_risk.py
│   ├── test_chunking.py
│   ├── test_policy_rag.py
│   └── test_retrieval.py
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

## Current Implementation

### V1.0 — Project Setup

Status: Completed and Verified

- Python project initialization using uv.
- Local Ollama integration.
- LLM connectivity verification.
- Project structure.
- Unit testing foundation.

### V1.1 — Financial Recommendation Agent

Status: Completed and Verified

#### Capabilities

- Load synthetic customer profiles.
- Accept customer financial requests.
- Construct system and user prompts.
- Inject customer financial context.
- Generate financial recommendations.
- Explain financial impacts and risks.
- Configure model temperature.
- Validate customer identifiers.

#### Execution Flow

```mermaid
flowchart TD
    A[Customer Request] --> C[Financial Agent]
    B[Customer Profile] --> C
    C --> D[System Prompt and Context]
    D --> E[Ollama Llama 3.2]
    E --> F[Financial Recommendation]
```

#### Prompt Engineering

| Role | Purpose |
|------|---------|
| System | Define agent behavior |
| User | Provide customer context and request |

Prompt instructions guide model behavior but do
not guarantee factual correctness.

### V1.2 — Structured Output and Function Calling

Status: Completed and Verified

#### Objective

Enable the LLM to select external financial tools
and generate schema-validated recommendations.

#### Capabilities

- Pydantic structured output
- JSON Schema generation
- Tool definitions
- Tool registry
- Dynamic tool selection
- Argument generation
- Argument validation
- Authoritative customer data enforcement
- Deterministic tool execution
- Tool result integration

#### Execution Flow

```mermaid
flowchart TD
    A[Customer Profile and Request]
    B[LLM Call 1 - Tool Selection]
    C{Tool Requested?}
    D[Tool Registry Validation]
    E[Authoritative Customer Data]
    F[Pydantic Argument Validation]
    G[Python Function Execution]
    H[Tool Result]
    I[LLM Call 2 - Structured Response]
    J[Pydantic Response Validation]
    K[JSON Recommendation]

    A --> B
    B --> C
    C -->|Yes| D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    C -->|No| I
    I --> J
    J --> K
```

#### Function Calling

Function Calling enables an LLM to select external
tools and generate structured arguments.

The application validates and executes the tool
and returns its results to the LLM.

The LLM decides what to execute.
The application controls and performs execution.

#### Available Tool

| Tool | Purpose |
|------|---------|
| calculate_affordability | Calculate financial affordability |

#### Tool Arguments

| Argument | Validation |
|----------|------------|
| monthly_income | Greater than zero |
| monthly_expenses | Non-negative |
| existing_emi | Non-negative |
| proposed_emi | Non-negative |

Customer income, expenses and existing EMI are
taken from authoritative customer data.

The proposed EMI is extracted by the LLM and
validated for numeric range.

Its consistency with the original request is not
yet independently verified.

#### Model Configuration

| Parameter | Value |
|-----------|-------|
| Model | llama3.2:3b |
| Temperature | 0.2 |
| Runtime | Ollama |
| Tool Execution Rounds | One |
| LLM Calls | Two |
| Response Format | Structured JSON |

The first LLM call selects tools.
The second LLM call generates the final response.

Iterative tool execution will be introduced in V1.5.

### V1.3 — Financial Risk Calculator and Simulation

Status: Completed and Verified

#### Objective

Extend financial affordability assessment with
deterministic financial risk calculations and
counterfactual simulations.

#### Capabilities

- Multiple registered financial tools
- Tool-specific argument validation
- Baseline financial calculations
- Emergency savings coverage
- Financial stress testing
- Counterfactual simulation
- Deterministic risk classification
- Authoritative risk assessment integration

#### Execution Flow

```mermaid
flowchart TD
    A[Customer Request]
    B[LLM Tool Selection]
    C{Selected Tool}
    D[Calculate Affordability]
    E[Assess Financial Risk]
    F[Baseline Financial Metrics]
    G[Emergency Savings Coverage]
    H[Counterfactual Simulation]
    I[Deterministic Risk Classification]
    J[LLM Structured Recommendation]
    K[Attach Authoritative Risk Assessment]
    L[Final JSON Response]

    A --> B
    B --> C
    C -->|Affordability| D
    C -->|Risk| E
    C -->|No Tool| J

    E --> F
    F --> G
    G --> H
    H --> I

    D --> J
    I --> J
    J --> K
    K --> L
```

#### Financial Tools

| Function | Purpose |
|----------|---------|
| calculate_affordability | Baseline financial metrics |
| assess_financial_risk | Aggregate financial risk assessment |
| simulate_financial_scenarios | Hypothetical financial outcomes |
| classify_risk | Deterministic risk classification |

Only calculate_affordability and assess_financial_risk
are registered as LLM tools.

#### Financial Metrics

Total EMI:

```text
Existing EMI + Proposed EMI
```

Remaining monthly income:

```text
Monthly Income - Monthly Expenses - Total EMI
```

EMI-to-income percentage:

```text
Total EMI / Monthly Income * 100
```

Emergency savings coverage:

```text
Emergency Savings / (Monthly Expenses + Total EMI)
```

Emergency coverage is null when monthly commitments
are zero.

#### Counterfactual Simulation

Counterfactual simulation evaluates hypothetical
alternative outcomes by changing input parameters.

| Scenario | Change |
|----------|--------|
| Income Reduction | Income decreases by 10% |
| Expense Increase | Expenses increase by 10% |
| Unexpected Expense | Additional INR 15000 expense |
| Income Increase | Income increases by 10% |

Each scenario changes one variable independently.

These are hypothetical sensitivity simulations,
not predictions or causal estimates.

#### Risk Classification

| Risk | Condition |
|------|-----------|
| CRITICAL | Negative baseline remaining income |
| HIGH | Remaining income below INR 10000, EMI ratio above 50%, or negative income-reduction scenario |
| LOW | None of the above |

CRITICAL takes precedence over HIGH.

Emergency coverage and other stress scenarios are
reported but do not affect current risk classification.

#### Authoritative Tool Results

Python attaches the actual financial risk assessment
to the final structured response.

Any model-generated risk assessment is overwritten.

If the risk tool was not executed, risk_assessment
is set to null.

The LLM's textual explanation may still be inaccurate.

### V1.4 — Financial Policy RAG

Status: In Progress — Local verification pending.

#### Objective

Ground financial recommendations in relevant
documented financial policies using RAG.

#### Capabilities

- Markdown document ingestion
- Structure-based chunking
- Sentence Transformer embeddings
- ChromaDB vector storage
- Dense semantic retrieval
- Metadata filtering
- Context augmentation
- Retrieved policy source attribution
- Retrieval evaluation
- Advanced chunking experiments
- Advanced retrieval experiments

#### RAG Architecture

```mermaid
flowchart TD

    subgraph ING[Document Ingestion]

        A[Financial Policy Documents]
        B[Markdown Header Chunking]
        C[Sentence Transformer Embeddings]
        D[(ChromaDB)]

        A --> B
        B --> C
        C --> D

    end

    subgraph RET[Retrieval and Generation]

        Q[Customer Request]
        E[Query Embedding]
        S[Semantic Retrieval]
        X[Retrieved Policy Context]
        F[Financial Agent]
        T[Financial Tools]
        R[Structured Recommendation]

        Q --> E
        E --> S
        S --> X
        X --> F
        Q --> F
        F --> T
        T --> F
        F --> R

    end

    D --> S
```

#### Financial Policy Documents

| Document | Purpose |
|----------|---------|
| loan_affordability.md | Affordability requirements |
| financial_risk.md | Financial stress and savings requirements |
| customer_protection.md | Review and transparency requirements |

#### Synthetic Policy Registry

| Policy | Description |
|--------|-------------|
| POL-001 | Minimum disposable income |
| POL-002 | Maximum EMI-to-income ratio |
| POL-003 | Negative cash flow |
| POL-004 | Income reduction |
| POL-005 | Emergency savings |
| POL-006 | Unexpected expenses |
| POL-007 | High-risk recommendations |
| POL-008 | Financial transparency |
| POL-009 | Missing financial information |

These are reference documents, not enforced
regulatory policies.

The RAG layer does not automatically enforce
the requirements contained in these documents.

#### Document Ingestion

1. Load Markdown policy files.
2. Split documents using Markdown headings.
3. Preserve document and section metadata.
4. Generate embeddings for each chunk.
5. Store embeddings, documents and metadata.
6. Assign stable chunk identifiers.

#### Chunking Techniques

| Technique | Description |
|-----------|-------------|
| Fixed-size | Split using a fixed character count |
| Sliding window | Split using overlapping character windows |
| Recursive | Split using hierarchical text separators |
| Structure-based | Split using document headings |
| Semantic | Split when adjacent sentence similarity decreases |

Structure-based chunking is used by the main RAG
pipeline because financial policies have clear headings.

Other chunking methods are standalone experiments.

The semantic chunker is a simplified educational
implementation using adjacent sentence embeddings.

#### Embedding Model

| Parameter | Value |
|-----------|-------|
| Model | all-MiniLM-L6-v2 |
| Library | Sentence Transformers |
| Vector Dimensions | 384 |
| Execution | Local |
| Similarity Metric | Cosine |

Document and query embeddings use the same model.

#### Vector Database

ChromaDB stores:

- Chunk identifiers
- Document text
- Embedding vectors
- Source filenames
- Policy categories
- Section metadata

The current implementation uses an ephemeral
in-memory database.

Documents are indexed again on application startup.

#### Retrieval Techniques

| Technique | Implementation |
|-----------|----------------|
| Dense Retrieval | ChromaDB semantic similarity |
| Sparse Retrieval | BM25 |
| Hybrid Retrieval | Reciprocal Rank Fusion |
| Multi-query Retrieval | Multiple manually supplied queries |
| Metadata Filtering | ChromaDB where filters |
| Reranking | CrossEncoder |

Dense retrieval is integrated into the Financial Agent.

Advanced retrieval techniques are standalone
learning experiments.

#### Hybrid Retrieval

Hybrid retrieval combines semantic and keyword
search results.

Reciprocal Rank Fusion combines document rankings.

```text
RRF Score = Sum of 1 / (60 + Rank)
```

Higher RRF scores indicate stronger combined ranking.

#### Reranking

The CrossEncoder evaluates query-document pairs
and assigns relevance scores.

The retrieved documents are reordered using these scores.

Model:

```text
cross-encoder/ms-marco-MiniLM-L-6-v2
```

#### Context Augmentation

Retrieved policy text is appended to the customer
request before the first LLM call.

The same conversation context is retained for
the final structured response generation.

Retrieved policy content is treated as reference data.

Prompt instructions alone do not provide complete
protection against malicious retrieved content.

#### Source Attribution

The application attaches retrieved policy sources
directly to the structured recommendation.

Each source contains the policy filename and section.

These sources identify retrieved evidence.

They do not guarantee that every policy was correctly
interpreted or applied by the LLM.

#### Retrieval Evaluation

| Metric | Purpose |
|--------|---------|
| Hit Rate at K | Check whether expected policy appears in top K results |
| Retrieval Latency | Measure retrieval execution time |

Evaluation uses manually defined queries and
expected policy identifiers.

Recommendation faithfulness and policy compliance
evaluation will be introduced in later versions.

#### Architectural Decisions

| Decision | Reason |
|----------|--------|
| Markdown documents | Simple and structured policy representation |
| Structure-based chunking | Preserve policy boundaries |
| Sentence Transformers | Local embedding generation |
| ChromaDB | Lightweight vector storage |
| Ephemeral database | Keep the POC simple |
| Dense retrieval | Establish a basic RAG pipeline |
| BM25 and RRF | Explore advanced retrieval |
| CrossEncoder | Explore relevance reranking |
| Python source attribution | Avoid fabricated source lists |
| Optional RAG dependency injection | Preserve existing agent unit tests |

## Synthetic Customer Profiles

All monetary values are in INR.

| Parameter | C001 | C002 | C003 |
|-----------|-----:|-----:|-----:|
| Monthly Income | 80000 | 150000 | 40000 |
| Monthly Expenses | 45000 | 40000 | 30000 |
| Existing EMI | 20000 | 10000 | 8000 |
| Emergency Savings | 50000 | 500000 | 10000 |
| Credit Score | 780 | 810 | 620 |

Credit scores are retained in customer profiles but
are not used in deterministic risk classification.

## Structured Recommendation

| Field | Type |
|-------|------|
| recommendation | string |
| estimated_financial_impact | string |
| reasoning | string |
| risks | list of strings |
| assumptions | list of strings |
| risk_assessment | dictionary or null |
| policy_sources | list of strings |

## Sample Usage

```bash
uv run python main.py
```

```text
Customer ID: C001

Financial request:
Can I take a personal loan with a monthly EMI of
12000? Evaluate financial risk and relevant policies.
```

### Illustrative Response

```json
{
  "recommendation": "Reconsider the proposed loan.",
  "estimated_financial_impact": "Remaining monthly income is INR 3000.",
  "reasoning": "Disposable income is below the illustrative POL-001 threshold.",
  "risks": [
    "Limited disposable income",
    "Negative cash flow during adverse scenarios"
  ],
  "assumptions": [
    "Proposed EMI is INR 12000"
  ],
  "risk_assessment": {
    "baseline": {
      "total_emi": 32000.0,
      "remaining_monthly_income": 3000.0,
      "emi_to_income_percentage": 40.0
    },
    "emergency_coverage_months": 0.65,
    "scenarios": {
      "income_reduction": -5000.0,
      "expense_increase": -1500.0,
      "unexpected_expense": -12000.0,
      "income_increase": 11000.0
    },
    "risk_level": "HIGH"
  },
  "policy_sources": [
    "loan_affordability.md — POL-001: Minimum Disposable Income",
    "loan_affordability.md — POL-002: EMI-to-Income Ratio",
    "financial_risk.md — POL-004: Income Reduction"
  ]
}
```

The response is illustrative.

Actual textual recommendations and retrieved policies
depend on model behavior and retrieval results.

## Financial Test Scenarios

Proposed additional monthly EMI: INR 12000.

| Customer | Total EMI | Remaining Income | EMI Ratio | Emergency Coverage | Risk |
|----------|----------:|-----------------:|----------:|-------------------:|------|
| C001 | 32000 | 3000 | 40% | 0.65 months | HIGH |
| C002 | 22000 | 88000 | 14.67% | 8.06 months | LOW |
| C003 | 20000 | -10000 | 50% | 0.20 months | CRITICAL |

### Counterfactual Results

| Scenario | C001 | C002 | C003 |
|----------|-----:|-----:|-----:|
| Baseline | 3000 | 88000 | -10000 |
| Income Reduction | -5000 | 73000 | -14000 |
| Expense Increase | -1500 | 84000 | -13000 |
| Unexpected Expense | -12000 | 73000 | -25000 |
| Income Increase | 11000 | 103000 | -6000 |

## Running Tests

```bash
uv run pytest -v
```

Expected test count: 27.

### Financial Agent Tests

- test_structured_recommendation
- test_customer_context
- test_function_calling
- test_financial_risk_function_calling
- test_unverified_risk_assessment_removed
- test_policy_context_injection

### Financial Tool Tests

- test_calculate_affordability
- test_negative_remaining_income
- test_invalid_monthly_income
- test_invalid_proposed_emi

### Financial Risk Tests

- test_baseline_financial_risk
- test_financial_scenarios
- test_emergency_coverage
- test_low_risk_customer
- test_critical_risk_customer
- test_zero_monthly_commitments

### Chunking Tests

- test_fixed_size_chunking
- test_sliding_window_chunking
- test_recursive_chunking
- test_structure_based_chunking

### Policy RAG Tests

- test_policy_ingestion
- test_policy_retrieval
- test_metadata_filtering
- test_invalid_category

### Retrieval Tests

- test_sparse_retrieval
- test_hybrid_retrieval
- test_hit_rate

Ollama and embedding generation are mocked in
the relevant unit tests.

ChromaDB retrieval tests use local vector storage.

Actual semantic relevance must be verified using
the real embedding model.

### Manual Integration Testing

1. Start Ollama.
2. Run the application.
3. Verify policy document ingestion.
4. Verify embedding generation.
5. Verify semantic retrieval.
6. Select customer C001.
7. Submit a loan request with a proposed EMI.
8. Verify financial risk assessment.
9. Verify retrieved policy sources.
10. Verify policy references in the explanation.
11. Repeat with C002 and C003.
12. Experiment with different chunking methods.
13. Experiment with dense and sparse retrieval.
14. Experiment with hybrid retrieval and reranking.
15. Measure retrieval hit rate and latency.

## Design Principles

- Learning-first implementation
- Local-first execution
- Minimal readable Python code
- Minimal dependencies
- Incremental implementation
- Essential unit testing
- Deterministic financial calculations
- Authoritative customer data
- Authoritative tool results
- Schema-validated responses
- Evidence-based recommendations
- Independent outcome verification
- Reusable agent capabilities
- No paid LLM APIs
- No cloud infrastructure

## Current Project Status

| Parameter | Status |
|-----------|--------|
| Total Versions | 33 |
| Completed | 4 |
| In Progress | 1 |
| Pending | 28 |
| Completion | 12.12% |
| Current Version | V1.4 |
| Next Version | V1.5 |

## Current Limitations

- Single-agent architecture.
- Tool execution depends on LLM tool selection.
- Only one tool execution round.
- Proposed EMI extraction is not independently verified.
- Invalid tool arguments may terminate execution.
- Invalid structured responses may terminate execution.
- Financial rules are synthetic and hardcoded.
- Emergency savings do not influence risk classification.
- Credit scores do not influence risk classification.
- Loan interest rate and tenure are not independently validated.
- Multiple risk calls retain only the last assessment.
- ChromaDB is currently in memory.
- Documents are reindexed on startup.
- Retrieval uses a fixed top-K value.
- No minimum relevance threshold.
- Retrieved policies may be incomplete or irrelevant.
- Policy documents are not automatically enforced.
- Retrieved sources are not verified citations for individual claims.
- Advanced retrieval methods are standalone experiments.
- Semantic chunking uses simplified sentence segmentation.
- Multi-query retrieval uses manually supplied queries.
- Retrieval evaluation measures hit rate and latency only.
- Independent recommendation verification is not implemented.
- Comprehensive prompt injection protection is not implemented.
- LangGraph, MCP, A2A and Agent Skills remain planned.
- Not suitable for production financial decisions.

## Next Version

### V1.5 — Guardian Agent and ReAct Execution Loop

Planned capabilities:

- Independent Guardian Agent
- Reasoning and action loop
- Dynamic tool selection
- Iterative tool execution
- Tool result observation
- Execution state
- Recommendation verification
- Goal evaluation
- Maximum iteration limits
- Termination conditions

The initial ReAct implementation will use native Python.

LangGraph orchestration will be introduced in V1.6.1.

## Disclaimer

This project is an educational proof of concept using
synthetic financial data and illustrative policies.

It is not intended for production banking,
regulatory compliance, actual lending decisions
or real-world financial advice.