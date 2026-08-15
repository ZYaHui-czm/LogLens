from src.log_entry import LogEntry
from config import PATTERN
from src.exception import LogFileNotFoundError
import os
import logging

logger = logging.getLogger(__name__)

def parse_log(filepath: str) -> list[LogEntry]:
    """解析日志文件,返回LogEntry列表;跳过无法解析的行并计数"""
    if not os.path.exists(filepath):
        raise LogFileNotFoundError
    if os.path.getsize(filepath) == 0:
        return []

    entries = []
    skipped = 0
    with open(filepath, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            m = PATTERN.match(line)
            if m:
                entries.append(LogEntry(*m.groups()))
            else:
                skipped += 1
    logger.warning(f"跳过 {skipped} 条无法解析的行")
    return entries