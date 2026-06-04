# Tax AI Assistant

A Retrieval-Augmented Generation (RAG) application that answers Indian tax-related questions using PDF documents, semantic search, and Gemini AI.

## Overview

Tax AI Assistant enables users to ask tax-related questions and receive answers grounded in official tax documents. Instead of relying solely on an LLM's internal knowledge, the system retrieves relevant information from a vector database and uses it as context for answer generation.

This approach improves accuracy, transparency, and adaptability to changing tax regulations.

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

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd Tax-AI-Assistant
```

Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

## Usage

### 1. Add Tax Documents

Place PDF files inside the `data/` directory.

### 2. Ingest Documents

```bash
python ingest.py
```

This will:

* Extract text from PDFs
* Split text into chunks
* Generate embeddings
* Store vectors in ChromaDB

### 3. Ask Questions

```bash
python ask.py
```

Example:

```text
What is Section 80C?
```

## Example Query

**Question**

```text
What is Section 80C?
```

**Answer**

```text
Section 80C allows eligible taxpayers to claim deductions up to ₹1.5 lakh on specified investments and expenses such as PPF, EPF, ELSS, NSC, tuition fees, and home loan principal repayment.
```

## Future Improvements

* Streamlit Web Interface
* Chat History
* PDF Upload Support
* Fine-Tuned Tax Domain Model
* Source Citations with Page Numbers
* Evaluation Dashboard
* Multi-Document Knowledge Base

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
