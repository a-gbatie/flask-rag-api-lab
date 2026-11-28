# Lab: Build a Flask RAG API Endpoint

## Overview

This project implements a Retrieval-Augmented Generation (RAG) API using Flask, ChromaDB, and Ollama.

The API accepts customer success questions, retrieves relevant information from an approved knowledge base, constructs a grounded prompt, and generates an answer with supporting source metadata.

## Learning Objectives

- Build a REST API using Flask.
- Validate and sanitize incoming JSON requests.
- Retrieve relevant context using ChromaDB.
- Construct structured, context-aware prompts.
- Integrate a local language model using Ollama.
- Handle invalid requests and model-service errors.
- Return grounded answers with source attribution.
- Implement a modular and testable RAG workflow.

## Technologies Used

- Python 3.10
- Flask
- ChromaDB
- Ollama
- Llama 3.2
- Requests
- Pytest
- Pipenv
- Git and GitHub

## Application Architecture

Each module has a specific responsibility:

| File | Responsibility |
| --- | --- |
| `app.py` | Handles HTTP requests, responses, and status codes. |
| `validation.py` | Validates and cleans incoming questions. |
| `retrieval.py` | Retrieves and normalizes ChromaDB results. |
| `prompt_builder.py` | Constructs grounded prompts using retrieved context. |
| `model_client.py` | Communicates with the Ollama model service. |
| `response_formatter.py` | Formats answers, sources, and errors. |
| `rag_service.py` | Coordinates the complete RAG workflow. |

## RAG Workflow

```text
User Question
      |
      v
Request Validation
      |
      v
Context Retrieval (ChromaDB)
      |
      v
Is Useful Context Available?
      |
      +--- No ---> Return Fallback Response
      |
     Yes
      |
      v
Prompt Construction
      |
      v
Model Generation (Ollama)
      |
      v
Response Formatting
      |
      v
JSON Answer and Sources
```

The application retrieves relevant context before calling the language model. If no useful context is available, it returns
a safe fallback response without calling the model.

## Installation

Clone repository:

```bash
git clone git@github.com:a-gbatie/flask-rag-api-lab.git
cd flask-rag-api-lab
```

Install the project dependencies:

```bash
pipenv install --python 3.10
```

Activate the virtual environment:

```bash
pipenv shell
```

## Running the Application

For manual local testing, ensure Ollama is installed and running.

Download the language model:

```bash
ollama pull llama3.2
```

Seed the ChromaDB knowledge base:

```bash
python seed_chroma.py
```

Start the Flask development server:

```bash
flask --app app run --debug
```

The API is available at:

```text
http://localhost:5000
```

## API Endpoint

### POST /api/ask

Accepts a customer success question and returns a grounded answer with supporting source metadata.

### Example Request

```json
{
  "question": "Can I upgrade a customer today?"
}
```

### Example cURL Request

```bash
curl -X POST http://localhost:5000/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Can I upgrade a customer today?"}'
```

### Example Successful Response

```json
{
  "answer": "Customers may upgrade immediately.",
  "sources": [
    {
      "id": "SUB-101",
      "title": "Subscription Plan Changes",
      "category": "Billing",
      "section": "Upgrades",
      "chunk_id": "chunk-sub-101-a"
    }
  ]
}
```

This example illustrates the response structure. Actual answers depend on the retrieved knowledge base context.

### Example Fallback Response

```json
{
  "answer": "The approved customer success documents do not contain enough information to answer that question. Review the relevant policy or contact a supervisor before acting on this request.",
  "sources": []
}
```

## Request Validation

The API validates incoming requests by:

- Requiring a JSON object.
- Requiring a question field.
- Ensuring the question is a string.
- Removing leading and trailing whitespace.
- Rejecting blank questions.
- Rejecting questions shorter than three characters.

## HTTP Status Codes

| Status Code | Description |
| --- | --- |
| 200 OK | Successful answer or safe fallback response. |
| 400 Bad Request | Missing or invalid request data. |
| 502 Bad Gateway | Model-service failure. |

## Grounding and Source Attribution

The prompt instructs the language model to:

- Use only the approved retrieved context.
- Avoid inventing unsupported information.
- Identify missing information when necessary.
- Provide concise answers.
- Reference source IDs when helpful.

The API returns source metadata without exposing full retrieved document text or distance values.

Duplicate source entries are removed during response formatting.

## Testing

Run the automated test suite:

```bash
pytest -v
```

The test suite covers:

- Request validation.
- Flask API behavior.
- ChromaDB result normalization.
- Context retrieval.
- Prompt construction.
- Model-client behavior and error handling.
- Response formatting and source attribution.
- RAG workflow orchestration.
- Fallback behavior when context is unavailable.

## Screenshot of Completed Tests

![All 27 Automated Tests Passing](image.png)