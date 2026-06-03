from pypdf import PdfReader
import chromadb
from sentence_transformers import SentenceTransformer

pdf = PdfReader("data/tax_data.pdf")

text = ""

for page in pdf.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

chunk_size = 500

chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size)
]

print(f"Total chunks: {len(chunks)}")

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="tax_docs"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

for i, chunk in enumerate(chunks):

    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(i)],
        documents=[chunk],
        embeddings=[embedding]
    )

print("PDF ingested successfully")