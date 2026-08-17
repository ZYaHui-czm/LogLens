from src.parser import parse_log
from src.exception import LogFileNotFoundError
import pytest


def test_total():
    entries = parse_log("sample.log")
    assert len(entries) == 24
    assert entries[0].level == "INFO"

def test_FileNotFound():
    with pytest.raises(LogFileNotFoundError):
        parse_log("123.log")

def test_empty():
    assert parse_log("empty.log") == []