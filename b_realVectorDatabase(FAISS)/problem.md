# FAISS
Facebook AI Similarity Search
It is a high-performance library for:
Storing vectors
Indexing vectors
Searching nearest vectors very fast

It was built by Meta (Facebook AI Research).

| FAISS                    | Full Vector Database           |
| ------------------------ | ------------------------------ |
| Stores vectors in memory | Stores vectors + metadata      |
| Does similarity search   | Handles filtering, persistence |
| No REST API              | Has API                        |
| No built-in storage      | Persistent storage             |


# Why Do We Use FAISS?

Because brute-force search is slow.

Without FAISS:

cosine_similarity(query_embedding, doc_embeddings)

This compares against ALL vectors every time.

FAISS solves this by:

Indexing vectors

Optimizing memory layout

Using SIMD & GPU

Supporting Approximate Nearest Neighbor (ANN)

So instead of:

Compare with every vector


It does:

Use index structure → jump directly to nearest region

Much faster.