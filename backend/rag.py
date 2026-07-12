"""
rag.py
Retrieval-Augmented Generation layer backed by ChromaDB.

We embed a small knowledge base of strong resume-bullet examples (see
knowledge_base/seed_examples.py) using Chroma's bundled local embedding
model (all-MiniLM-L6-v2, runs on CPU, no external API key required), and
expose a similarity-search function used to ground the LLM's rewrites and
skill-gap analysis in concrete, well-phrased examples.

Swap `chromadb.PersistentClient` for a Pinecone client if you'd rather use
a hosted vector DB -- the retrieve() interface below stays the same.
"""
from typing import List, Dict

import chromadb
from chromadb.utils import embedding_functions

from knowledge_base.seed_examples import SEED_EXAMPLES

CHROMA_PATH = "./chroma_store"
COLLECTION_NAME = "resume_examples"

_client = chromadb.PersistentClient(path=CHROMA_PATH)
_embed_fn = embedding_functions.DefaultEmbeddingFunction()


def _get_collection():
    return _client.get_or_create_collection(
        name=COLLECTION_NAME, embedding_function=_embed_fn
    )


def seed_if_empty() -> None:
    """Populate the collection with starter examples on first run."""
    collection = _get_collection()
    if collection.count() > 0:
        return

    collection.add(
        ids=[ex["id"] for ex in SEED_EXAMPLES],
        documents=[ex["text"] for ex in SEED_EXAMPLES],
        metadatas=[
            {"domain": ex["domain"], "skills": ", ".join(ex["skills"])}
            for ex in SEED_EXAMPLES
        ],
    )


def retrieve_similar_examples(query_text: str, k: int = 4) -> List[Dict]:
    """Return the top-k most semantically similar example bullets."""
    collection = _get_collection()
    if collection.count() == 0:
        seed_if_empty()

    results = collection.query(query_texts=[query_text], n_results=k)

    hits = []
    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]
    dists = results.get("distances", [[]])[0]
    for doc, meta, dist in zip(docs, metas, dists):
        hits.append(
            {
                "text": doc,
                "domain": meta.get("domain", ""),
                "skills": meta.get("skills", ""),
                "distance": dist,
            }
        )
    return hits


def add_custom_example(doc_id: str, text: str, domain: str, skills: List[str]) -> None:
    """Allow the knowledge base to grow over time (e.g. from user feedback)."""
    collection = _get_collection()
    collection.add(
        ids=[doc_id],
        documents=[text],
        metadatas=[{"domain": domain, "skills": ", ".join(skills)}],
    )
