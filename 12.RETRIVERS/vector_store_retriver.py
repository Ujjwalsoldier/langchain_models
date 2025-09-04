from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

#Steps1 source documents 

documents = [
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="Chroma is a popular vector database for storing and retrieving embeddings."),
    Document(page_content="OpenAI provides powerful language models that can be integrated with LangChain."),
    Document(page_content="Retrievers help in fetching the most relevant documents for a given query in LangChain.")
]

#step2 Initialize embedding model
embedding_model = OpenAIEmbeddings()

#step3 create chroma vector store in memory 
vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="my_collection"
)

#step4 convert vectorstore into a retriver
retriver = vectorstore.as_retriever(search_kwargs={"k":2})

query = "what is chroma userd for ?"
result= retriver.invoke(query)

for i, doc in enumerate(result):
    print(f"\n---Result {i+1}---")
    print(doc.page_content)