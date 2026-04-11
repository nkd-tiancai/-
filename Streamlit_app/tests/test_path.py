# d:/claude code/b站项目/Streamlit_app/tests/test_path.py
import pytest
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.path import get_project_root, get_data_path, ensure_dir

def test_get_project_root():
    root = get_project_root()
    assert isinstance(root, Path)

def test_get_data_path():
    data_path = get_data_path()
    assert data_path.name == "bilibili_data_api.json"

def test_ensure_dir():
    with tempfile.TemporaryDirectory() as tmpdir:
        test_dir = Path(tmpdir) / "test" / "nested"
        result = ensure_dir(test_dir)
        assert result.exists()
        assert result.is_dir()