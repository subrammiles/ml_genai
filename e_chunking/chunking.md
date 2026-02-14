# chunking

Why it matters: Bad chunking = bad retrieval = bad answers.

| Strategy  | Simple  |  Good  | Production   | Smart |
| --------- | ------  |  ----  | ----------   | ----- |
| Fixed     | ✅     |  ❌    | ❌          | ❌     |
| Sliding   | ✅     |  ⚠     | ⚠           | ❌     |
| Recursive | ⚠      |  ✅    | ✅          | ⚠     |
| Semantic  | ❌     |  ✅    | ✅          | ✅     |


# Fixed Size Chunking
📌 What it is

Split text every N characters or N tokens.

Example:

Chunk size = 200 characters
Problem

May cut sentences in half

Breaks meaning

Bad semantic coherence

# Sliding Window Chunking
📌 What it is
Chunks overlap.
Example:
Chunk size = 100
Overlap = 20
This helps preserve context across boundaries.

Why better?

Preserves partial context

Improves retrieval recall

# Recursive Chunking (LangChain Style)
📌 What it is

Split by structure first:

Paragraphs

Then sentences

Then words

Then characters

Try to keep chunks meaningful.

This is smarter than fixed splitting.

Why better?

Respects paragraphs

Avoids breaking sentences unnecessarily

Production-ready approach

Most RAG systems use this style.

# Semantic Chunking (Advanced)
📌 What it is

Instead of splitting by size:

Create embeddings for sentences

Group semantically similar sentences together

Split when meaning shifts

This is much smarter.
Why powerful?

It splits when topic changes.

This is best for:

Research papers

Long documents

Multi-topic text


Why Chunking Matters in RAG

Let’s say:

Document:

Page 1 → Company policy
Page 2 → HR rules
Page 3 → Technical instructions


If you chunk poorly:

HR sentence + Tech sentence in same chunk

Retrieval returns mixed topic

LLM gives confused answer

If you chunk well:

Clean semantic sections

Retrieval is precise

LLM answers correctly