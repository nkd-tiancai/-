# d:/claude code/b站项目/Streamlit_app/tests/test_logging.py
import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.logging import setup_logger, get_logger, LogLevel

def test_setup_logger():
    logger = setup_logger("test_logger", LogLevel.DEBUG)
    assert logger.name == "test_logger"
    assert logger.level == LogLevel.DEBUG

def test_get_logger_returns_same():
    logger1 = get_logger("same_logger")
    logger2 = get_logger("same_logger")
    assert logger1 is logger2

def test_logger_has_handlers():
    logger = setup_logger("handler_test", LogLevel.INFO)
    assert len(logger.handlers) >= 1