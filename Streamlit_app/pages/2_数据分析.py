# -*- coding: utf-8 -*-
"""
B站视频数据分析页面 - 赛博朋克风格
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sys
import os
import json

# 添加模块路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from components.cyberpunk import inject_cyberpunk_css
from components.cards import cyber_card, cyber_metric_card
from components.charts import (
    plot_correlation_heatmap, plot_play_distribution,
    plot_scatter_relationship, plot_feature_importance
)
from utils.data import DataManager

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 注入CSS
inject_cyberpunk_css()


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


@st.cache_data
def load_data():
    """加载数据（带缓存）"""
    dm = DataManager()
    df = dm.load()
    df = dm.enrich(df)
    return df


def main():
    st.title("📊 B站视频数据分析")

    try:
        df = load_data()
        st.markdown(f"基于 **{len(df)}条** 真实视频数据的统计分析")
    except Exception as e:
        st.error(f"加载数据失败: {e}")
        st.info("请先使用「数据采集」功能获取数据")
        return

    st.markdown("---")

    # 数据概览指标
    summary = get_data_summary(df)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("总视频数", f"{summary['total_videos']:,}")
    col2.metric("平均播放量", f"{summary['avg_play']:,.0f}")
    col3.metric("播放量中位数", f"{summary['median_play']:,.0f}")
    col4.metric("UP主数量", f"{summary['unique_up']:,}")

    st.markdown("---")

    # 主内容区 - Tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📋 数据概览",
        "🔥 相关性热力图",
        "📈 分布与散点图",
        "🏆 TOP排行"
    ])

    with tab1:
        st.subheader("数据明细")

        display_cols = ['title', 'up_name', 'play_count', 'like_count',
                        'share_count', 'coin_count', 'up_follower_count']
        st.dataframe(
            df[display_cols].sort_values('play_count', ascending=False),
            use_container_width=True,
            height=400
        )

    with tab2:
        st.subheader("相关性热力图")

        fig, ax = plt.subplots(figsize=(12, 10))
        plot_correlation_heatmap(df, ax=ax)
        st.pyplot(fig)

        st.markdown("""
        **解读：**
        - 🎯 播放量与点赞数相关性最强（深红色）
        - 👥 粉丝数与播放量呈正相关
        - 💰 投币、分享、收藏之间相互关联
        """)

    with tab3:
        st.subheader("播放量分布")

        fig, ax = plt.subplots(figsize=(10, 6))
        plot_play_distribution(df, ax=ax)
        st.pyplot(fig)

        st.markdown("---")
        st.subheader("散点图分析")

        fig, axes = plt.subplots(2, 2, figsize=(14, 12))

        plot_scatter_relationship(df, 'up_follower_count', 'play_count', axes[0, 0], color='cyan')
        plot_scatter_relationship(df, 'like_count', 'play_count', axes[0, 1], color='pink')
        plot_scatter_relationship(df, 'duration_seconds', 'play_count', axes[1, 0], color='orange')
        plot_scatter_relationship(df, 'coin_count', 'play_count', axes[1, 1], color='green')

        plt.tight_layout()
        st.pyplot(fig)

    with tab4:
        st.subheader("高播放量视频TOP 10")

        top_videos = df.nlargest(10, 'play_count')[
            ['title', 'up_name', 'play_count', 'like_count', 'share_count']
        ]
        st.dataframe(top_videos, use_container_width=True)

        st.markdown("---")

        # UP主统计
        st.subheader("UP主播放量排行")

        up_stats = df.groupby('up_name').agg({
            'play_count': ['sum', 'mean', 'count']
        }).round(0)
        up_stats.columns = ['总播放量', '平均播放量', '视频数']
        up_stats = up_stats.sort_values('总播放量', ascending=False).head(10)

        st.dataframe(up_stats, use_container_width=True)


if __name__ == "__main__":
    main()