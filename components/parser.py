from openai import AsyncOpenAI
from config.config import OPENAI_API_KEY
from utils.helpers import extract_json_from_response 
from utils.logger import get_logger

logger = get_logger("parser")
client = AsyncOpenAI(api_key=OPENAI_API_KEY)

async def parse_logs(logs: str):
    prompt = f"""
    Parse the following logs into structured JSON with keys:
    [timestamp, level, message, source, context]
    Logs:
    {logs}
    """
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )

    # Log raw GPT response
    try:
        logger.info("=== RAW AI RESPONSE START ===")
        logger.info(response.json())
        logger.info("=== RAW AI RESPONSE END ===")
    except Exception as e:
        logger.error(f"Failed to log AI response: {e}")

    # Extract JSON dynamically
    text = response.choices[0].message.content
    parsed_logs = extract_json_from_response(text)
    if not parsed_logs:
        parsed_logs = [{"raw_text": text}]
    return parsed_logs

def apply_business_rules(logs):
    # Apply rules dynamically based on log content
    for log in logs:
        msg = log.get("message", "").lower()
        if "error" in msg:
            log["rule_tag"] = "ERROR"
        elif "timeout" in msg:
            log["rule_tag"] = "PERFORMANCE"
        elif "unauthorized" in msg:
            log["rule_tag"] = "SECURITY"
        else:
            log["rule_tag"] = "NORMAL"
    return logs
