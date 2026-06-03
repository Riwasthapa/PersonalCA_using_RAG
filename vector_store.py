import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="tax_docs"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

chunks = [
    "Section 80C allows deductions up to 1.5 lakh",
    "GST is applicable on taxable supplies"
]

for i, chunk in enumerate(chunks):
    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(i)],
        embeddings=[embedding],
        documents=[chunk]
    )

print("Collections:")
print(client.list_collections())

print("Count:")
print(collection.count())