Let’s build a mini local RAG chatbot that:

✅ Takes your documents (text files)
✅ Creates embeddings
✅ Stores them in a local vector database (FAISS)
✅ Lets you ask questions
✅ Retrieves relevant context
✅ Generates an answer

All running locally (no OpenAI API required).
What We’re Building
Upload Documents
        ↓
Split into chunks
        ↓
Create embeddings
        ↓
Store in FAISS vector DB
        ↓
Ask question
        ↓
Retrieve relevant chunks
        ↓
Generate answer using local LLM


# Create Some Sample Documents

Create a folder:

docs/


Inside it, create some .txt files:

docs/doc1.txt
Python is a popular programming language used for machine learning and web development.

docs/doc2.txt
Machine learning is a field of artificial intelligence that allows systems to learn from data.

docs/doc3.txt
Dogs are loyal animals and are often called man's best friend.