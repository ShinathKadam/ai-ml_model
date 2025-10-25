# streaming_server.py
"""FastAPI WebSocket + HTTP Server for AI/ML Log Streaming"""

import sys
import os
import asyncio
import logging
import json

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.middleware.cors import CORSMiddleware

# Add the project root to the Python path for proper imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from streaming_engine import process_stream  # async function handling the pipeline

# ---------------------------
# Logging setup
# ---------------------------
logger = logging.getLogger("streaming_server")
logger.setLevel(logging.INFO)
if not logger.handlers:
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    ch.setFormatter(formatter)
    logger.addHandler(ch)

# ---------------------------
# FastAPI app & CORS
# ---------------------------
app = FastAPI(title="AI Log Intelligence Server")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins, can restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Keep track of connected WebSocket clients
connections = set()


# ---------------------------
# WebSocket endpoint
# ---------------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connections.add(websocket)
    logger.info("New WebSocket connection established")

    try:
        while True:
            data = await websocket.receive_text()
            # Process logs and send updates back via WebSocket
            result = await process_stream(data, websocket)
            if result is not None:
                await websocket.send_text(json.dumps(result))
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
        connections.remove(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        connections.remove(websocket)


# ---------------------------
# HTTP endpoint to receive logs
# ---------------------------
@app.post("/send-logs")
async def receive_logs(request: Request):
    """Receive logs from external API and process them."""
    try:
        data = await request.json()
    except Exception as e:
        logger.error(f"Invalid JSON received: {e}")
        return {"status": "error", "message": "Invalid JSON"}

    logs = data.get("logs")
    if not logs:
        return {"status": "error", "message": "No logs provided"}

    logger.info(f"Received logs from API: {logs}")

    # Process logs via your AI/ML pipeline
    try:
        result = await process_stream(logs)
    except Exception as e:
        logger.error(f"Error processing logs: {e}")
        result = {"error": str(e)}

    # Optional: broadcast to all WebSocket clients
    message = json.dumps(result)
    await broadcast_to_clients(message)

    return {"status": "success", "result": result}


# ---------------------------
# Health check endpoint
# ---------------------------
@app.get("/")
async def root():
    return {"message": "AI/ML Streaming Server is running"}


# ---------------------------
# Helper to broadcast messages to all WebSocket clients
# ---------------------------
async def broadcast_to_clients(message: str):
    to_remove = set()
    for ws in connections:
        try:
            await ws.send_text(message)
        except Exception:
            to_remove.add(ws)
    connections.difference_update(to_remove)
