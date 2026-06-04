import os
import streamlit as st
import chromadb
import google.generativeai as genai

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

st.set_page_config(
    page_title="Tax AI Assistant",
    page_icon="💰"
)

# -----------------------------
# Load environment variables
# -----------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Set `GEMINI_API_KEY` in your environment or `.env` file.")
    st.stop()

genai.configure(api_key=API_KEY)

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

@st.cache_resource
def load_collection():
    client = chromadb.PersistentClient(
        path="./chroma_db"
    )

    return client.get_or_create_collection(
        "tax_docs"
    )

model = load_embedding_model()
collection = load_collection()

llm = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# -----------------------------
# UI
# -----------------------------

st.title("💰 Tax AI Assistant")

st.write(
    "Ask questions about your tax documents."
)
with st.sidebar:
    st.title("💰 Tax AI")

    st.markdown("---")

    st.markdown(
        """
        ### Features

        ✅ Tax Q&A

        ✅ RAG Retrieval

        ✅ ChromaDB

        ✅ Gemini AI
        """
    )

    st.markdown("---")

    st.caption(
        "Built by Riwash Thapa"
    )

query = st.chat_input("Ask a tax question...")

if query:

    with st.spinner("Searching tax documents..."):

        query_embedding = model.encode(
            query
        ).tolist()

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=3
        )

        docs = results["documents"][0]

        if not docs:
            st.warning(
                "No matching tax document chunks were found."
            )
            st.stop()

        context = "\n\n".join(docs)

        prompt = f"""
You are an Indian tax assistant.

Answer ONLY from the provided context.

If the answer is not found in the context,
say that the information is unavailable.

Context:
{context}

Question:
{query}
"""

        response = llm.generate_content(
            prompt
        )

    st.subheader("Answer")

    st.write(response.text)

    st.subheader("Sources")

    for i, doc in enumerate(docs, start=1):
        with st.expander(
            f"Source {i}"
        ):
            st.write(doc)
