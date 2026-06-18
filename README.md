\# Social Media RAG Chatbot



\## Overview



An AI-powered Retrieval-Augmented Generation (RAG) chatbot that extracts YouTube video transcripts, stores them in a vector database, retrieves relevant information using semantic search, and generates answers using an LLM.



\## Features



\* YouTube transcript extraction

\* Text chunking

\* HuggingFace embeddings

\* ChromaDB vector storage

\* Semantic search

\* FastAPI backend

\* OpenRouter LLM integration

\* HTML frontend chatbot



\## Tech Stack



\* Python

\* FastAPI

\* LangChain

\* ChromaDB

\* HuggingFace Embeddings

\* OpenRouter

\* HTML, JavaScript



\## Architecture



User Question

→ FastAPI

→ ChromaDB Retrieval

→ Relevant Context

→ OpenRouter LLM

→ AI Answer



\## Setup



1\. Clone repository

2\. Create virtual environment

3\. Install requirements



```bash

pip install -r requirements.txt

```



4\. Add API key to `.env`



```env

OPENROUTER\_API\_KEY=your\_key

```



5\. Run application



```bash

uvicorn app:app --reload

```



6\. Open `index.html`



\## Example Questions



\* What is Video A about?

\* Summarize the videos

\* Compare Video A and Video B



\## Author



AKKATI HRUDAI




