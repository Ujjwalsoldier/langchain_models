from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence , RunnableParallel

load_dotenv() 

prompt1 = PromptTemplate(
    template='Generate a tweet about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a Linkedin about {topic}',
    input_variables=['topic']
)

model = ChatOpenAI()

parser = StrOutputParser()

parllel_chain = RunnableParallel({
    'tweet':RunnableSequence(prompt1, model , parser),
    'Linkedin':RunnableSequence(prompt2, model , parser)
})

result=parllel_chain.invoke({'topic':'AI'})
print(result)