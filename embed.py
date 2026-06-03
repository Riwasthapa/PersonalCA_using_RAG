from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

text = "Section 80C allows deductions up to 1.5 lakh"

embedding = model.encode(text)

print(len(embedding))
print(embedding[:10])