from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai.embeddings import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

text_splitter = SemanticChunker(
    OpenAIEmbeddings(),breakpoint_threshold_type = 'standard_deviation',
    breakpoint_threshold_amount= 1
)

sample = """
Farmers are the backbone of rural economies, working tirelessly to grow crops that feed millions.
They depend heavily on the monsoon and face challenges like low prices and rising input costs.
Despite hardships, many farmers are adopting modern techniques to improve productivity.
The Indian Premier League is one of the biggest cricket tournaments in the world.
It attracts international players, massive sponsorships, and millions of viewers every season.
Exciting matches, high scores, and nail-biting finishes make IPL a global cricketing spectacle.

"""

docs = text_splitter.create_documents([sample])