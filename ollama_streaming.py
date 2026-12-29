from ollama import chat

question = input("Ask a question: ")

stream = chat(
    model="llama3.2",
    messages=[{"role": "user", "content": question}],
    stream=True,  # send the answer in small pieces
)

for chunk in stream:
    print(chunk.message.content, end="", flush=True)  # show each piece right away
