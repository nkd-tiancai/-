# d:/claude code/b站项目/Streamlit_app/utils/path.py
from pathlib import Path
from functools import lru_cache
from config import get_config

@lru_cache(maxsize=1)
def get_project_root() -> Path:
    """获取项目根目录（b站项目/）"""
    config = get_config()
    return config.base_path

@lru_cache(maxsize=1)
def get_streamlit_app_dir() -> Path:
    """获取Streamlit_app目录"""
    return Path(__file__).parent.parent

def get_data_path() -> Path:
    """获取数据文件路径"""
    return get_project_root() / "bilibili_data_api.json"

def get_model_path(filename: str) -> Path:
    """获取模型相关文件路径"""
    return get_project_root() / filename

def ensure_dir(path: Path) -> Path:
    """确保目录存在"""
    path.mkdir(parents=True, exist_ok=True)
    return path