import re
import json
import logging

logger = logging.getLogger("utils")

def extract_json_from_response(text: str):
    """
    Extract JSON from GPT-4 response (handles ```json blocks``` or raw text)
    Returns Python object (list/dict) or empty list if parsing fails.
    """
    try:
        # Match ```json ... ``` blocks
        match = re.search(r"```json\s*(\{.*\}|\[.*\])\s*```", text, re.DOTALL)
        if match:
            return json.loads(match.group(1))
        # Try parsing directly
        return json.loads(text)
    except Exception as e:
        logger.warning(f"Failed to parse JSON from GPT response: {e}")
        return []
