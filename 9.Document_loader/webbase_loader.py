from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatOpenAI()


prompt = PromptTemplate(
    template = 'Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question', 'text']
)

parser = StrOutputParser()

url = 'https://www.reliancedigital.in/product/apple-mc7x4hna-macbook-air-13-8-core-apple-m2-chip16-gb256-gb-ssdmac-os-sequoialiquid-retina-3446-cm-136-inch-midnight-m2x3bq-8698543?region_id=RDHD19&gad_source=1&gad_campaignid=22588550545&gbraid=0AAAAADthdYlcuPJ9_2wrfAxIilg5I3PUU&gclid=Cj0KCQjwn8XFBhCxARIsAMyH8BusXNoC6JTBNNttDqm2Su-8lwGispG7T_ax5LAjaQ1VOCeLoxyN2GMaAiqIEALw_wcB'

loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt |model |parser

print(chain.invoke({'question': 'What is the product we are talking about ?', 'text':docs[0].page_content}))

# print (len(docs))

# print(docs[0].page_content)