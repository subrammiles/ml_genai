from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Sample documents
documents = [
    "Python is a programming language.",
    "Cats are small animals.",
    "The Earth revolves around the Sun.",
    "Dogs are loyal pets."
]

# Convert documents to embeddings
doc_embeddings = model.encode(documents)

# User query
query = "Tell me about dogs"

# Convert query to embedding
query_embedding = model.encode([query])

# Compute similarity
similarities = cosine_similarity(query_embedding, doc_embeddings)

# Get most similar document
most_similar_index = np.argmax(similarities)

print("Query:", query)
print("Most relevant document:", documents[most_similar_index])
