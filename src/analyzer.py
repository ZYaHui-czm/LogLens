from collections import Counter
from src.log_entry import LogEntry
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def build_df(entries: list[LogEntry]) -> pd.DataFrame:
    df = pd.DataFrame(e.__dict__ for e in entries)
    if df.empty:
        return df
    df["dt"] = pd.to_datetime(df["timestamp"])
    return df

def analyze_logs(entries: list[LogEntry]) -> dict:
    df = build_df(entries)
    if df.empty:
        return {"total": 0, 
                "error_count": 0,
                "level_counts": {},
                "hourly_errors": {},
                "error_sources": {},
                "top_messages": [],
                "day_errors": {}}
    
    errors = df[df["level"] == "ERROR"]
    hourly_errors = errors["dt"].dt.hour.value_counts().sort_index()
    hourly_errors = hourly_errors.reindex(range(24), fill_value=0)
    day_errors = errors["dt"].dt.strftime("%Y-%m-%d").value_counts().sort_index()

    result = {
        "total": len(df),
        "error_count": len(errors),
        "level_counts": df["level"].value_counts().to_dict(),
        "hourly_errors": hourly_errors.to_dict(),
        "error_sources": errors["source"].value_counts().head(5).to_dict(),
        "top_messages": Counter(errors["message"]).most_common(5),
        "day_errors": day_errors.to_dict()
    }
    logger.info(f"分析完成:总计{result['total']}条，有{result['error_count']}条ERROR")
    return result
