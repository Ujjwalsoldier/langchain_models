from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

# llm=HuggingFaceEndpoint(

#     repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
#     task="text-generation",
#     api_key=os.getenv("HUGGINGFACEHUB_API_TOKEN")   
# )

llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-alpha",
    task="text-generation",
    model_kwargs={"api_key": os.getenv("HUGGINGFACEHUB_API_TOKEN")}
)


model= ChatHuggingFace(llm=llm)

result=model.invoke("what is the capital of india")
print(result.content)