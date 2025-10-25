from openai import AsyncOpenAI
from config.config import OPENAI_API_KEY
from utils.logger import get_logger
from utils.helpers import extract_json_from_response

logger = get_logger("insights")
client = AsyncOpenAI(api_key=OPENAI_API_KEY)

async def generate(summary: dict):
    prompt = f"""
    Based on the following processed logs and metrics, generate insights, bottlenecks, recommendations,
    health_status, alerts, performance_score, component_health, and optimization_priority dynamically.

    Input:
    {summary}
    
    Output as pure JSON.
    """
    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    try:
        logger.info("=== RAW INSIGHTS RESPONSE START ===")
        logger.info(response.json())
        logger.info("=== RAW INSIGHTS RESPONSE END ===")
    except Exception as e:
        logger.error(f"Failed to log insights response: {e}")

    text = response.choices[0].message.content
    insights_json = extract_json_from_response(text)
    return insights_json
