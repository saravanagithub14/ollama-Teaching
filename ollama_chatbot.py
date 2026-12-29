from ollama import chat

messages = []  # the whole conversation, so the model can remember it

while True:
    question = input("You: ")
    if question == "exit":
        break

    messages.append({"role": "user", "content": question})
    response = chat(model="llama3.2", messages=messages)
    answer = response.message.content
    messages.append({"role": "assistant", "content": answer})

    print("Assistant:", answer)
