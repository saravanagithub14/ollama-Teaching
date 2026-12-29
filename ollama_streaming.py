from ollama import chat  # chat() sends messages to a local model

question = input("Ask a question: ")  # wait for the user to type a question

stream = chat(
    model="llama3.2",  # the model that will answer
    messages=[{"role": "user", "content": question}],  # the question, sent as a user message
    stream=True,  # send the answer in small pieces
)

for chunk in stream:  # go through the pieces as they arrive
    print(chunk.message.content, end="", flush=True)  # end="" stays on one line, flush=True shows it right away
