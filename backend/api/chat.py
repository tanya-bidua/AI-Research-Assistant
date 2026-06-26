from fastapi import APIRouter

from models.schemas import ChatRequest

from services.retriever import retrieve_documents
from services.llm import generate_answer

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):

    results = retrieve_documents(request.question)

    chunks = results["documents"][0]

    answer = generate_answer(
        request.question,
        chunks
    )

    return {
        "question": request.question,
        "answer": answer,
        "sources": results["metadatas"][0]
    }