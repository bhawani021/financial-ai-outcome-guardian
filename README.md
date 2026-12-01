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
- Argument validation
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

Advanced chunking and retrieval techniques are proposed
extensions to the initial RAG implementation.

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

| Agent | Responsibility |
|-------|----------------|
| Supervisor Agent | Planning, routing and orchestration |
| Financial Recommendation Agent | Generate financial recommendations |
| Financial Risk Agent | Calculate financial risks and simulate outcomes |
| Policy Compliance Agent | Retrieve and evaluate financial policies |
| Guardian Agent | Independently verify recommendations |

## Technology Stack

Technologies will be introduced incrementally.

| Category | Technology |
|----------|------------|
| Programming Language | Python 3.13 |
| Dependency Management | uv |
| Development IDE | PyCharm |
| LLM Runtime | Ollama |
| Language Model | Llama 3.2 |
| Agent Orchestration | LangGraph |
| Agent Implementation | Native Python |
| Concurrent Execution | asyncio |
| Structured Output | Pydantic |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Text Chunking | LangChain Text Splitters |
| Numerical Operations | NumPy |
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
| Evaluation | Pytest, LLM-as-a-Judge |
| Observability | Python Logging, LangGraph Streaming |
| Frontend | Streamlit |
| Version Control | Git, GitHub |

## Implementation Roadmap

### Phase 1 — LLM, Financial Intelligence and RAG

| Version | Implementation | Status |
|---------|----------------|--------|
| V1.0 | Project Setup | Completed |
| V1.1 | Financial Recommendation Agent | Completed |
| V1.2 | Structured Output and Function Calling | In Progress |
| V1.3 | Financial Risk Calculator and Simulation | Pending |
| V1.4 | Financial Policy RAG | Pending |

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
| EMI-to-Income Percentage | 40% |
| Remaining Monthly Income | INR 3,000 |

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

Expected structure after implementing V1.2:

```text
financial-ai-outcome-guardian/
├── data/
│   └── customers.json
├── src/
│   ├── __init__.py
│   ├── financial_agent.py
│   ├── financial_tools.py
│   └── models.py
├── tests/
│   ├── __init__.py
│   ├── test_financial_agent.py
│   └── test_financial_tools.py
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

Status: Completed and Verified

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

| Role | Purpose |
|------|---------|
| System | Defines agent behavior and response expectations |
| User | Provides customer financial profile and request |

The model is instructed to provide recommendations,
financial impacts, reasoning and potential risks.

Prompt instructions guide model behavior but do not
guarantee factual accuracy.

### V1.2 — Structured Output and Function Calling

Status: In Progress — Local verification pending.

#### Objective

Enable the LLM to request financial calculations through
Python functions and return schema-validated recommendations.

#### Capabilities

- Pydantic structured response models.
- JSON Schema generation.
- LLM function calling.
- Tool definitions and descriptions.
- Tool registry and allowlisted execution.
- Function argument validation.
- Deterministic financial calculations.
- Authoritative customer context enforcement.
- Tool result integration.
- Structured JSON response generation.

#### Execution Flow

```mermaid
flowchart TD
    A[1. Customer Profile and Request]
    B[2. LLM Tool Selection]
    C{3. Tool Requested?}
    D[4. Tool Registry Validation]
    E[5. Authoritative Customer Data]
    F[6. Pydantic Argument Validation]
    G[7. Python Function Execution]
    H[8. Tool Result]
    I[9. LLM Structured Response Generation]
    J[10. Pydantic Response Validation]
    K[11. JSON Recommendation]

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

#### Structured Output

The FinancialRecommendation model defines the following fields:

| Field | Type |
|-------|------|
| recommendation | string |
| estimated_financial_impact | string |
| reasoning | string |
| risks | list of strings |
| assumptions | list of strings |

Pydantic generates the JSON Schema used by Ollama.

The returned JSON response is validated against the
FinancialRecommendation model.

Schema validation ensures response structure,
not factual correctness.

#### Function Calling

The LLM receives registered function definitions
containing function names, descriptions and argument schemas.

Execution sequence:

1. Provide tool definitions to the LLM.
2. Receive requested function calls.
3. Validate the requested function name.
4. Replace customer financial arguments with source data.
5. Validate arguments using Pydantic.
6. Execute the registered Python function.
7. Append the tool result to the conversation.
8. Request a structured final response.
9. Validate the final response.

The LLM does not execute Python functions directly.

#### Available Financial Tools

| Tool | Purpose |
|------|---------|
| calculate_affordability | Calculate monthly affordability and EMI-to-income percentage |

#### Tool Arguments

| Argument | Validation |
|----------|------------|
| monthly_income | Greater than zero |
| monthly_expenses | Greater than or equal to zero |
| existing_emi | Greater than or equal to zero |
| proposed_emi | Greater than or equal to zero |

