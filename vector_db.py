# SAP HANA Vector Data Base 

import os

from dotenv import load_dotenv
from hdbcli import dbapi

import os
from dotenv import load_dotenv
from hdbcli import dbapi

# LangChain-related imports
from langchain_openai import OpenAIEmbeddings
from langchain_hana import HanaDB
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

load_dotenv()

connection = dbapi.connect(
    address="",
    port="",                       
    user="",
    password="",
    encrypt=True,                   
    sslValidateCertificate=False,  
    autocommit=True,
)

from llm_commons.langchain.proxy import init_llm
from langchain.schema.messages import HumanMessage
from gen_ai_hub.proxy.langchain.openai import init_chat_model as init_openai_chat_model
from llm_commons.proxy.base import get_proxy_client
from llm_commons.proxy.openai import OpenAI
from llm_commons.langchain.proxy import init_embedding_model, init_llm
import os
from gen_ai_hub.proxy.langchain.google_vertexai import init_chat_model as init_google_chat_model
from dotenv import load_dotenv
load_dotenv()

connection = dbapi.connect(
    address="",
    port="",                       
    user="",
    password="",
    encrypt=True,                   
    sslValidateCertificate=False,  
    autocommit=True,
)


from llm_commons.langchain.proxy import init_llm
from langchain.schema.messages import HumanMessage
from gen_ai_hub.proxy.langchain.openai import init_chat_model as init_openai_chat_model
from llm_commons.proxy.base import get_proxy_client
from llm_commons.proxy.openai import OpenAI
from llm_commons.langchain.proxy import init_embedding_model, init_llm
import os
from gen_ai_hub.proxy.langchain.google_vertexai import init_chat_model as init_google_chat_model
from dotenv import load_dotenv
load_dotenv()

base_url = ""
auth_url = ""
proxy_client = get_proxy_client(
    proxy_version="gen-ai-hub",
    base_url=base_url,
    auth_url=auth_url,
    client_id="",
    client_secret="",
)


embeddings = init_embedding_model("text-embedding-ada-002", proxy_client=proxy_client)
 

from langchain_hana import HanaDB

db = HanaDB(
    embedding=embeddings, connection=connection, table_name="VECTOR_EMBEDDINGS"
)

sample_documents = [
    Document(
        page_content="""
        SAP HANA is a modern data platform designed for real-time analytics and application development. 
        The SAP HANA Cloud Vector Engine stores vectors (embeddings) and performs vector search 
        operations, such as k-nearest neighbor (KNN) search and radius search, directly within the database. 
        It is a core component for deploying enterprise RAG applications on a reliable foundation.
        """,
        metadata={"source": "hana_rag_whitepaper.pdf"}
    ),
    Document(
        page_content="""
        LangChain is an open-source framework designed to simplify the creation of applications 
        using large language models (LLMs). It provides tools for chaining LLM calls, managing 
        prompts, and integrating with external data sources like vector databases, databases, and APIs.
        This framework facilitates the entire RAG pipeline from ingestion to final generation.
        """,
        metadata={"source": "langchain_overview.txt"}
    ),
]
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
split_documents = text_splitter.split_documents(sample_documents)
print(f"Split {len(documents)} document(s) into {len(split_documents)} chunks.")

db.add_documents(split_documents)


query = ""
docs = db.similarity_search(query, k=2)

for doc in docs:
    print("-" * 80)
    print(doc.page_content)