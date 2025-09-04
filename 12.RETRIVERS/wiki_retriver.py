from langchain_community.retrievers import WikipediaRetriever

#initialize the retriver
retriver = WikipediaRetriever(top_k_results=2 , lang='en')

#define query
query = 'the geopolitical history of india and pakistan from the perspective of a chinese'

#Get relevent wikipedia documents
docs = retriver.invoke(query)


#print retrived content 

for i,doc in enumerate(docs):
    print(f"\n--- Result {i+1}---")
    print(f"Content:\n{doc.page_content}...") #trucate for display

    