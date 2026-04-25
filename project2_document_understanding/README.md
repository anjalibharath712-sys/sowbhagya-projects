# Intelligent Document Understanding & Data Extraction Platform

This project uses Generative AI and RAG to process and extract information from documents like owner's manuals.

## Features
- Document loading and parsing (PDF, etc.)
- Vector embeddings for semantic search
- RAG system for intelligent Q&A
- ETL pipelines for data extraction from various systems
- Web API for queries

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Set OpenAI API key
3. Load documents: `python document_loader.py`
4. Create embeddings: `python embedding.py`
5. Run ETL: `python etl_pipeline.py`
6. Start app: `python app.py`

## Usage
POST to /query with {"query": "your question"}