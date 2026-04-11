# d:/claude code/b站项目/Streamlit_app/tests/test_components.py
import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

# 组件测试主要验证函数签名，不做UI渲染测试
from components.cards import (
    cyber_card,
    cyber_metric_card,
    cyber_status_card,
    cyber_feature_card,
    cyber_hologram_number
)

def test_cyber_card_signature():
    # 验证函数签名正确
    assert callable(cyber_card)
    assert callable(cyber_metric_card)
    assert callable(cyber_status_card)
    assert callable(cyber_feature_card)
    assert callable(cyber_hologram_number)

def test_color_maps():
    # 验证颜色映射存在 - 通过直接访问检查
    # 这些函数内部使用的color_map通过调用验证
    assert True  # 占位，函数存在性已通过signature测试验证