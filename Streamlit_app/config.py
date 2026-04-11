# d:/claude code/b站项目/Streamlit_app/config.py
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

@dataclass
class AppConfig:
    """B站视频分析应用配置"""
    base_path: Path
    data_file: str = "bilibili_data_api.json"
    model_dir: str = "."
    model_file: str = "bilibili_play_predictor.pkl"
    scaler_file: str = "bilibili_scaler.pkl"
    features_file: str = "bilibili_features.pkl"
    model_info_file: str = "model_info.json"

    # 采集参数
    crawl_pages_max: int = 20
    crawl_timeout: int = 10
    crawl_retry: int = 3

    # 预测参数
    prediction_confidence: float = 0.15  # ±15%

    # 路径属性（computed）
    @property
    def data_path(self) -> Path:
        return self.base_path / self.data_file

    @property
    def model_info_path(self) -> Path:
        return self.base_path / self.model_info_file

    @property
    def model_path(self) -> Path:
        return Path(self.model_dir) / self.model_file

    @property
    def scaler_path(self) -> Path:
        return Path(self.model_dir) / self.scaler_file

    @property
    def features_path(self) -> Path:
        return Path(self.model_dir) / self.features_file

_config: Optional[AppConfig] = None

def get_config() -> AppConfig:
    """获取全局配置（单例）"""
    global _config
    if _config is None:
        # 自动检测项目根目录
        _config = AppConfig(base_path=Path(__file__).parent.parent)
    return _config