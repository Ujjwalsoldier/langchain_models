from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence , RunnableParallel, RunnableLambda,RunnablePassthrough

load_dotenv()

def word_count(text):
    return len(text.split())

model = ChatOpenAI()

prompt = PromptTemplate(
    template = 'Write as joke about {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

#gen joke
joke_gen_chain = RunnableSequence(prompt, model, parser)

#parllel chain
parllel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'word_count':RunnableLambda(word_count)
})

final_chain= RunnableSequence(joke_gen_chain,parllel_chain)

result = final_chain.invoke({'topic' : 'AI'})

final_result = """{} \n word count - {}""".format(result['joke'],result['word_count'])

print(final_result)