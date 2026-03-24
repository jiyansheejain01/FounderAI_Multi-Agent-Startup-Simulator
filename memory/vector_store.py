"""
vector_store.py
---------------
Persistent memory for each agent using ChromaDB.
Each agent gets its own collection so memories don't bleed across agents.
"""

import chromadb
from chromadb.config import Settings
import uuid
import os

# Persist to disk so memory survives restarts
CHROMA_PATH = os.path.join(os.path.dirname(__file__), "..", "chroma_db")


class MemoryStore:
    """
    ChromaDB-backed vector memory for an agent.
    Stores and retrieves semantically relevant past messages.
    """

    def __init__(self, collection_name: str):
        self.client = chromadb.PersistentClient(path=CHROMA_PATH)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def store(self, text: str, metadata: dict = None) -> None:
        """Store a memory with a unique ID."""
        if not text.strip():
            return
        self.collection.add(
            documents=[text],
            metadatas=[metadata or {"source": "agent"}],
            ids=[str(uuid.uuid4())],
        )

    def retrieve(self, query: str, n_results: int = 3) -> list[str]:
        """Retrieve the most semantically relevant memories."""
        try:
            count = self.collection.count()
            if count == 0:
                return []
            results = self.collection.query(
                query_texts=[query],
                n_results=min(n_results, count),
            )
            return results["documents"][0] if results["documents"] else []
        except Exception:
            return []

    def clear(self) -> None:
        """Wipe all memories (useful for new startup runs)."""
        self.client.delete_collection(self.collection.name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection.name
        )

    def count(self) -> int:
        return self.collection.count()