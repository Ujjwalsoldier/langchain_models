from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

documents = [
    # Existing docs
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="Chroma is a popular vector database for storing and retrieving embeddings."),
    Document(page_content="OpenAI provides powerful language models that can be integrated with LangChain."),
    Document(page_content="Retrievers help in fetching the most relevant documents for a given query in LangChain."),
    Document(page_content="LangChain provides modular components like retrievers, chains, and memory for scalable AI apps."),
    Document(page_content="Chroma offers features like persistent storage, filtering, and similarity search for embeddings."),
    Document(page_content="OpenAI models can be fine-tuned and combined with LangChain tools for domain-specific tasks."),
    Document(page_content="Retrievers can work with vectorstores to find documents using semantic similarity search."),
    Document(page_content="MMR, or Max Marginal Relevance, helps improve retrieval by balancing relevance and diversity of results."),
    Document(page_content="Embeddings are numerical representations of text that capture semantic meaning for search and clustering."),
    Document(page_content="Vectorstores like Chroma, FAISS, and Pinecone are used to store and query embeddings efficiently.")
]

#initialize openai embedding
embedding_model = OpenAIEmbeddings()

#create faiss vector store from documents
vectorstore = FAISS.from_documents(
    documents=documents ,
    embedding=embedding_model
)

#enable MMR in the retriever
retriever= vectorstore.as_retriever(
    search_type = 'mmr',              #<--- enables mmr
    search_kwargs={'k':3,"lambda_mult":1} #lambda_mult = relevence -diversity balence try to be b/w 0-1
)

query = "what is langchain"
results = retriever.invoke(query)

for i ,doc in enumerate(results):
    print(f"\n---result {i+1}---")
    print(doc.page_content)
