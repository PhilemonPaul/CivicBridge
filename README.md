# CivicBridge AI

### An Agentic AI Platform for Multilingual Citizen Grievance Resolution

## Overview

CivicBridge AI is an AI-powered multilingual citizen
grievance resolution platform designed to simplify
access to government services.

It leverages Large Language Models, Retrieval-Augmented
Generation (RAG), and agentic AI workflows to understand
citizen complaints, identify relevant government
departments, retrieve applicable policies, verify
required documents, and generate grievance applications.

## Key Features

- Multilingual complaint understanding
- AI-powered grievance classification
- Government policy retrieval using RAG
- Document requirement verification
- Automated grievance application generation
- Human-in-the-loop approval

## Technology Stack

- Python
- Ollama
- Qwen Model
- FastAPI
- LangChain
- LangGraph
- ChromaDB
- PostgreSQL
- React
- Docker

## Important Terminal Commands
- Command for pytest: python -m pytest backend/test/test_schema.py -v
- Command to Activate the Virtual Environment: source .venv/bin/activate
- Command to start the backend: python -m uvicorn backend.app.main:app --reload
