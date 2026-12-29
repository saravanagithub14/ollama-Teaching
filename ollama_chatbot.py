from ollama import chat  # chat() sends messages to a local model

messages = []  # the whole conversation, so the model can remember it

while True:  # keep chatting until the user types exit
    question = input("You: ")  # wait for the user to type something
    if question == "exit":  # check if the user wants to stop
        break  # leave the loop, which ends the program

    messages.append({"role": "user", "content": question})  # add the question to the conversation
    response = chat(model="llama3.2", messages=messages)  # send the whole conversation to the model
    answer = response.message.content  # get only the text of the reply
    messages.append({"role": "assistant", "content": answer})  # add the reply, so it is remembered next time

    print("Assistant:", answer)  # show the reply
