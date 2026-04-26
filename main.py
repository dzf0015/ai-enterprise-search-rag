from fastapi import FastAPI
from rag_pipeline import answer_query

app = FastAPI(title="Enterprise AI Search RAG API")

@app.get("/")
def health_check():
    return {"status": "ok", "service": "Enterprise AI Search RAG"}

@app.get("/search")
def search(query: str):
    return answer_query(query)
