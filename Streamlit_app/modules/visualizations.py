# -*- coding: utf-8 -*-
"""可视化模块 - 霓虹图表风格"""
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from components.charts import (
    setup_cyberpunk_style,
    add_neon_glow,
    plot_correlation_heatmap as _heatmap,
    plot_play_distribution as _dist,
    plot_scatter_relationship as _scatter,
    plot_feature_importance as _feature
)

def get_data_summary(df):
    """获取数据摘要"""
    return {
        'total_videos': len(df),
        'avg_play': df['play_count'].mean() if 'play_count' in df.columns else 0,
        'median_play': df['play_count'].median() if 'play_count' in df.columns else 0,
        'unique_up': df['up_name'].nunique() if 'up_name' in df.columns else 0,
        'max_play': df['play_count'].max() if 'play_count' in df.columns else 0,
        'min_play': df['play_count'].min() if 'play_count' in df.columns else 0,
        'total_likes': df['like_count'].sum() if 'like_count' in df.columns else 0,
        'avg_engagement': df['engagement_score'].mean() if 'engagement_score' in df.columns else 0
    }

# 保留兼容性 - 包装调用charts模块
def plot_correlation_heatmap(df, ax=None, figsize=(12, 10)):
    setup_cyberpunk_style()
    return _heatmap(df, ax, figsize)

def plot_play_distribution(df, ax=None, figsize=(10, 6)):
    setup_cyberpunk_style()
    return _dist(df, ax, figsize)

def plot_scatter_relationship(df, x_col, y_col, ax=None):
    setup_cyberpunk_style()
    return _scatter(df, x_col, y_col, ax)

def plot_feature_importance(ax=None, figsize=(10, 6)):
    setup_cyberpunk_style()
    return _feature(ax, figsize)

def plot_top_up_masters(df, n=10, ax=None):
    """UP主排行榜"""
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 8))
    setup_cyberpunk_style()

    up_stats = df.groupby('up_name').agg({
        'play_count': 'sum',
        'title': 'count'
    }).rename(columns={'title': 'video_count'})
    up_stats = up_stats.sort_values('play_count', ascending=False).head(n)

    bars = ax.barh(range(len(up_stats)), up_stats['play_count'], color='#00f5ff', alpha=0.8)
    ax.set_yticks(range(len(up_stats)))
    ax.set_yticklabels(up_stats.index, fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel('总播放量', fontsize=10)
    ax.set_title(f'TOP {n} UP主', color='#00f5ff', fontsize=14, fontweight='bold')
    add_neon_glow(ax, '#00f5ff')

    for i, (bar, (_, row)) in enumerate(zip(bars, up_stats.iterrows())):
        ax.text(bar.get_width() + 1000, bar.get_y() + bar.get_height()/2,
                f'{row["play_count"]:,.0f} ({row["video_count"]}视频)',
                va='center', fontsize=8, color='#e0e6ed')

    return ax

def plot_duration_vs_play(df, ax=None):
    """时长vs播放量"""
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 6))
    setup_cyberpunk_style()

    df['duration_minutes'] = df['duration_seconds'] / 60

    # 按时长分组
    bins = [0, 3, 5, 10, 20, 30, 60, float('inf')]
    labels = ['<3', '3-5', '5-10', '10-20', '20-30', '30-60', '>60']
    df['duration_range'] = pd.cut(df['duration_minutes'], bins=bins, labels=labels)

    grouped = df.groupby('duration_range', observed=True)['play_count'].median()

    bars = ax.bar(range(len(grouped)), grouped.values, color='#ff6b00', alpha=0.8)
    ax.set_xticks(range(len(grouped)))
    ax.set_xticklabels(labels)
    ax.set_xlabel('时长（分钟）', fontsize=10)
    ax.set_ylabel('播放量中位数', fontsize=10)
    ax.set_title('时长 vs 播放量中位数', color='#ff6b00', fontsize=14, fontweight='bold')
    add_neon_glow(ax, '#ff6b00')

    return ax

def plot_engagement_distribution(df, ax=None):
    """互动得分分布"""
    if ax is None:
        fig, ax = plt.subplots(figsize=(10, 6))
    setup_cyberpunk_style()

    scores = df['engagement_score'].dropna()

    ax.hist(scores, bins=50, color='#bf5fff', alpha=0.8, edgecolor='#bf5fff')
    ax.axvline(scores.median(), color='#ff0080', linestyle='--', linewidth=2,
               label=f'中位数: {scores.median():.4f}')
    ax.set_xlabel('互动得分', fontsize=10)
    ax.set_ylabel('视频数量', fontsize=10)
    ax.set_title('互动得分分布', color='#bf5fff', fontsize=14, fontweight='bold')
    ax.legend(loc='upper right')
    add_neon_glow(ax, '#bf5fff')

    return ax