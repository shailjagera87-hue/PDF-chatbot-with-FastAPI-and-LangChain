# app/main.py

from fastapi import FastAPI
from app.routes.chat import router

app = FastAPI(title="PDF Chatbot API")

app.include_router(router)