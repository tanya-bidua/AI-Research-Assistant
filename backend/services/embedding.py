from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embeddings(chunks):

    texts = [chunk["text"] for chunk in chunks]

    return model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=False
    )