from langchain.llms import openai
from langchain.prompts import PromptTemplate

# initialize the LLM 
llm = openai(model_name='gpt-3.5-turbo', temperature=0.7)


# create a prompt template
prompt = PromptTemplate(
    input_variables=["topic"],
    template="suggest a catchy blog title about {topic}."
)

#Define the input 
topic= input('Enter a topic')

#Format the prompt manually using PromptTemplate
formatted_title = prompt.format(topic=topic)

#call llm directly
blog_title = llm.predict(formatted_title)

#print the output
print("Generated Blog Title:" , blog_title)


