def sliding_window_chunking(text, chunk_size=100, overlap=20):
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    
    return chunks

text = """Machine learning is a subset of artificial intelligence that 
allows systems to learn from data and improve over time without being 
explicitly programmed."""

chunks = sliding_window_chunking(text, chunk_size=60, overlap=15)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
    print("-" * 40)
