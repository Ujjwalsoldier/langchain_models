from langchain.schema.runnable import RunnableLambda

def word_counnter(text):
    return len(text.split())

runnable_word_counter = RunnableLambda(word_counnter)

print(runnable_word_counter.invoke(" how are you UJJWAL ADITYA ?"))