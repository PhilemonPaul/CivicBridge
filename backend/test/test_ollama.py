import ollama

response=ollama.chat(
    model="qwen:4b",
    messages=[
        {
            "role":"user",
            "content": "Explain this citizen complaint in one sentence: My pension has not been credited for three months."
        }
    ]
)
print(response.message.content)