# utils/helper.py
import re
import json
import logging

logger = logging.getLogger("utils")

def extract_json_from_response(text: str):
    """
    Extract JSON from GPT-4 response (handles ```json blocks``` or raw text)
    """
    try:
        match = re.search(r"```json\s*(\{.*\}|\[.*\])\s*```", text, re.DOTALL)
        if match:
            return json.loads(match.group(1))
        return json.loads(text)
    except Exception as e:
        logger.warning(f"Failed to parse JSON from GPT response: {e}")
        return []
