from sentence_transformers import SentenceTransformer

def get_embeddings(texts):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model.encode(texts)
