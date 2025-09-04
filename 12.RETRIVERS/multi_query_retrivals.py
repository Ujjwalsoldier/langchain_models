from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.retrievers.multi_query import MultiQueryRetriever

load_dotenv()

model = ChatOpenAI()


# relevant health & wellness documents
all_docs = [
    Document(
        page_content="Regular walking boosts heart health and can reduce symptoms of depression.", 
        metadata={"source": "H1"}
    ),
    Document(
        page_content="Drinking enough water throughout the day helps maintain energy levels and supports digestion.", 
        metadata={"source": "H2"}
    ),
    Document(
        page_content="Meditation and mindfulness practices improve mental clarity and reduce stress.", 
        metadata={"source": "H3"}
    ),
     Document(
        page_content="Solar energy is a renewable source of power that reduces dependence on fossil fuels.", 
        metadata={"source": "H4"}
    ),
    Document(
        page_content="Python emphasizes code readability and simplicity, making it easier to learn and maintain.", 
        metadata={"source": "H5"}
    ),
    Document(
        page_content="Photosynthesis enables plants to convert sunlight into energy, producing oxygen as a byproduct.", 
        metadata={"source": "H6"}
    ),
    Document(
        page_content="The FIFA World Cup is the most prestigious tournament in international football, held every four years.", 
        metadata={"source": "H7"}
    ),
    Document(
        page_content="A black hole is a region in space where gravity is so strong that nothing, not even light, can escape.", 
        metadata={"source": "H8"}
    )
]

#initailaize OPENAI embedding 
embedding_model = OpenAIEmbeddings()

#create FAISS vector store
vectorstore = FAISS.from_documents(documents=all_docs,embedding=embedding_model)

#create retrivals 
similarity_retrievers = vectorstore.as_retriever(search_type = 'similarity', search_kwargs={"k":5})


multiquery_retriver= MultiQueryRetriever.from_llm(
    retriever=vectorstore.as_retriever(search_kwargs={"k":5}),
    llm= model 
)

#query
query = "How to improve energy level and maintain balence ?"

#Retrieve results
similarity_result = similarity_retrievers.invoke(query)
multiquery_result = multiquery_retriver.invoke(query)

for i ,doc in enumerate(similarity_result):
    print(f"\n---Result {i+1}---")
    print(doc.page_content)

print("*"*140)

for i,doc in enumerate(multiquery_result):
    print(f"\n---Result {i+1}---")
    print(doc.page_content)
