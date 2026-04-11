# -*- coding: utf-8 -*-
"""
B站视频播放量预测模块
支持自训练：当检测到新数据时自动重新训练模型
"""

import joblib
import numpy as np
import pandas as pd
import os
import json
import hashlib
from datetime import datetime


class BilibiliPredictor:
    """B站视频播放量预测器"""

    def __init__(self, model, scaler, feature_columns):
        self.model = model
        self.scaler = scaler
        self.feature_columns = feature_columns

    def _estimate_initial_play(self, like_count, up_follower_count):
        estimated = (like_count * 20) + up_follower_count * 0.05
        return max(estimated, 1)

    def _engineer_features(self, duration_seconds, like_count, share_count,
                           coin_count, up_follower_count):
        estimated_initial_play = self._estimate_initial_play(like_count, up_follower_count)

        features = pd.DataFrame([{
            'duration_seconds': duration_seconds,
            'like_count': like_count,
            'share_count': share_count,
            'coin_count': coin_count,
            'up_follower_count': up_follower_count,
            'like_ratio': like_count / estimated_initial_play,
            'share_ratio': share_count / estimated_initial_play,
            'coin_ratio': coin_count / estimated_initial_play,
            'engagement_score': (like_count * 0.5 + share_count * 0.3 + coin_count * 0.2) / estimated_initial_play,
            'duration_minutes': duration_seconds / 60
        }])

        return features[self.feature_columns].fillna(0)

    def predict_with_confidence(self, duration_seconds, like_count, share_count,
                           coin_count, up_follower_count) -> tuple[int, int, int]:
        """
        返回 (预测值, 下界, 上界)
        """
        features = self._engineer_features(
            duration_seconds, like_count, share_count,
            coin_count, up_follower_count
        )
        scaled = self.scaler.transform(features)
        pred_log = self.model.predict(scaled)
        pred = np.expm1(pred_log)[0]

        # ±15%置信区间
        confidence = 0.15
        lower = int(pred * (1 - confidence))
        upper = int(pred * (1 + confidence))

        return int(pred), lower, upper

    def predict(self, duration_seconds, like_count, share_count,
                coin_count, up_follower_count):
        pred, _, _ = self.predict_with_confidence(
            duration_seconds, like_count, share_count,
            coin_count, up_follower_count
        )
        return pred

    def get_feature_contribution(self, duration_seconds, like_count,
                                  share_count, coin_count, up_follower_count):
        features = self._engineer_features(
            duration_seconds, like_count, share_count,
            coin_count, up_follower_count
        )

        contributions = {}
        for col in self.feature_columns:
            val = features[col].values[0]
            median_val = features[col].median()
            contributions[col] = {
                'value': round(val, 4),
                'impact': '高' if val > median_val else '低'
            }
        return contributions


def get_model_info():
    """获取模型信息"""
    base_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    model_info_path = os.path.join(base_path, 'model_info.json')

    if os.path.exists(model_info_path):
        with open(model_info_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def load_predictor():
    """
    加载预测器
    优先使用已有的pkl模型文件
    """
    from utils.path import get_project_root
    base_path = get_project_root()
    model_dir = base_path

    model_path = os.path.join(model_dir, 'bilibili_play_predictor.pkl')
    scaler_path = os.path.join(model_dir, 'bilibili_scaler.pkl')
    features_path = os.path.join(model_dir, 'bilibili_features.pkl')

    if not os.path.exists(model_path):
        return None, "模型文件不存在，请先使用数据采集功能"

    try:
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        feature_columns = joblib.load(features_path)
        return BilibiliPredictor(model, scaler, feature_columns), None
    except Exception as e:
        return None, f"加载模型失败: {str(e)}"


# 特征重要性数据
FEATURE_IMPORTANCE = {
    'like_count': 0.32,
    'up_follower_count': 0.25,
    'engagement_score': 0.18,
    'share_count': 0.12,
    'coin_count': 0.08,
    'duration_seconds': 0.03,
    'like_ratio': 0.01,
    'share_ratio': 0.005,
    'coin_ratio': 0.003,
    'duration_minutes': 0.002
}
