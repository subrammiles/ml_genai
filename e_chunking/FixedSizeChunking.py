def fixed_size_chunking(text, chunk_size=200):
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    return chunks


text = """Machine learning is a subset of artificial intelligence that 
allows systems to learn from data and improve over time without being 
explicitly programmed."""

chunks = fixed_size_chunking(text, chunk_size=50)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
    print("-" * 40)
