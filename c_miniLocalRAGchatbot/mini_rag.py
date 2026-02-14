import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import pipeline

# =========================
# 1️⃣ Load Embedding Model
# =========================
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# =========================
# 2️⃣ Load Documents
# =========================
docs_path = "docs"
documents = []

for file in os.listdir(docs_path):
    with open(os.path.join(docs_path, file), "r", encoding="utf-8") as f:
        documents.append(f.read())

print(f"Loaded {len(documents)} documents.")

# =========================
# 3️⃣ Create Embeddings
# =========================
doc_embeddings = embedding_model.encode(documents)
doc_embeddings = np.array(doc_embeddings).astype("float32")

# =========================
# 4️⃣ Create FAISS Index
# =========================
dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(doc_embeddings)

print("Vector database ready.")

# =========================
# 5️⃣ Load Local LLM
# =========================
generator = pipeline(
    "text-generation",
    model="distilgpt2",
    max_new_tokens=100
)

# =========================
# 6️⃣ Chat Loop
# =========================
while True:
    query = input("\nAsk a question (or type 'exit'): ")
    if query.lower() == "exit":
        break

    # Convert question to embedding
    query_embedding = embedding_model.encode([query]).astype("float32")

    # Search in FAISS
    k = 2  # retrieve top 2 documents
    distances, indices = index.search(query_embedding, k)

    retrieved_docs = [documents[i] for i in indices[0]]

    # Combine retrieved context
    context = "\n".join(retrieved_docs)

    # Create prompt
    prompt = f"""
    Use the following context to answer the question.

    Context:
    {context}

    Question:
    {query}

    Answer:
    """

    # Generate answer
    response = generator(prompt)[0]["generated_text"]

    print("\nAnswer:")
    print(response)
