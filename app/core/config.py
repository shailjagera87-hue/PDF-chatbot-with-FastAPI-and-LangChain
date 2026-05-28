import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    MODEL_NAME = os.getenv("MODEL_NAME")
    TOP_K = int(os.getenv("TOP_K", 3))
    MAX_INPUT_LENGTH = int(os.getenv("MAX_INPUT_LENGTH", 512))
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    BACKEND_URL = os.getenv("BACKEND_URL")
    HF_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
    EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME","all-MiniLM-L6-v2")

settings = Settings()