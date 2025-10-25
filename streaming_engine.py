"""Real-time Streaming Engine"""

import json
import logging
from engine import run_pipeline
from utils.logger import get_logger

logger = get_logger("streaming_engine")


async def process_stream(logs, websocket=None):
    """
    logs: str or list
    websocket: optional, send streaming messages if provided
    """
    try:
        # Do all stages: parse, rules, embeddings, clustering, etc.
        logger.info("Starting pipeline processing...")
        
        if websocket is not None:
            await websocket.send_text(json.dumps({"stage": "logs_received"}))
        
        # Process the logs through the pipeline
        result = await run_pipeline(logs)
        
        if websocket is not None:
            await websocket.send_text(json.dumps({"stage": "processing_complete"}))
        
        return result

    except Exception as e:
        logger.error(f"Error processing stream: {e}")
        return {
            "parsed_logs": [],
            "insights": [],
            "error": str(e)
        }
