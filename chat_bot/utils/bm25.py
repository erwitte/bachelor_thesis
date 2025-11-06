from llama_index.retrievers.bm25 import BM25Retriever
import Stemmer
from llama_index.core.schema import TextNode
from utils.knowledge_database import load_slack_documents_from_db, load_confluence_documents_from_db


slack_bm25_retriever = None
confluence_bm25_retriever = None

TOP_K = 5

async def set_up_bm25():
    await set_up_slack_bm25()
    await set_up_confluence_bm25()

async def set_up_slack_bm25():
    global slack_bm25_retriever

    slack_documents = await load_slack_documents_from_db()
    slack_nodes = []
    for entry in slack_documents:
        node = TextNode(
            text=entry["question"] + " : " + entry["answer"],
            id_=entry['id'],
        )
        slack_nodes.append(node)
    
    slack_bm25_retriever = BM25Retriever.from_defaults(
        nodes=slack_nodes,
        similarity_top_k=TOP_K,
        stemmer=Stemmer.Stemmer("german"),
        language="german",
    )

async def set_up_confluence_bm25():
    global confluence_bm25_retriever

    confluence_documents = await load_confluence_documents_from_db()
    confluence_nodes = []
    for entry in confluence_documents:
        node = TextNode(
            text=entry["text"],
            id_=entry['id'],
        )
        confluence_nodes.append(node)
    
    confluence_bm25_retriever = BM25Retriever.from_defaults(
        nodes=confluence_nodes,
        similarity_top_k=TOP_K,
        stemmer=Stemmer.Stemmer("german"),
        language="german",
    )

async def get_slack_bm25_retrieved(query: str) -> list:
    global slack_bm25_retriever
    retrieved_nodes = slack_bm25_retriever.retrieve(query)
    answers = [row.text for row in retrieved_nodes]
    return answers

async def get_confluence_bm25_retrieved(query: str) -> list:
    global confluence_bm25_retriever
    retrieved_nodes = confluence_bm25_retriever.retrieve(query)
    texts = [row.text for row in retrieved_nodes]
    return texts
