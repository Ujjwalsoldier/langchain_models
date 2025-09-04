from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.messages import SystemMessage,HumanMessage, AIMessage

load_dotenv()

model = ChatOpenAI()

chat_history=[
    SystemMessage(content='you are a helpul AI assistant')
]

while True:
    user_input = input('you :')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI:",result.content)

print(chat_history)