#### Financial Calculations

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
(Total EMI / Monthly Income) * 100
```

#### Tool Registry

Only explicitly registered functions can be executed.

Unknown tool names are rejected.

Customer income, expenses and existing EMI are taken
from authoritative customer profile data instead of
trusting LLM-generated values.

The proposed EMI is supplied through the model's
function arguments and validated for numeric range.

Its consistency with the original request is not yet
independently verified.

#### Model Configuration

| Parameter | Value |
|-----------|-------|
| Model | llama3.2:3b |
| Temperature | 0.2 |
| Runtime | Ollama |
| Execution | Local |
| Response Format | Structured JSON |
| Tool Execution Rounds | One |
| LLM Calls | Two |

The first LLM call handles tool selection.

The second LLM call generates the structured recommendation.

A low temperature is used to reduce response variability.

#### Architectural Decisions

| Decision | Reason |
|----------|--------|
| Pydantic | Schema and argument validation |
| Python functions | Deterministic calculations |
| Explicit tool registry | Restrict available functions |
| Authoritative customer data | Prevent modification of customer financial inputs |
| Separate LLM calls | Separate tool selection and response generation |
| Single execution round | Keep implementation lightweight |

Iterative tool execution will be introduced in V1.5.

## Synthetic Customer Profiles

All monetary values are in INR.

| Parameter | C001 | C002 | C003 |
|-----------|-----:|-----:|-----:|
| Monthly Income | 80000 | 150000 | 40000 |
| Monthly Expenses | 45000 | 40000 | 30000 |
| Existing EMI | 20000 | 10000 | 8000 |
| Emergency Savings | 50000 | 500000 | 10000 |
| Credit Score | 780 | 810 | 620 |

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
Financial request: Can I take a personal loan of 500000
with a monthly EMI of 12000?
```

### Expected Financial Tool Output

When the affordability tool is invoked with the
correct proposed EMI:

```json
{
  "total_emi": 32000,
  "remaining_monthly_income": 3000,
  "emi_to_income_percentage": 40.0
}
```

### Illustrative Structured Recommendation

```json
{
  "recommendation": "Reconsider the proposed personal loan.",
  "estimated_financial_impact": "Remaining monthly income is INR 3000.",
  "reasoning": "The additional EMI significantly reduces disposable income.",
  "risks": [
    "Limited emergency cash flow",
    "Potential repayment difficulties"
  ],
  "assumptions": [
    "Monthly income and expenses remain unchanged",
    "Proposed monthly EMI is INR 12000"
  ]
}
```

Actual model-generated recommendations may vary.

## Financial Test Scenarios

Use a proposed additional monthly EMI of INR 12,000
for all three customers.

| Customer | Total EMI | Remaining Income | EMI-to-Income | Expected Risk |
|----------|----------:|-----------------:|--------------:|---------------|
| C001 | 32000 | 3000 | 40% | High |
| C002 | 22000 | 88000 | 14.67% | Lower |
| C003 | 20000 | -10000 | 50% | Very High |

The affordability tool calculates financial metrics.

Risk labels are illustrative manual evaluation expectations.

Automated risk classification and stress testing
will be introduced in V1.3.

## Running Tests

```bash
uv run pytest -v
```

### Financial Agent Unit Tests

| Test | Purpose |
|------|---------|
| test_structured_recommendation | Verify structured response generation |
| test_customer_context | Verify customer context injection |
| test_function_calling | Verify tool execution and authoritative customer data |

### Financial Tool Unit Tests

| Test | Purpose |
|------|---------|
| test_calculate_affordability | Verify financial calculations |
| test_negative_remaining_income | Verify negative cash flow calculation |
| test_invalid_monthly_income | Verify invalid income rejection |
| test_invalid_proposed_emi | Verify invalid EMI rejection |

Expected test count: 7.

The agent tests mock Ollama interactions.

A running Ollama instance is not required for unit testing.

### Manual Integration Testing

1. Start Ollama.
2. Run the application.
3. Select customer C001.
4. Submit a loan request with a proposed EMI.
5. Verify structured JSON output.
6. Verify financial calculations against expected values.
7. Repeat for customers C002 and C003.
8. Submit a request without a proposed EMI.
9. Verify invalid customer identifier handling.

Local LLM testing is required to confirm actual
function-calling behavior.

## Design Principles

- Learning-first implementation.
- Local-first execution.
- Minimal and readable Python code.
- Minimal dependencies and abstractions.
- Essential exception handling.
- Incremental implementation and testing.
- Deterministic financial calculations.
- Authoritative customer data.
- Schema-validated tool arguments and responses.
- Evidence-based AI recommendations.
- Independent outcome verification.
- Reusable agent capabilities.
- No paid LLM APIs or cloud infrastructure.

## Current Project Status

| Parameter | Status |
|-----------|--------|
| Total Implementation Versions | 33 |
| Completed | 2 |
| In Progress | 1 |
| Pending | 30 |
| Current Version | V1.2 |
| Next Version | V1.3 |

## Current Limitations

- Financial recommendations are generated by a single LLM.
- Tool selection depends on model capabilities.
- The model may fail to invoke a required tool.
- Tool execution is limited to one execution round.
- Proposed EMI extraction is not independently verified.
- Invalid tool arguments currently terminate execution.
- Invalid structured responses currently terminate execution.
- Schema validation does not guarantee factual accuracy.
- The final explanation may misrepresent tool results.
- Comprehensive financial risk assessment is not implemented.
- Financial stress testing is not implemented.
- Independent recommendation verification is not implemented.
- Multi-agent orchestration is not implemented.
- RAG, MCP, A2A and Agent Skills are planned capabilities.
- Comprehensive financial guardrails are not implemented.

## Next Version

### V1.3 — Financial Risk Calculator and Simulation

Planned capabilities:

- Financial risk metrics
- Disposable income analysis
- Debt-to-income analysis
- Emergency savings analysis
- Financial stress testing
- Income reduction scenarios
- Expense increase scenarios
- Unexpected financial expense scenarios
- Counterfactual simulation
- Deterministic financial risk classification

## Disclaimer

This project is an educational proof of concept using
synthetic financial data and illustrative financial policies.

It is not intended for production banking, regulatory compliance,
actual lending decisions or real-world financial advice.