from  langchain_openai import ChatOpenAI , OpenAIEmbeddings
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough,RunnableLambda
from langchain_core.output_parsers import StrOutputParser 

load_dotenv()
model = ChatOpenAI()

#INDEXING Document ingestion
# video_id = "pTaSDVz0gok"             #only the ID , not full url
video_id = "nAmC7SoVLd8"

try:
    #No care for language , this returns the "best one "
    #version method promlem 
    # transcript_list = YouTubeTranscriptApi.get_transcript(video_id,languages=["en"])
    transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=["en"])
    

    # fetch transcript
    # api = YouTubeTranscriptApi()   # object banao
    # transcript_list = api.fetch(video_id, languages=["en"])

     #Convert objects -> dict format
    transcript_dicts = [
        {"text": chunk.text, "start": chunk.start, "duration": chunk.duration}
        for chunk in transcript_list
    ]
    # print(transcript_dicts)

    # Flatten it to plain text using dicts
    transcript = " ".join(chunk["text"] for chunk in transcript_dicts)
    # print(transcript)


except TranscriptsDisabled:
    print("No caption available for this video .")

splitter = RecursiveCharacterTextSplitter(chunk_size =600,chunk_overlap=60 )   
chunk =  splitter.create_documents([transcript]) 
# print(len(chunk))

embedding = OpenAIEmbeddings(model="text-embedding-3-large")
vector_store = FAISS.from_documents(chunk,embedding)
# print(vector_store)
# print(list(vector_store.docstore._dict.keys()))
# ids = list(vector_store.docstore._dict.keys())[:6]
vector_store.get_by_ids(['8018bd24-503f-4bd0-b0fe-025cb3f54c70'])

retriver = vector_store.as_retriever(search_type='similarity', search_kwargs={"k":4})
result = retriver.invoke('what is finetuning')
# print(result)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.0)

prompt= PromptTemplate(
    template = """
    you are a helpful assistent.
    Answer ONLY from the provided transcript context.
    If the context is insufficient , just say you don't know

    {context}
    question:{question}
""",
input_variables=['context','question']
)

question = 'Is the topic of Google collab setup discussed in this video ? if yesyes then what was discussed'
retrieved_docs = retriver.invoke(question)
# print(retrieved_docs)

#context
context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])

final_prompt = prompt.format(context=context_text, question=question)
answer = llm.invoke(final_prompt)
# print(answer.content)

def format_docs(retrieved_docs):
    context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])
    return context_text

parllel_chain = RunnableParallel({
    'context' : retriver|RunnableLambda(format_docs),
    'question' : RunnablePassthrough()
})

parllel_chain.invoke('explain setup in ollama')

parser = StrOutputParser()

main_chain= parllel_chain|prompt|llm |parser

# results=main_chain.invoke("can you summrize the video ?")
results=main_chain.invoke("who is the Auther of this video ?")
print(results)

##################################################################################################################
##################################################################################################################

# from langchain_openai import ChatOpenAI, OpenAIEmbeddings
# from dotenv import load_dotenv
# from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.vectorstores import FAISS
# from langchain_core.prompts import PromptTemplate
# from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
# from langchain_core.output_parsers import StrOutputParser
# from langchain.memory import ConversationBufferMemory
# from langchain.chains import ConversationalRetrievalChain

# load_dotenv()

# # def load_transcript(video_id: str):
# #     try:
# #         api = YouTubeTranscriptApi()
# #         transcript_list = api.fetch(video_id, languages=["en"])

# #         transcript_dicts = [
# #             {"text": chunk["text"], "start": chunk["start"], "duration": chunk["duration"]}
# #             for chunk in transcript_list
# #         ]
# #         transcript = " ".join(chunk["text"] for chunk in transcript_dicts)
# #         return transcript
# #     except Exception as e:
# #         print(f"Error fetching transcript: {e}")
# #         return None

# def load_transcript(video_id: str):
#     """Fetch transcript text for a YouTube video (latest API)."""
#     try:
#         api = YouTubeTranscriptApi()
#         transcript_list = api.fetch(video_id, languages=["en"])

#         transcript_dicts = [
#             {"text": entry.text, "start": entry.start, "duration": entry.duration}
#             for entry in transcript_list
#         ]
#         transcript = " ".join(chunk["text"] for chunk in transcript_dicts)
#         return transcript
#     except Exception as e:
#         print(f"Error fetching transcript: {e}")
#         return None

# def build_vector_store(transcript: str):
#     """Create FAISS vector store from transcript."""
#     splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=60)
#     chunks = splitter.create_documents([transcript])

#     embedding = OpenAIEmbeddings(model="text-embedding-3-large")
#     vector_store = FAISS.from_documents(chunks, embedding)
#     return vector_store


# def build_chain(vector_store):
#     """Create main RAG chain."""
#     retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})
#     llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

#     prompt = PromptTemplate(
#         template="""
#         You are a helpful assistant.
#         Answer ONLY from the provided transcript context.
#         If the context is insufficient, just say you don't know.

#         {context}
#         Question: {question}
#         """,
#         input_variables=["context", "question"],
#     )


    
#     def format_docs(docs):
#         return "\n\n".join([doc.page_content for doc in docs])

#     parallel_chain = RunnableParallel({
#         "context": retriever | RunnableLambda(format_docs),
#         "question": RunnablePassthrough()
#     })

#     parser = StrOutputParser()
#     main_chain = parallel_chain | prompt | llm | parser
#     return main_chain


###################################$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$############################
#STREAMLIT
# import streamlit as st
# from RAG.rag_pipeline import load_transcript, build_vector_store, build_chain
# import sys, os


# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# st.set_page_config(page_title="YouTube RAG QnA", layout="wide")

# st.title("🎥 YouTube Video QnA with RAG")
# st.markdown("Ask questions about any YouTube video transcript!")

# # Input YouTube video ID
# video_id = st.text_input("Enter YouTube Video ID:", "")

# if video_id:
#     with st.spinner("Fetching transcript..."):
#         transcript = load_transcript(video_id)

#     if transcript:
#         st.success("Transcript loaded successfully!")
#         vector_store = build_vector_store(transcript)
#         chain = build_chain(vector_store)

#         # Question input
#         question = st.text_input("Ask your question about the video:")

#         if question:
#             with st.spinner("Generating answer..."):
#                 answer = chain.invoke(question)
#             st.markdown("### Answer:")
#             st.write(answer)
#     else:
#         st.error("Transcript not available for this video.")










