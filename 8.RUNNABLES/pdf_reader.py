from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.llms import openai

#load the document

loader = TextLoader("doc.txt")
documents = loader.load()

#split the text into smaller chunks 
text_splitter = RecursiveCharacterTextSplitter(chunks_size=500 , chunks_overlap=50)
docs= text_splitter.split_documents(documents)

#convert text into embedding and store in FAISS
vectorstores= FAISS.from_dcuments(docs, OpenAIEmbeddings())

#create a retreval (Fetches relevent documents )
retriever = vectorstores.as_retriever()

#mannually Retreve Relevent Documents (semantic search)
query = 'What are the key takeaway from the documents ?'
retrieved_docs = retriever.get_relevent_documents(query)

#combine Retrieved Text into a single Prompt 
retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])

#initiallize the LLm
llm = openai(model_name='gpt-3.5-turbo', temperature=0.7)

#manually pass Retrived Text to LLM 
prompt = f"Based on the following text , answer the question : {query}\n\n{retrieved_text}"
