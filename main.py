import json
from pathlib import Path
from src.financial_agent import FinancialAgent
from src.policy_rag import PolicyRAG
from src.guardian_agent import GuardianAgent

customers = json.loads(
    Path("data/customers.json").read_text()
)

rag = PolicyRAG()
rag.ingest()

agent = FinancialAgent(policy_rag=rag)
guardian = GuardianAgent(policy_rag=rag)

customer_id = input(
    "Customer ID (C001/C002/C003)"
).strip()

if customer_id not in customers:
    raise SystemExit("Customer not found")

request = input("Financial request: ")

recommendation = agent.recommend(
    customers[customer_id],
    request
)

print("\nFinancial recommendations: \n")
print(recommendation.model_dump_json(indent=2))

proposed_emi = float(input("\nEnter proposed monthly EMI: "))

decision = guardian.verify(
    customer=customers[customer_id],
    request=request,
    recommendation=recommendation,
    proposed_emi=proposed_emi
)

print("\nGuardian Decision")
print(decision.model_dump_json(indent=2))


