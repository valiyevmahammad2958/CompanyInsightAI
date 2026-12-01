from llm import stream_llm

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    },
    {
        "role": "user",
        "content": "Explain machine learning in 200 words."
    }
]

print("\nGenerating response...\n")

stream_llm(messages)

print("\n\nGeneration completed.")