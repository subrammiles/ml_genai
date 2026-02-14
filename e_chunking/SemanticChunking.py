from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def semantic_chunking(text, threshold=0.7):
    sentences = text.split(". ")
    embeddings = model.encode(sentences)

    chunks = []
    current_chunk = [sentences[0]]

    for i in range(1, len(sentences)):
        similarity = cosine_similarity(
            [embeddings[i-1]], 
            [embeddings[i]]
        )[0][0]

        if similarity > threshold:
            current_chunk.append(sentences[i])
        else:
            chunks.append(". ".join(current_chunk))
            current_chunk = [sentences[i]]

    chunks.append(". ".join(current_chunk))
    return chunks


text = """Machine learning is a subset of AI. It allows systems to learn from data. 
Football is a popular sport. Many people watch it worldwide. 
Deep learning uses neural networks."""

chunks = semantic_chunking(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
    print("-" * 40)
