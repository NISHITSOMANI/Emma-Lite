"""Retrieval-Augmented Generation service.

Loads the local healthcare knowledge base, chunks it, embeds it with a
sentence-transformers model, and stores vectors in an in-process FAISS index
via LangChain. The similarity search is executed in a background thread
to avoid blocking the asyncio event loop.
"""

from __future__ import annotations

import asyncio
import logging
import pickle
from pathlib import Path
from typing import Any

from langchain_community.document_loaders import TextLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from app.core.interfaces.rag import RAGService as IRAGService, RetrievedChunk

try:  # langchain >= 0.2 moved splitters into their own package
    from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:  # older langchain
    from langchain.text_splitter import RecursiveCharacterTextSplitter

logger = logging.getLogger(__name__)


class RAGService(IRAGService):
    """Light-weight RAG pipeline over a folder of markdown / text files."""

    def __init__(
        self,
        kb_dir: str | Path,
        cache_dir: str | Path,
        embeddings_model: str = "sentence-transformers/all-MiniLM-L6-v2",
        chunk_size: int = 600,
        chunk_overlap: int = 80,
    ) -> None:
        self.kb_dir = Path(kb_dir)
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.embeddings_model_name = embeddings_model
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self._embeddings = None
        self._vectorstore: FAISS | None = None
        self._manifest_path = self.cache_dir / "manifest.pkl"
        self._index_path = self.cache_dir / "faiss_index"

    @property
    def status(self) -> str:
        return "online" if self._vectorstore is not None else "loading"

    def health_check(self) -> dict[str, Any]:
        doc_count = 0
        if self._vectorstore is not None:
            try:
                doc_count = len(self._vectorstore.docstore._dict)
            except Exception:
                pass
        return {
            "status": self.status,
            "details": {
                "kb_directory": str(self.kb_dir),
                "cache_directory": str(self.cache_dir),
                "embeddings_model": self.embeddings_model_name,
                "chunks_indexed": doc_count,
            },
        }

    # ------------------------------------------------------------------ utils

    def _kb_signature(self) -> dict:
        """Mtimes + sizes for every KB file. Used to detect changes."""
        files = sorted(self.kb_dir.glob("*"))
        return {f.name: (f.stat().st_mtime, f.stat().st_size) for f in files if f.is_file()}

    def _load_embeddings(self) -> Any:
        if self._embeddings is None:
            logger.info("Loading embeddings model: %s", self.embeddings_model_name)
            self._embeddings = HuggingFaceEmbeddings(
                model_name=self.embeddings_model_name,
                model_kwargs={"device": "cpu"},
                encode_kwargs={"normalize_embeddings": True},
            )
        return self._embeddings

    # ------------------------------------------------------------------ build

    def _load_documents(self) -> list:
        docs = []
        for fp in sorted(self.kb_dir.glob("*")):
            if not fp.is_file() or fp.suffix.lower() not in {".md", ".txt"}:
                continue
            loader = TextLoader(str(fp), encoding="utf-8")
            for d in loader.load():
                d.metadata["source"] = fp.name
                docs.append(d)
        return docs

    def _build_index(self) -> FAISS:
        logger.info("Building FAISS index from %s", self.kb_dir)
        documents = self._load_documents()
        if not documents:
            raise RuntimeError(f"No knowledge base documents found in {self.kb_dir}")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=["\n## ", "\n### ", "\n\n", "\n", ". ", " "],
        )
        chunks = splitter.split_documents(documents)
        logger.info("Split %d documents into %d chunks", len(documents), len(chunks))

        embeddings = self._load_embeddings()
        store = FAISS.from_documents(chunks, embeddings)
        return store

    def _try_load_cached(self) -> bool:
        if not self._manifest_path.exists() or not self._index_path.exists():
            return False
        try:
            with open(self._manifest_path, "rb") as fh:
                cached_sig = pickle.load(fh)
        except Exception:
            return False
        if cached_sig != self._kb_signature():
            logger.info("Knowledge base changed since last index — rebuilding.")
            return False
        try:
            embeddings = self._load_embeddings()
            self._vectorstore = FAISS.load_local(
                str(self._index_path),
                embeddings,
                allow_dangerous_deserialization=True,
            )
            logger.info("Loaded cached FAISS index from %s", self._index_path)
            return True
        except Exception as exc:
            logger.warning("Failed to load cached index: %s", exc)
            return False

    def _persist(self) -> None:
        if self._vectorstore is None:
            return
        self._vectorstore.save_local(str(self._index_path))
        with open(self._manifest_path, "wb") as fh:
            pickle.dump(self._kb_signature(), fh)
        logger.info("Persisted FAISS index to %s", self._index_path)

    # ------------------------------------------------------------------- API

    def initialize(self) -> None:
        """Build or load the vector store. Safe to call once at startup."""
        if self._vectorstore is not None:
            return
        if self._try_load_cached():
            return
        self._vectorstore = self._build_index()
        self._persist()

    async def retrieve(self, query: str, k: int = 3) -> list[RetrievedChunk]:
        """Retrieve relevant knowledge chunks asynchronously."""
        if not query or not query.strip():
            return []
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, self._retrieve_blocking, query, k)

    def _retrieve_blocking(self, query: str, k: int = 3) -> list[RetrievedChunk]:
        if self._vectorstore is None:
            self.initialize()
        assert self._vectorstore is not None

        results = self._vectorstore.similarity_search_with_score(query, k=k)
        chunks: list[RetrievedChunk] = []
        for doc, score in results:
            chunks.append(
                RetrievedChunk(
                    text=doc.page_content.strip(),
                    source=doc.metadata.get("source", "unknown"),
                    score=score,
                )
            )
        return chunks

    @staticmethod
    def format_context(chunks: list[RetrievedChunk]) -> str:
        """Format retrieved chunks as a single string suitable for prompting."""
        if not chunks:
            return "No relevant clinic knowledge was retrieved for this query."
        parts = []
        for i, c in enumerate(chunks, start=1):
            parts.append(f"[Source {i} — {c.source}]\n{c.text}")
        return "\n\n".join(parts)
