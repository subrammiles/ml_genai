
# 
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

SentenceTransformer → converts text to embeddings
cosine_similarity → measures similarity between vectors

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

This loads a pretrained embedding model.

This model converts text into a 384-dimensional vector.

# Convert documents to embeddings

doc_embeddings = model.encode(documents)

Now each document becomes a vector like:

[0.12, -0.87, 0.33, ..., 0.45]

So now you have:

4 documents → 4 vectors

# Convert query to embedding
query_embedding = model.encode([query])

"Tell me about dogs" becomes a vector.

# Compute similarity
similarities = cosine_similarity(query_embedding, doc_embeddings)


Cosine similarity measures angle between vectors.

1 → very similar

0 → unrelated

-1 → opposite meaning


all-MiniLM-L6-v2 is a pretrained sentence embedding model.