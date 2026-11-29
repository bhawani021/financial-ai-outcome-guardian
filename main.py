import ollama

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "What is financial risk? Answer is on sentence."
        }
    ]
)

print(response.message.content)