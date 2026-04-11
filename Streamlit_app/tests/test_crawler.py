# d:/claude code/b站项目/Streamlit_app/tests/test_crawler.py
import pytest
import requests
from unittest.mock import patch, MagicMock
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from modules.crawler import BilibiliCrawler, CrawlConfig, CrawlResult

def test_crawler_config_defaults():
    config = CrawlConfig()
    assert config.keyword == "金铲铲"
    assert config.max_pages == 5

def test_duration_labels():
    assert BilibiliCrawler.DURATION_LABELS["0"] == "全部"
    assert BilibiliCrawler.DURATION_LABELS["1"] == "10分钟以下"

def test_order_labels():
    assert BilibiliCrawler.ORDER_LABELS["pubdate"] == "最新上传"

@patch('modules.crawler.requests.get')
def test_safe_request_success(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = {"code": 0, "data": {}}
    mock_get.return_value = mock_response

    crawler = BilibiliCrawler()
    result = crawler._safe_request("https://example.com")
    assert result == {"code": 0, "data": {}}

@patch('modules.crawler.requests.get')
def test_safe_request_retry_on_error(mock_get):
    mock_get.side_effect = requests.exceptions.JSONDecodeError("test", "test", 0)
    crawler = BilibiliCrawler()
    result = crawler._safe_request("https://example.com")
    assert result is None