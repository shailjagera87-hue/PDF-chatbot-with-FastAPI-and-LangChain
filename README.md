📄 PDF Chatbot (RAG) using FastAPI + LangChain + Gemini
🚀 Overview

This project is a PDF-based Question Answering chatbot that allows users to upload documents and ask questions from them.

It uses a Retrieval-Augmented Generation (RAG) pipeline powered by:

LangChain for orchestration
FAISS for vector similarity search
HuggingFace Embeddings for semantic encoding
Google Gemini API for answer generation
FastAPI for backend APIs

🧠 How It Works
📥 PDF is loaded and parsed
✂️ Text is split into chunks
🔎 Chunks are converted into embeddings
🗂 Stored in FAISS vector database
❓ User query is embedded and matched
🤖 Gemini generates a context-aware answer

🛠 Tech Stack
Backend: FastAPI
LLM: Google Gemini
Framework: LangChain
Vector DB: FAISS
Embeddings: HuggingFace

📁 Project Structure
app/
├── main.py
├── core/
│   └── config.py
├── api/
│   └── chat.py
├── models/
│   └── query.py
├── services/
│   ├── ingestion/
│   │   ├── pdf_loader.py
│   │   ├── chunker.py
│   │   └── pipeline.py
│   ├── retrieval/
│   │   └── retriever.py
│   ├── embeddings/
│   │   └── hf_embeddings.py
│   ├── vectorstores/
│   │   └── faiss_store.py
│   └── llm/
│       └── gemini.py
├── db/
│   └── index/
└── scripts/
    └── ingest.py
    
⚙️ Installation
1. Clone the repository
git clone https://github.com/your-username/pdf-chatbot.git
cd pdf-chatbot
2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3. Install dependencies
pip install -r requirements.txt
🔑 Environment Variables

Create a .env file in root:

GOOGLE_API_KEY=your_gemini_api_key
📥 Ingest PDF Data

Run the ingestion script to process and store embeddings:

python app/scripts/ingest.py
▶️ Run the Server
uvicorn app.main:app --reload

Server will start at:

http://127.0.0.1:8000
📡 API Usage
Chat Endpoint

POST /chat

Request Body:
{
  "query": "What is this document about?"
}
Response:
{
  "answer": "This document discusses..."
}
🧪 Example Workflow
Add your PDF to project
Run ingestion script
Start FastAPI server
Send query via Postman / frontend
Get AI-generated answer
🚀 Future Improvements
💬 Chat history (memory)
📄 Multi-PDF support
🌐 Frontend UI (React / Next.js)
☁️ Cloud deployment (AWS/GCP)
🔄 Streaming responses
🔍 Hybrid search (BM25 + vector)
🤝 Contributing

Contributions are welcome! Feel free to fork this repo and submit a PR.

📜 License

This project is licensed under the MIT License.