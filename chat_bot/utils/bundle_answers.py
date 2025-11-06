from utils.bm25 import get_confluence_bm25_retrieved, get_slack_bm25_retrieved
from utils.knowledge_database import find_similar_questions_slack, find_text_confluence, get_images
from utils.rerank import rerank_documents

async def get_slack_answers(question: str) -> str:
    slack_bm25 = await get_slack_bm25_retrieved(question)
    slack_embedded = await find_similar_questions_slack(question)

    return [*slack_bm25, *slack_embedded]

async def get_confluence_texts(question: str) -> str:
    confluence_bm25 = await get_confluence_bm25_retrieved(question)
    confluence_embedded = await find_text_confluence(question)

    return [*confluence_bm25, *confluence_embedded]

async def get_reranked_retrieved_data(query: str) -> str:
    slack_answers = await get_slack_answers(query)
    confluence_texts = await get_confluence_texts(query)

    # combine the results from both sources, omitting duplicates
    combinded_results = set()
    combinded_results.update(slack_answers)
    combinded_results.update(confluence_texts)

    reranked_results = rerank_documents(query, combinded_results)

    # only return the top 5 results
    images = await get_images(reranked_results)
    return reranked_results, images

async def get_retrieved_data(query: str) -> str:
    slack_answers = await get_slack_answers(query)
    confluence_texts = await get_confluence_texts(query)

    # combine the results from both sources, omitting duplicates
    combinded_results = set()
    combinded_results.update(slack_answers)
    combinded_results.update(confluence_texts)

    return combinded_results
