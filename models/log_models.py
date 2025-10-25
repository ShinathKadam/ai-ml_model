from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class LogEntry(BaseModel):
    timestamp: Optional[str]
    level: Optional[str]
    message: str
    source: Optional[str]
    context: Optional[Dict[str, Any]]
    rule_tag: Optional[str] = None
    cluster_id: Optional[int] = None
    anomaly: Optional[bool] = False


class AnalysisResult(BaseModel):
    parsed_logs: List[LogEntry]
    correlations: Dict[str, int]
    total_logs: int
    insights: Dict[str, Any]
