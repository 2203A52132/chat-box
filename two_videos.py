from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

video_a = input("Enter Video A ID: ")
video_b = input("Enter Video B ID: ")

transcript_a = YouTubeTranscriptApi().fetch(video_a)
transcript_b = YouTubeTranscriptApi().fetch(video_b)

text_a = " ".join([item.text for item in transcript_a])
text_b = " ".join([item.text for item in transcript_b])

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs_a = splitter.create_documents(
    [text_a],
    metadatas=[{"video_id": "A"}]
)

docs_b = splitter.create_documents(
    [text_b],
    metadatas=[{"video_id": "B"}]
)

all_docs = docs_a + docs_b

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma.from_documents(
    all_docs,
    embeddings,
    persist_directory="./chroma_db"
)

print("Both videos stored successfully!")