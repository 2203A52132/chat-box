from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

query = input("Ask a question: ")

results = db.similarity_search(query, k=5)

for i, r in enumerate(results, 1):
    print(f"\nResult {i}")
    print("Metadata:", r.metadata)
    print("Content:", r.page_content[:300])