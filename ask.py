import os
from dotenv import load_dotenv

import chromadb
import google.generativeai as genai
from sentence_transformers import SentenceTransformer

# -------------------------
# Load environment variables
# -------------------------
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file"
    )

# -------------------------
# Configure Gemini
# -------------------------
genai.configure(api_key=API_KEY)

llm = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# -------------------------
# Load embedding model
# -------------------------
print("Loading embedding model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# -------------------------
# Connect to ChromaDB
# -------------------------
client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    "tax_docs"
)

# -------------------------
# User Question
# -------------------------
query = input("\nAsk a tax question: ")

# -------------------------
# Retrieve relevant chunks
# -------------------------
query_embedding = model.encode(
    query
).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

retrieved_docs = results["documents"][0]

context = "\n\n".join(retrieved_docs)

# -------------------------
# Build prompt
# -------------------------
prompt = f"""
You are an Indian Tax Assistant.

Answer ONLY using the provided context.

If the answer is not present in the context,
say:

'I could not find this information in the tax documents.'

Context:
{context}

Question:
{query}
"""

# -------------------------
# Generate answer
# -------------------------
response = llm.generate_content(prompt)

# -------------------------
# Display answer
# -------------------------
print("\n" + "=" * 80)
print("ANSWER")
print("=" * 80)

print(response.text)

# -------------------------
# Display sources
# -------------------------
print("\n" + "=" * 80)
print("SOURCES")
print("=" * 80)

for i, doc in enumerate(retrieved_docs, start=1):
    print(f"\nSource {i}:")
    print("-" * 80)
    print(doc[:500])