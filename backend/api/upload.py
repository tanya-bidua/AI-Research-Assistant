from fastapi import APIRouter, UploadFile, File
import shutil
import os

from services.parser import extract_text
from services.chunker import chunk_text
from services.embedding import get_embeddings
from services.vectordb import store_chunks

router = APIRouter()

UPLOAD_FOLDER = "../uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    if os.path.exists(file_path):
        return {
            "message": f"{file.filename} already uploaded."
        }

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)

    chunks = chunk_text(text)

    embeddings = get_embeddings(chunks)

    store_chunks(
        chunks,
        embeddings,
        file.filename
    )

    return {
        "message": "PDF processed successfully",
        "chunks": len(chunks)
    }