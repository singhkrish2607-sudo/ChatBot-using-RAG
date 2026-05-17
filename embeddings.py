"""
embeddings.py

In this RAG project, OpenAI handles embeddings automatically when you
upload files to a Vector Store. You don't need to call an embedding
model manually — OpenAI indexes the document chunks and stores the
vectors for you.

This file is kept here for clarity and future extension (e.g., if you
want to embed custom text snippets directly).
"""

from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def embed_text(text: str, model: str = "text-embedding-3-small") -> list:
    """
    Optional: manually generate an embedding for a single string.
    Useful if you ever want to compare similarity outside of a vector store.
    """
    response = client.embeddings.create(input=text, model=model)
    return response.data[0].embedding