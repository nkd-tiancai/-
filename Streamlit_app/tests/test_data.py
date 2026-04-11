# d:/claude code/b站项目/Streamlit_app/tests/test_data.py
import pytest
import json
import tempfile
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from utils.data import DataManager, DataNotFoundError, ValidationResult

@pytest.fixture
def temp_data_file():
    temp_path = None
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8') as f:
        temp_path = Path(f.name)
        json.dump([
            {"bvid": "BV001", "title": "Test 1", "play_count": 1000, "like_count": 100,
             "coin_count": 50, "share_count": 20, "favorite_count": 30,
             "up_follower_count": 5000, "up_name": "TestUP", "crawl_time": "2026-04-10 10:00:00",
             "duration": "05:30"},
            {"bvid": "BV002", "title": "Test 2", "play_count": 2000, "like_count": 200,
             "coin_count": 100, "share_count": 40, "favorite_count": 60,
             "up_follower_count": 10000, "up_name": "TestUP2", "crawl_time": "2026-04-10 11:00:00",
             "duration": "10:45"}
        ], f)
        f.flush()
    yield temp_path
    if temp_path and temp_path.exists():
        temp_path.unlink()

def test_load_raw(temp_data_file):
    dm = DataManager(data_path=temp_data_file)
    data = dm.load_raw()
    assert len(data) == 2
    assert data[0]['bvid'] == "BV001"

def test_load_returns_dataframe(temp_data_file):
    dm = DataManager(data_path=temp_data_file)
    df = dm.load()
    assert len(df) == 2

def test_validate_success(temp_data_file):
    dm = DataManager(data_path=temp_data_file)
    result = dm.validate()
    assert result.is_valid
    assert len(result.errors) == 0

def test_merge_with_existing(temp_data_file):
    dm = DataManager(data_path=temp_data_file)
    new_data = [
        {"bvid": "BV003", "title": "Test 3", "play_count": 3000, "like_count": 300,
         "coin_count": 150, "share_count": 60, "favorite_count": 90,
         "up_follower_count": 15000, "up_name": "TestUP3", "crawl_time": "2026-04-10 12:00:00"}
    ]
    total, new_count = dm.merge(new_data)
    assert total == 3
    assert new_count == 1

def test_merge_updates_existing_bvid(temp_data_file):
    dm = DataManager(data_path=temp_data_file)
    # 添加相同bvid但更新的数据
    new_data = [
        {"bvid": "BV001", "title": "Test 1 Updated", "play_count": 1500, "like_count": 150,
         "coin_count": 75, "share_count": 30, "favorite_count": 45,
         "up_follower_count": 6000, "up_name": "TestUP", "crawl_time": "2026-04-10 13:00:00"}
    ]
    total, new_count = dm.merge(new_data)
    # 总数不变，但BV001被更新
    assert total == 2
    assert new_count == 0
    # 验证BV001已更新
    dm2 = DataManager(data_path=temp_data_file)
    df = dm2.load()
    bv001_play = df[df['bvid'] == 'BV001']['play_count'].iloc[0]
    assert int(bv001_play) == 1500

def test_enrich_adds_fields(temp_data_file):
    dm = DataManager(data_path=temp_data_file)
    df = dm.load()
    df = dm.enrich(df)
    assert 'engagement_score' in df.columns
    assert 'duration_minutes' in df.columns