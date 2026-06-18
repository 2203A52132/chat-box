from dotenv import load_dotenv
import os
import time
from google import genai

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load API key
load_dotenv()

print("API Key Loaded:", os.getenv("GOOGLE_API_KEY") is not None)

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Load Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load ChromaDB
db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

# User Question
question = input("Ask a question: ")

# Retrieve relevant chunks
results = db.similarity_search(question, k=4)

context = "\n\n".join([r.page_content for r in results])

# Prompt
prompt = f"""
You are an AI assistant.

Answer the question using ONLY the provided context.

Context:
{context}

Question:
{question}
"""

# Generate Response
for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        print("\nAnswer:\n")
        print(response.text)
        break

    except Exception as e:
        print(f"\nAttempt {attempt + 1} failed:")
        print(e)

        if attempt < 2:
            print("Retrying in 10 seconds...")
            time.sleep(10)
        else:
            print("All retries failed.")