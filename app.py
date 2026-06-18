from fastapi import FastAPI
from pydantic import BaseModel

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OpenRouter Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# ChromaDB
db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return {
        "message": "Social Media RAG Chatbot API Running"
    }

@app.post("/chat")
def chat(data: Question):

    # Retrieve relevant chunks
    results = db.similarity_search(data.question, k=3)

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{data.question}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.choices[0].message.content

    return {
        "question": data.question,
        "answer": answer,
        "context_used": context
    }