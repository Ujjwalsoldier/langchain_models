from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser , JsonOutputParser

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-alpha",
    task="text-generation",
    model_kwargs={"api_key": os.getenv("HUGGINGFACEHUB_API_TOKEN")}
)

model= ChatHuggingFace(llm=llm)

parser = JsonOutputParser()

template = PromptTemplate(
    template = 'Give me the name , age and city of fictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction' : parser.get_format_instructions()}
)

prompts = template.format()

result=model.invoke(prompts)
# print(result)
final_result=parser.parse(result.content)
print(type(final_result))
print(final_result['name'])

