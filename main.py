import json
from pathlib import Path
from src.financial_agent import FinancialAgent
from src.policy_rag import PolicyRAG

customers = json.loads(
    Path("data/customers.json").read_text()
)

rag = PolicyRAG()
rag.ingest()

agent = FinancialAgent(policy_rag=rag)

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

