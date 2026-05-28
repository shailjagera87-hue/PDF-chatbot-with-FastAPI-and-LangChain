from app.services.pdf_service import load_pdf
from app.services.chunk_service import chunk_text
from app.db.vector_store import create_vector_store

path="C:\\Users\\Shailja\\OneDrive\\Desktop\\Task 1\\app\\research.pdf"

chunks=chunk_text(load_pdf(path)[0].page_content)
create_vector_store(chunks)
print("PDF processed and vector store created successfully.")