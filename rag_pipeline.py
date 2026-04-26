def answer_query(query: str) -> dict:
    """Starter placeholder for RAG pipeline.

    Production flow:
    1. Validate user and authorization.
    2. Retrieve relevant document chunks.
    3. Generate grounded answer with citations.
    4. Log query and response metadata.
    """
    return {
        "query": query,
        "answer": "Placeholder response. Connect vector search and LLM provider.",
        "sources": []
    }
