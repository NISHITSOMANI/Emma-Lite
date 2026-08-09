#!/usr/bin/env python3
"""Small utility to rebuild the FAISS index for the local knowledge base.

Run this after adding or changing files in `knowledge_base/`.
"""
from pathlib import Path
import sys
import logging


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root))

    from app.config import config
    from app.services.rag_service import RAGService

    kb = root / "knowledge_base"
    cache = root / "rag" / "cache"
    cache.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("rebuild_rag")

    embeddings_model = config.embeddings_model
    logger.info("Using embeddings model: %s", embeddings_model)

    service = RAGService(kb_dir=kb, cache_dir=cache, embeddings_model=embeddings_model)
    try:
        service.initialize()
    except Exception:
        logger.exception("Failed to build FAISS index")
        return 2

    logger.info("Successfully built and persisted FAISS index to %s", cache)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
