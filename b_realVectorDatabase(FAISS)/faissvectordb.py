import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Model
model = SentenceTransformer('all-MiniLM-L6-v2')

documents = [
    "Python is used for machine learning.",
    "Football is a popular sport.",
    "Deep learning uses neural networks.",
    "Pizza is an Italian dish."
]

# Create embeddings
doc_embeddings = model.encode(documents)
doc_embeddings = np.array(doc_embeddings).astype('float32')

# Create FAISS index
dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(doc_embeddings)

# Query
query = "What is machine learning?"
query_embedding = model.encode([query]).astype('float32')

# Search
k = 1
distances, indices = index.search(query_embedding, k)

print("Query:", query)
print("Retrieved document:", documents[indices[0][0]])
