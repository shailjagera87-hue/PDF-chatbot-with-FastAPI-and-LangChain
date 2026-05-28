from langchain_community.embeddings import HuggingFaceEmbeddings
from app.core.config import settings

embedding_model = HuggingFaceEmbeddings(
    model_name=settings.EMBEDDING_MODEL_NAME,
    model_kwargs={"device": "cpu"}
)

def create_embeddings(texts):
    return embedding_model.embed_documents(texts)