similarity_methods

Similarity search API built with FastAPI, Chroma, and Hugging Face embeddings.
This project allows you to upload PDF documents, generate embeddings, and perform semantic search using three similarity methods:

Cosine Similarity
Dot Product Similarity
Euclidean Distance (L2)

It also includes optional MCP integration using FastMCP for exposing APIs as MCP tools.

Features
Upload and index PDF documents
Automatic document chunking
Semantic similarity search
Multiple similarity metrics support
Persistent vector database using Chroma
FastAPI REST API
MCP Inspector integration
Singleton vector store architecture
Tech Stack
Python 3.12+
FastAPI
ChromaDB
LangChain
HuggingFace Embeddings
FastMCP
Project Structure
similarity_methods/
│
├── main.py              # FastAPI app entrypoint
├── document.py          # PDF upload & indexing
├── search.py            # Similarity search endpoints
├── vector.py            # Vector store singleton
├── run_mcp.py           # MCP server entrypoint
├── requirements.txt
├── .env
├── db/                  # Persistent Chroma database
└── media/               # Uploaded PDFs

Installation
1. Create Virtual Environment
python -m venv .venv
2. Activate Environment
macOS/Linux
source .venv/bin/activate
Windows
.venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt
Environment Variables

Create a .env file in the root directory.

Example:

huggingface_embedding_model=sentence-transformers/all-MiniLM-L6-v2

This embedding model will be used by LangChain HuggingFace embeddings.

Run FastAPI Server
uvicorn main:app --reload --port 8000

Server URL:

http://127.0.0.1:8000
API Endpoints
Health Check
GET /
Upload PDF Document
Endpoint
POST /doc_upload
Request

Multipart form-data with field name:

file
Example
curl -F "file=@/path/to/document.pdf" \
http://127.0.0.1:8000/doc_upload
Similarity Search
Endpoint
POST /search_result
Request Body

Raw JSON string:

"your query here"
Example
curl -X POST \
-H "Content-Type: application/json" \
-d '"machine learning concepts"' \
http://127.0.0.1:8000/search_result
Similarity Methods

The project performs searches using three vector similarity approaches:

Method	Description
Cosine Similarity	Measures angle similarity between vectors
Dot Product	Measures vector alignment
Euclidean Distance	Measures straight-line distance between vectors

All three search results are returned together.

Vector Database

The project uses Chroma as the vector database.

Persistent storage directory:
db/
vector.py provides a singleton vector store instance using:
get_db()

This avoids reloading embedding models repeatedly.

MCP Integration (Optional)

The project includes MCP support using FastMCP.

Run MCP Server
python3 run_mcp.py
MCP Inspector

Launch local MCP inspector UI:

npx @modelcontextprotocol/inspector fastmcp run run_mcp.py:mcp
Fix "PORT IS IN USE" Error

Default MCP inspector port:

6274

Find process using the port:

lsof -nP -iTCP:6274 -sTCP:LISTEN

Kill the process:

kill <PID>

Or use one-line cleanup:

PID=$(lsof -t -iTCP:6274 -sTCP:LISTEN || true) && \
[ -n "$PID" ] && kill "$PID" || echo "no inspector running"

Then restart inspector:

npx @modelcontextprotocol/inspector fastmcp run run_mcp.py:mcp
Troubleshooting
Circular Import Error

Do NOT name your file:

fastmcp.py

It conflicts with the installed FastMCP package.

Use:

run_mcp.py

instead.

Embedding Model Errors

Ensure:

.env file exists
huggingface_embedding_model is set correctly
Model name is valid
Empty Search Results

Check:

PDFs were uploaded successfully
Chroma database exists in db/
Documents were indexed correctly
Internal Workflow
document.py
Loads PDFs
Splits documents into chunks
Creates embeddings
Stores vectors in Chroma collections
search.py
Accepts user query
Performs:
cosine search
dot-product search
euclidean search
Returns combined results
vector.py