from components import parser, embeddings, clustering, anomaly, correlation, insights
from utils.logger import get_logger
import numpy as np

logger = get_logger("engine")

async def run_pipeline(logs: str):
    # Stage 1: Parse logs
    logger.info("Stage 1: Parsing logs with GPT-4...")
    parsed = await parser.parse_logs(logs)
    if not isinstance(parsed, list):
        parsed = [parsed]

    # Stage 2: Business rules
    logger.info("Stage 2: Applying business rules...")
    processed = parser.apply_business_rules(parsed)

    # Stage 3: Generate embeddings
    logger.info("Stage 3: Generating embeddings...")
    vectors = await embeddings.create_embeddings(processed)

    # Stage 4+: Continue only if embeddings exist
    summary = {"parsed_logs": processed, "total_logs": len(processed)}

    if vectors.shape[0] > 0:
        logger.info("Stage 4: Analyzing clusters...")
        cluster_ids = clustering.assign_clusters(vectors)
        for i, log in enumerate(processed):
            log["cluster_id"] = int(cluster_ids[i]) if i < len(cluster_ids) else None

        logger.info("Stage 5: Detecting anomalies...")
        anomalies = anomaly.detect(vectors)
        for i, log in enumerate(processed):
            log["anomaly"] = bool(anomalies[i]) if i < len(anomalies) else False

        logger.info("Stage 6: Detecting correlations...")
        summary["correlations"] = correlation.find(processed)
    else:
        logger.warning("No embeddings found — skipping clustering, anomaly, correlation.")

    # Stage 7: Dynamic insights
    logger.info("Stage 7: Generating insights...")
    summary["insights"] = await insights.generate(summary)

    return summary
