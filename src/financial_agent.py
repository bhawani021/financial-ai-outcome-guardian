import json
import ollama

SYSTEM_PROMPT = """
You are a simulated Banking financial recommendation agent

Analyse the customer financial profile and request.

Provide
- Financial Recommendation
- Estimated financial impact
- Reasoning
- Potential risks

Do not invent missing financial information.
State assumptions explicitly
This is an educational simulation.
"""


class FinancialAgent:

    def __init__(self, model="llama3.2:3b"):
        self.model = model

    def recommend(self, customer, request):
        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": (
                        f"customer profile: {json.dumps(customer)}\n"
                        f"Request: {request}"
                    )
                }
            ],
            options={"temperature": 0.2}
        )

        return response.message.content
