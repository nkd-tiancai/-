# d:/claude code/b站项目/Streamlit_app/tests/test_config.py
import pytest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from config import AppConfig, get_config

def test_config_defaults():
    config = AppConfig(base_path=Path("/tmp/test"))
    assert config.crawl_pages_max == 20
    assert config.prediction_confidence == 0.15

def test_config_paths():
    config = AppConfig(base_path=Path("/data"))
    assert config.data_path == Path("/data/bilibili_data_api.json")
    assert config.model_info_path == Path("/data/model_info.json")

def test_singleton():
    config1 = get_config()
    config2 = get_config()
    assert config1 is config2