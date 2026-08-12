from src.log_entry import LogEntry
import re
import os


class LogFileNotFoundError(FileNotFoundError):
    def __init__(self):
        super().__init__(f'日志文件不存在')


PATTERN = re.compile(r'^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (INFO|WARN|ERROR|DEBUG) (\w+) (.+)$')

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

    return entries