import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collections = client.list_collections()

print("Collections:", [c.name for c in collections])

for c in collections:
    collection = client.get_collection(c.name)
    print(f"{c.name} count:", collection.count())
    print(f"{c.name} sample:", collection.peek(limit=3).get("documents", []))
