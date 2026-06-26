import chromadb
import uuid

client = chromadb.PersistentClient(path="../chroma_db")

collection = client.get_or_create_collection(
    name="research_papers"
)


def store_chunks(chunks, embeddings, filename):

    ids = [str(uuid.uuid4()) for _ in chunks]

    documents = [chunk["text"] for chunk in chunks]

    metadatas = [
        {
            "filename": filename,
            "page": chunk["page"],
            "chunk_number": i
        }
        for i, chunk in enumerate(chunks)
    ]

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )