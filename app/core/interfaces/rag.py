"""RAG service interface.

Defines the structure for retrieved knowledge chunks and the retrieval service contract.
"""

from __future__ import annotations

from abc import abstractmethod
from dataclasses import dataclass
from app.core.interfaces.base import BaseService


@dataclass
class RetrievedChunk:
    """A single retrieved passage with its source and relevance score."""

    text: str
    source: str
    score: float

    def to_dict(self) -> dict:
        return {
            "text": self.text,
            "source": self.source,
            "score": round(float(self.score), 4),
        }


class RAGService(BaseService):
    """Abstract interface for Retrieval-Augmented Generation context retrieval."""

    @abstractmethod
    def initialize(self) -> None:
        """Initialize the vector store index."""
        pass

    @abstractmethod
    async def retrieve(self, query: str, k: int = 3) -> list[RetrievedChunk]:
        """Retrieve relevant knowledge chunks asynchronously."""
        pass
