from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

video_id = input("Enter YouTube Video ID: ")

transcript = YouTubeTranscriptApi().fetch(video_id)

text = " ".join([item.text for item in transcript])

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.create_documents(
    [text],
    metadatas=[{"video_id": "A"}]
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma.from_documents(
    docs,
    embeddings,
    persist_directory="./chroma_db"
)

print("Transcript stored successfully!")