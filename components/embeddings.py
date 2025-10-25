from openai import AsyncOpenAI
import numpy as np
from config.config import OPENAI_API_KEY
from utils.logger import get_logger
import json

logger = get_logger("embeddings")
client = AsyncOpenAI(api_key=OPENAI_API_KEY)


async def create_embeddings(logs):
    texts = [l["message"] for l in logs if l.get("message")]
    if not texts:
        logger.warning("No messages found for embeddings.")
        return np.empty((0, 1536))

    response = await client.embeddings.create(
        model="text-embedding-3-small",
        input=texts,
    )

    # Log the full embedding response
    try:
        logger.info("=== RAW EMBEDDING RESPONSE START ===")
        logger.info(json.dumps(response.to_dict(), indent=2))
        logger.info("=== RAW EMBEDDING RESPONSE END ===")
    except Exception as e:
        logger.error(f"Failed to log embedding response: {e}")

    return np.array([d.embedding for d in response.data])
