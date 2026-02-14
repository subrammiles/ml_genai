🔍 What Is Happening Here?
1️⃣ Create Client
client = chromadb.Client()


Creates an in-memory vector database.

2️⃣ Create Collection
collection = client.create_collection(...)


A collection is like a table.

It stores:

documents

embeddings

metadata

ids

3️⃣ Add Documents
collection.add(documents=..., ids=...)


Chroma:

Automatically converts text → embeddings

Stores vectors internally

Indexes them

You don’t manually handle FAISS.

4️⃣ Query
collection.query(query_texts=[...])


Chroma:

Converts query to embedding

Searches vector index

Returns most similar documents