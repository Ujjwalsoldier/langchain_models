from langchain_openai import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.schema import Document
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


doc1 = Document(
    page_content = "Virat Kohli is one of the most successful and consistent batsman in IPL history . Known for his aggressive batting style ",
    meatdata = {"team ": "Royal challengers banglore "}
)

doc2 = Document(
    page_content = "Rohit Sharma is the most successful IPL captain with multiple titles. Famous for his elegant batting and leadership skills.",
    metadata = {"team": "Mumbai Indians"}
)

doc3 = Document(
    page_content = "MS Dhoni is regarded as one of the best captains in IPL history. Known for his finishing abilities and calm presence under pressure.",
    metadata = {"team": "Chennai Super Kings"}
)

doc4 = Document(
    page_content = "Jasprit Bumrah is a world-class bowler in IPL, famous for his deadly yorkers and ability to bowl in the death overs.",
    metadata = {"team": "Mumbai Indians"}
)

doc5 = Document(
    page_content = "Ravindra Jadeja is an all-rounder who contributes with both bat and ball in IPL. Known for his quick fielding and match-winning performances.",
    metadata = {"team": "Chennai Super Kings", "role": "All-Rounder"}
)

docs = [doc1, doc2, doc3, doc4, doc5]

vector_store = Chroma(
    embedding_function=OpenAIEmbeddings(),
    persist_directory='11.VECTOR_STORE/croma_db_dir',
    collection_name = 'sample'
)


#add documents
doc_id =vector_store.add_documents(docs)

for i, doc_id in enumerate(doc_id, start=1):
    print(f"doc{i}={doc_id}")


#vew documents 
view = vector_store.get(include=['embeddings','documents','metadatas'])

#search documents
serach = vector_store.similarity_search(
    query = 'who among these are a bowler ?',
    k=1
)

#search with simalarity score
score = vector_store.similarity_search_with_score(
    query = 'who among these are bowler ?',
    k=2
)

#metadata filtering 
filtering = vector_store.similarity_search_with_score(
    query = '',
    filter={'team':'chennai super kings '}
)

#update document
updated_doc1 = Document(
    page_content = "Virat Kohli is the highest run-scorer in IPL history, admired for his intense passion, fitness, and ability to chase down big targets under pressure.",
    meatdata = {"team ": "Royal challengers banglore "}
)

vector_store.update_document(document_id='75d029c9-5594-44c2-967d-7e0c5468b822',document=updated_doc1)

#delete document
vector_store.delete(id='75d029c9-5594-44c2-967d-7e0c5468b822')






