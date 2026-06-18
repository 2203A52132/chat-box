from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

results = db.similarity_search(
    "What is this song about?",
    k=2
)

for i, result in enumerate(results, 1):
    print(f"\nResult {i}:")
    print(result.page_content)