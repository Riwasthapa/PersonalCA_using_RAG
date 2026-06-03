# Tax AI Assistant

A Retrieval-Augmented Generation (RAG) application that answers Indian tax-related questions using PDF documents, semantic search, ChromaDB, and Google Gemini.

## Overview

Tax AI Assistant is an AI-powered question-answering system built using Retrieval-Augmented Generation (RAG). Instead of relying solely on an LLM's internal knowledge, the system retrieves relevant information from tax documents and uses that context to generate accurate responses.

This project demonstrates the core concepts used in modern AI applications, including document ingestion, embeddings, vector databases, semantic search, and LLM integration.

## Features

* PDF document ingestion
* Automatic text extraction and chunking
* Semantic search using embeddings
* ChromaDB vector database
* Retrieval-Augmented Generation (RAG)
* Gemini-powered answer generation
* Source-aware responses
* Environment-based API key management

## Tech Stack

### AI & NLP

* Sentence Transformers (`all-MiniLM-L6-v2`)
* Google Gemini

### Data Processing

* PyPDF

### Vector Database

* ChromaDB

### Backend

* Python

### Environment Management

* Python Dotenv

## Project Architecture

```text
PDF Documents
      │
      ▼
Text Extraction
      │
      ▼
Chunking
      │
      ▼
Embeddings
      │
      ▼
ChromaDB
      │
      ▼
Semantic Retrieval
      │
      ▼
Gemini LLM
      │
      ▼
Final Answer
```

## Project Structure

```text
PersonalCA_using_RAG/
│
├── data/
│   └── tax_guide.pdf
│
├── chroma_db/
│
├── ask.py
├── ingest.py
├── retrieve.py
├── vector_store.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/PersonalCA_using_RAG.git

cd PersonalCA_using_RAG
```

### Create Virtual Environment

```bash
python -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

## Usage

### Step 1: Add Tax Documents

Place PDF files inside the `data/` folder.

Example:

```text
data/
└── tax_guide.pdf
```

### Step 2: Ingest Documents

```bash
python ingest.py
```

This will:

* Read PDF documents
* Extract text
* Split content into chunks
* Generate embeddings
* Store vectors in ChromaDB

### Step 3: Ask Questions

```bash
python ask.py
```

Example:

```text
Ask a tax question:
What is Section 80C?
```

## Example Query

### Question

```text
What is Section 80C?
```

### Generated Answer

```text
Section 80C allows eligible taxpayers to claim deductions up to ₹1.5 lakh on specified investments and expenses such as PPF, EPF, ELSS, NSC, tuition fees, and home loan principal repayment.
```

## Key Concepts Demonstrated

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Semantic Search
* Embeddings
* Large Language Models
* Prompt Engineering
* Document Processing
* Knowledge Retrieval Systems

## Future Improvements

* Streamlit Web Interface
* Chat History
* PDF Upload Support
* Multiple Tax Document Collections
* Page-Level Source Citations
* Fine-Tuned Tax Domain Model
* Evaluation Dashboard
* FastAPI Backend
* User Authentication

## Disclaimer

This project is intended for educational and research purposes only.

The generated responses should not be considered professional tax, legal, or financial advice. Always consult a qualified Chartered Accountant or tax professional before making financial decisions.

## Author

**Riwas Thapa**

Aspiring AI Engineer focused on Retrieval-Augmented Generation (RAG), Machine Learning, and AI-powered applications.


## Current Capabilities

- PDF ingestion
- Text chunking
- Embedding generation
- ChromaDB vector storage
- Semantic retrieval
- Gemini-powered answer generation
- Environment-based configuration

## Future Enhancements

- Streamlit-based chat interface
- Multi-document knowledge base support
- Source citations with page-level references
- Tax calculator for automated tax estimation
- FastAPI backend for production deployment
- Hybrid search (BM25 + Vector Search)
- Retrieval reranking for improved answer quality
- Fine-tuning a domain-specific tax model
- User authentication and chat history
- Deployment on cloud platforms such as Render or AWS
