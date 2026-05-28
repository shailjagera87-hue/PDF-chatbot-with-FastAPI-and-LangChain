import os
import pickle
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from app.core.config import settings

VECTOR_PATH = "vector_store.pkl"

def create_vector_store(chunks):
    embedding_model = HuggingFaceEmbeddings(
        model_name=settings.EMBEDDING_MODEL_NAME
    )

    vector_store = FAISS.from_documents(chunks, embedding_model)

    # SAVE IT
    with open(VECTOR_PATH, "wb") as f:
        pickle.dump(vector_store, f)

    return vector_store


def load_vector_store():
    if not os.path.exists(VECTOR_PATH):
        raise Exception("Vector store not found. Run ingest first.")

    with open(VECTOR_PATH, "rb") as f:
        return pickle.load(f)