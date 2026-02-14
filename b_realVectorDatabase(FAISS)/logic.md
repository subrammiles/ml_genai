
# Convert documents to vectors
doc_embeddings = model.encode(documents)
doc_embeddings = np.array(doc_embeddings).astype('float32')

Why convert to float32?

Because FAISS requires:

float32 numpy arrays

# 
Create FAISS index

dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)


This creates:

IndexFlatL2

Meaning:

Flat = no compression
L2 = Euclidean distance

This is:

Exact search
Linear scan
But optimized C++ implementation


# Add vectors to index
index.add(doc_embeddings)
Now FAISS stores your vectors internally.

You have created a searchable vector index.

# Encode query
query_embedding = model.encode([query]).astype('float32')
Same embedding space.
Important:
Query and documents MUST use the same model.

# Search nearest neighbor
distances, indices = index.search(query_embedding, k)


This returns:

indices → which vectors are closest

distances → how close they are

Then:

documents[indices[0][0]]

You retrieve the original text.


🧠 What Is Actually Happening Internally?

Conceptually:

Documents → embeddings → stored in FAISS index
Query → embedding → searched in index
Index → returns closest vector ID
ID → map back to document


It’s a 3-step retrieval pipeline:

Embed

Search

Retrieve