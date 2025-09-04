# from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

# # chat templates 

# chat_template = ChatPromptTemplate([
#     ('system','you are a helpful customer support agent'),
#     MessagesPlaceholder(variable_name='chat_history'),
#     ('human','{query}')
# ])

# chat_history = []
# # load chat history
# with open('4.Prompts/messge_placeholder.py') as f:
#     chat_history.extend(f.readlines())
# print(chat_history)

# # create prompt
# prompt=chat_template.invoke({'chat_history':chat_history,'query':'whaere is my refund'})
# print(prompt)


from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

chat_template = ChatPromptTemplate([
    ("system", "You are a helpful customer support agent"),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])

# Proper chat history
chat_history = [
    HumanMessage(content="Hi, I ordered a product."),
    AIMessage(content="Sure, can you share order ID?"),
    HumanMessage(content="I want to know where my refund is.")
]

# New query
prompt = chat_template.invoke({
    "chat_history": chat_history,
    "query": "Please resolve my issue"
})

print(prompt)
