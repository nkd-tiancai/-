# d:/claude code/b站项目/Streamlit_app/utils/data.py
"""数据管理模块 - 统一数据接口"""
import json
import hashlib
import pandas as pd
from pathlib import Path
from dataclasses import dataclass
from typing import Optional
from datetime import datetime

# 异常类定义
class BilibiliAppError(Exception):
    """应用基础异常"""
    pass

class DataNotFoundError(BilibiliAppError):
    """数据文件不存在"""
    pass

class DataValidationError(BilibiliAppError):
    """数据校验失败"""
    pass

@dataclass
class ValidationResult:
    """校验结果"""
    is_valid: bool
    errors: list[str]
    warnings: list[str]
    stats: dict

class DataManager:
    """统一数据管理器"""

    REQUIRED_FIELDS = [
        'title', 'bvid', 'play_count', 'like_count',
        'coin_count', 'favorite_count', 'share_count',
        'up_follower_count', 'up_name', 'crawl_time'
    ]

    def __init__(self, data_path: Optional[Path] = None):
        from config import get_config
        self.config = get_config()
        self._data_path = data_path or self.config.data_path
        self._file_hash: Optional[str] = None

    def _compute_hash(self) -> str:
        """计算文件MD5哈希"""
        if not self._data_path.exists():
            return ""
        with open(self._data_path, 'rb') as f:
            return hashlib.md5(f.read()).hexdigest()

    def has_changed(self) -> bool:
        """检测数据文件是否变化"""
        current_hash = self._compute_hash()
        if current_hash and current_hash != self._file_hash:
            self._file_hash = current_hash
            return True
        return False

    def load_raw(self) -> list[dict]:
        """加载原始数据"""
        if not self._data_path.exists():
            raise DataNotFoundError(f"数据文件不存在: {self._data_path}")

        with open(self._data_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def load(self) -> pd.DataFrame:
        """加载数据为DataFrame"""
        raw = self.load_raw()
        df = pd.DataFrame(raw)

        # 数据清洗
        df = df[df['play_count'] > 0] if 'play_count' in df.columns else df

        return df

    def _clean_duration(self, d) -> int:
        """清洗时长字段"""
        try:
            parts = str(d).split(':')
            if len(parts) == 2:
                return int(parts[0]) * 60 + int(parts[1])
            if len(parts) == 3:
                return int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
            return int(d) if str(d).isdigit() else 0
        except Exception:
            return 0

    def enrich(self, df: pd.DataFrame) -> pd.DataFrame:
        """数据 enrichment - 添加派生字段"""
        df = df.copy()

        # 时长标准化
        if 'duration' in df.columns and 'duration_seconds' not in df.columns:
            df['duration_seconds'] = df['duration'].apply(self._clean_duration)

        # 派生字段
        if 'play_count' in df.columns:
            df['engagement_score'] = (
                df['like_count'] * 0.5 +
                df['share_count'] * 0.3 +
                df['coin_count'] * 0.2
            ) / (df['play_count'] + 1)

        if 'duration_seconds' in df.columns:
            df['duration_minutes'] = df['duration_seconds'] / 60

        # 互动率
        for col in ['like_count', 'share_count', 'coin_count']:
            if col in df.columns:
                ratio_col = col.replace('_count', '_ratio')
                if ratio_col not in df.columns:
                    df[ratio_col] = df[col] / (df['play_count'] + 1)

        return df

    def validate(self, df: Optional[pd.DataFrame] = None) -> ValidationResult:
        """数据完整性校验"""
        if df is None:
            try:
                df = self.load()
            except DataNotFoundError:
                return ValidationResult(
                    is_valid=False,
                    errors=[f"数据文件不存在: {self._data_path}"],
                    warnings=[],
                    stats={}
                )

        errors = []
        warnings = []

        # 必填字段检查
        for field in self.REQUIRED_FIELDS:
            if field not in df.columns:
                errors.append(f"缺少必填字段: {field}")

        # 数值字段范围检查
        numeric_fields = ['play_count', 'like_count', 'coin_count', 'share_count', 'up_follower_count']
        for field in numeric_fields:
            if field in df.columns:
                if (df[field] < 0).any():
                    warnings.append(f"{field} 存在负值")
                if df[field].isna().any():
                    warnings.append(f"{field} 存在缺失值")

        # 统计信息
        stats = {
            'total_records': len(df),
            'unique_bvid': df['bvid'].nunique() if 'bvid' in df.columns else 0,
            'play_stats': {
                'mean': float(df['play_count'].mean()) if 'play_count' in df.columns else 0,
                'median': float(df['play_count'].median()) if 'play_count' in df.columns else 0,
                'max': int(df['play_count'].max()) if 'play_count' in df.columns else 0,
            } if 'play_count' in df.columns else {}
        }

        return ValidationResult(
            is_valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            stats=stats
        )

    def merge(self, new_data: list[dict]) -> tuple[int, int]:
        """
        智能合并新数据
        - 相同bvid保留最新crawl_time记录
        - 返回 (合并后总数, 新增数)
        """
        if not new_data:
            return 0, 0

        # 加载现有数据
        try:
            existing = self.load_raw()
        except DataNotFoundError:
            existing = []

        # 转换为DataFrame便于处理
        existing_df = pd.DataFrame(existing)
        new_df = pd.DataFrame(new_data)

        # 提取bvid和crawl_time用于去重
        if 'bvid' not in new_df.columns or 'crawl_time' not in new_df.columns:
            raise DataValidationError("新数据缺少bvid或crawl_time字段")

        # 合并去重：相同bvid保留最新crawl_time
        combined = pd.concat([existing_df, new_df], ignore_index=True)
        combined['crawl_time_dt'] = pd.to_datetime(combined['crawl_time'], errors='coerce')
        combined = combined.sort_values('crawl_time_dt', ascending=False)
        combined = combined.drop_duplicates(subset=['bvid'], keep='first')
        combined = combined.drop(columns=['crawl_time_dt'])

        # 统计
        existing_bvids = set(existing_df['bvid'].unique()) if len(existing_df) > 0 else set()
        new_bvids = set(new_df['bvid'].unique())
        new_count = len(new_bvids - existing_bvids)

        # 保存
        self.save(combined.to_dict('records'))

        return len(combined), new_count

    def save(self, data: list[dict]) -> None:
        """保存数据"""
        self._data_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self._data_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # 更新hash
        self._file_hash = self._compute_hash()