import chromadb
from chromadb.utils import embedding_functions
from chromadb.utils import embedding_functions

# Create a Chroma client (in-memory database)


client = chromadb.PersistentClient(path="./chroma_storage")

# Use built-in sentence transformer embedding
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create a collection (like a table)
collection = client.get_or_create_collection(
    name="my_documents",
    embedding_function=embedding_function
)

# Add documents
documents = [
    "Python is used for machine learning.",
    "Football is a popular sport.",
    "Deep learning uses neural networks.",
    "Pizza is an Italian dish."
]

collection.add(
    documents=documents,
    ids=["1", "2", "3", "4"]
)

# Query
results = collection.query(
    query_texts=["What is machine learning?"],
    n_results=2
)

print("Query Results:")
print(results["documents"])
