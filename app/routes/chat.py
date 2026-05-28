from fastapi import APIRouter
from pydantic import BaseModel
from app.services.llm_service import get_llm
from app.db.vector_store import create_vector_store
from app.db.vector_store import load_vector_store

db = load_vector_store()   # MUST CALL FUNCTION

router = APIRouter()

# ✅ Request schema
class QueryRequest(BaseModel):
    query: str

# ✅ Load once (important)

llm = get_llm()

@router.post("/chat")
def chat(request: QueryRequest):
    docs = db.similarity_search(request.query, k=3)
    
    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
    Answer based only on the context below:

    {context}

    Question: {request.query}
    """

    response = llm.invoke(prompt)

    return {"answer": response.content}

