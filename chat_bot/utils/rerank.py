from rerankers import Reranker

# source: https://www.youtube.com/watch?v=cKI7yjxW87Q
reranker = Reranker(
    model_name="cross-encoder/mmarco-mMiniLMv2-L12-H384-v1",
    model_type="cross-encoder",
)

# reranks documents for relevance based on the query
def rerank_documents(query: str, retrieved_docs_texts: list) -> list:
    scores = reranker.rank(
        query=query,
        docs=retrieved_docs_texts,
    )
    return [document.text for document in scores.results[:5]]


