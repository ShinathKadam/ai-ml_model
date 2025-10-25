🧠 AI/ML Log Intelligence Model

This repository contains the AI/ML model backend that powers real-time log analysis, anomaly detection, and insights generation using the OpenAI API.
It is implemented using FastAPI, async Python, and a modular architecture designed for scalability.

🚀 Features

Real-time log ingestion and processing

GPT-powered structured log parsing

Intelligent tagging of log events (Error, Performance, Security, etc.)

Modular AI/ML pipeline (parser, embeddings, clustering, anomaly, correlation, insights)

WebSocket and HTTP support for streaming logs

Centralized logging and JSON extraction utilities

🧩 Project Structure
```bash
ai_ml_pipeline/
│
├── components/
│   ├── parser.py          # AI-powered log parsing
│   ├── embeddings.py      # Text embeddings generation
│   ├── clustering.py      # Log pattern grouping
│   ├── anomaly.py         # Anomaly detection
│   ├── correlation.py     # Cross-log correlation
│   └── insights.py        # Insights and summaries
│
├── utils/
│   ├── helper.py          # JSON extraction helper
│   ├── logger.py          # Centralized logging setup
│   └── __init__.py        # Marks utils as a Python package
│
├── config/
│   └── config.py          # Environment variables and API keys
│
├── engine.py              # Main pipeline orchestrator
├── streaming_engine.py    # Handles async processing
├── streaming_server.py    # FastAPI WebSocket + HTTP server
├── requirements.txt       # Project dependencies
└── README.md              # Documentation
```

⚙️ Requirements
1. Python

Make sure you have Python 3.10+ installed
```bash
python --version
```

2. Install dependencies

Create a virtual environment (recommended):
```bash
python -m venv venv
venv\Scripts\activate     # (Windows)
# OR
source venv/bin/activate  # (macOS/Linux)
```
Then install dependencies:
```bash
pip install -r requirements.txt
```

🔑 Environment Setup

Create a .env file in the project root:
```bash
OPENAI_API_KEY=your_openai_api_key_here
```

🧠 Run the Model Server

Start the FastAPI server:
```bash
python -m uvicorn streaming_server:app --reload
```

Then open your browser at:

👉 http://127.0.0.1:8000

You should see:
```json
{"message": "AI/ML Streaming Server is running"}
```

🧪 Test the Model with Logs

Send logs to your model using Postman or curl:
```bash
POST http://127.0.0.1:8000/send-logs
```
Example body:
```json
{
  "logs": "2025-10-25 09:35:02,902 - INFO - API started successfully"
}
```
Expected response:
```json
{
  "status": "success",
  "result": {
    "parsed_logs": [...],
    "insights": [...]
  }
}
```

🧰 Development Notes

All AI responses are logged automatically for debugging.

The JSON parser is robust against malformed OpenAI responses.

Use logging module to trace pipeline execution.

📦 Basic Dependencies

Common dependencies included in requirements.txt:
```nginx
fastapi
uvicorn
openai
pydantic
python-dotenv
```
