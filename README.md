LangChain Models

A comprehensive and modular collection of Python scripts and examples using LangChain for building Generative AI applications. This project includes examples for LLMs, text splitting, vector stores, retrievers, and agents. Designed for learning, experimentation, and building real-world AI workflows.

Features

Work with Large Language Models (LLMs)

Split large documents into smaller chunks for processing

Implement Vector Stores for semantic search

Use Retrievers for knowledge retrieval (MQR, Wikipedia, vector-based)

Build Agents for automated reasoning and tasks

Ready-to-run examples combining multiple LangChain modules

Tech Stack
Tool	Purpose
Python 3.9+	Programming language
LangChain	Framework for LLMs and agents
OpenAI API	LLM integration
Vector DBs (FAISS, Chroma, etc.)	Semantic search & storage
Pydantic	Data validation
SQLAlchemy (optional)	If integrating a database for embeddings
Uvicorn/FastAPI (optional)	For API exposure of models
Project Structure
langchain_models/
├── 1.LLMs/
│   └── example_llm.py        # Examples of interacting with LLMs
├── 10.Text_Splitters/
│   └── text_split_example.py # Demonstrates splitting documents
├── 11.Vector_Stores/
│   └── vector_store_example.py # Shows vector DB integration
├── 12.Retrievers/
│   └── retriever_example.py  # Different retrievers in action
├── 13.Agents/
│   └── agent_example.py      # Automated task/agent examples
├── 14.Examples/
│   └── end_to_end.py         # Full workflow combining modules
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation

Installation
# Clone the repository
git clone https://github.com/Ujjwalsoldier/langchain_models.git
cd langchain_models

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

Usage

Each module contains examples to quickly get started:

# Run an example LLM script
cd 1.LLMs
python example_llm.py

# Run a text splitter example
cd 10.Text_Splitters
python text_split_example.py

# Run a retriever example
cd 12.Retrievers
python retriever_example.py

# Run a full workflow example
cd 14.Examples
python end_to_end.py

Contributing

Contributions are welcome! You can:

Add new LLM integrations

Implement new text splitters or retrievers

Share end-to-end workflow examples

Please open a PR or raise an issue for discussion.
