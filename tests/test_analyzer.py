from src.analyzer import analyze_logs
from src.parser import parse_log
import pytest


def test_default():
    keys = ["total", "error_count", "level_counts", "hourly_errors", "error_sources", "top_messages", "day_errors"]
    r = analyze_logs(parse_log("sample.log"))
    for key in keys:
        assert key in r

def test_empty():
    entries = []
    key_value = {"total": 0, 
                "error_count": 0,
                "level_counts": {},
                "hourly_errors": {},
                "error_sources": {},
                "top_messages": [],
                "day_errors": {}}
    result = analyze_logs(entries)
    for key, value in key_value.items():
        assert result[key] == value