# -*- coding: utf-8 -*-
"""
B站视频优化建议页面 - 赛博朋克风格
基于数据分析给出发布策略建议
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from components.cyberpunk import inject_cyberpunk_css
from components.cards import cyber_card, cyber_metric_card
from utils.data import DataManager

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 注入CSS
inject_cyberpunk_css()


def get_duration_analysis(df):
    """分析不同时长区间的表现"""
    df = df.copy()
    df['duration_min'] = df['duration_seconds'] / 60

    bins = [0, 3, 5, 10, 20, 30, 60, float('inf')]
    labels = ['<3分钟', '3-5分钟', '5-10分钟', '10-20分钟', '20-30分钟', '30-60分钟', '>60分钟']
    df['duration_range'] = pd.cut(df['duration_min'], bins=bins, labels=labels)

    stats = df.groupby('duration_range', observed=True).agg({
        'play_count': ['mean', 'median', 'count'],
        'engagement_score': 'mean',
        'like_count': 'mean',
    }).round(0)

    stats.columns = ['平均播放', '中位数播放', '视频数', '平均互动率', '平均点赞']
    return stats


def get_engagement_benchmarks(df):
    """计算互动率基准"""
    return {
        'like_rate': (df['like_count'] / df['play_count']).median(),
        'share_rate': (df['share_count'] / df['play_count']).median(),
        'coin_rate': (df['coin_count'] / df['play_count']).median(),
        'favorite_rate': (df['favorite_count'] / df['play_count']).median(),
        'engagement_score': df['engagement_score'].median(),
    }


@st.cache_data
def load_data():
    """加载数据（带缓存）"""
    dm = DataManager()
    df = dm.load()
    df = dm.enrich(df)
    return df


def main():
    st.title("💡 内容优化建议")
    st.markdown("基于数据分析，为您的视频创作和发布提供策略建议")
    st.markdown("---")

    try:
        df = load_data()
    except Exception as e:
        st.error(f"加载数据失败: {e}")
        st.info("请先使用「数据采集」功能获取数据")
        return

    # 侧边栏：UP主信息输入
    with st.sidebar:
        st.markdown("### 🎯 您的频道信息")
        st.caption("输入您的数据，获取个性化建议")

        input_followers = st.number_input(
            "粉丝数",
            min_value=0,
            value=10000,
            step=1000,
            help="您的B站粉丝数量"
        )

        st.markdown("---")

        if input_followers > 0:
            up_level = "小透明(<1千)" if input_followers < 1000 else \
                       "新人UP(1千-1万)" if input_followers < 10000 else \
                       "成长UP(1万-10万)" if input_followers < 100000 else \
                       "头部UP(10万-50万)" if input_followers < 500000 else "顶流UP(>50万)"

            st.markdown(f"**您的级别：** {up_level}")

    # Tab 1: 时长优化
    tab1, tab2, tab3, tab4 = st.tabs([
        "⏱️ 时长优化",
        "📊 互动率目标",
        "🎯 发布策略",
        "📋 综合报告"
    ])

    benchmarks = get_engagement_benchmarks(df)

    with tab1:
        st.subheader("⏱️ 视频时长优化建议")

        duration_stats = get_duration_analysis(df)

        col1, col2 = st.columns([2, 1])

        with col1:
            fig, axes = plt.subplots(1, 2, figsize=(14, 5))

            duration_stats['平均播放'].plot(kind='bar', ax=axes[0], color='#00f5ff', edgecolor='#00f5ff')
            axes[0].set_title('不同时长区间的平均播放量', fontsize=12, color='#e0e6ed')
            axes[0].set_xlabel('时长区间')
            axes[0].set_ylabel('平均播放量')
            axes[0].tick_params(axis='x', rotation=45, colors='#6b7280')
            axes[0].tick_params(axis='y', colors='#6b7280')
            axes[0].set_facecolor('#0f0f14')
            for i, v in enumerate(duration_stats['平均播放']):
                axes[0].text(i, v, f'{v:,.0f}', ha='center', va='bottom', fontsize=8, color='#e0e6ed')

            duration_stats['平均互动率'].plot(kind='bar', ax=axes[1], color='#bf5fff', edgecolor='#bf5fff')
            axes[1].set_title('不同时长区间的平均互动率', fontsize=12, color='#e0e6ed')
            axes[1].set_xlabel('时长区间')
            axes[1].set_ylabel('互动率')
            axes[1].tick_params(axis='x', rotation=45, colors='#6b7280')
            axes[1].tick_params(axis='y', colors='#6b7280')
            axes[1].set_facecolor('#0f0f14')

            plt.tight_layout()
            st.pyplot(fig)

        with col2:
            best_duration = duration_stats['平均播放'].idxmax()
            best_play = duration_stats.loc[best_duration, '平均播放']

            cyber_card(
                title=f"📈 最佳时长：{best_duration}",
                content=f"该区间视频平均播放量 **{best_play:,.0f}**",
                icon="🏆",
                color="cyan"
            )

            st.markdown("""
            **建议：**
            - 知识类/教程类 → **10-30分钟**
            - 娱乐/短视频 → **1-3分钟**
            - 平衡区 → **5-10分钟**
            """)

        st.markdown("---")

        st.markdown("**📊 各时长区间详细数据**")
        st.dataframe(duration_stats, use_container_width=True)

    with tab2:
        st.subheader("📊 互动率目标建议")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("点赞率基准", f"{benchmarks['like_rate']*100:.2f}%")
        col2.metric("分享率基准", f"{benchmarks['share_rate']*100:.2f}%")
        col3.metric("投币率基准", f"{benchmarks['coin_rate']*100:.2f}%")
        col4.metric("互动得分基准", f"{benchmarks['engagement_score']:.4f}")

        st.markdown("---")

        st.markdown("""
        ### 💡 互动率优化建议

        **以中位数为基准，达到2倍以上即为优秀表现：**

        | 互动类型 | 中位数基准 | 优秀目标 | 优化方法 |
        |---------|-----------|---------|---------|
        | 点赞率 | {:.2f}% | {:.2f}%+ | 视频开头引导，结尾提醒 |
        | 分享率 | {:.2f}% | {:.2f}%+ | 内容引发共鸣，提供价值 |
        | 投币率 | {:.2f}% | {:.2f}%+ | 请求投币，表达感谢 |
        | 收藏率 | {:.2f}% | {:.2f}%+ | 提供实用内容，建立期待 |
        """.format(
            benchmarks['like_rate']*100, benchmarks['like_rate']*200,
            benchmarks['share_rate']*100, benchmarks['share_rate']*200,
            benchmarks['coin_rate']*100, benchmarks['coin_rate']*200,
            benchmarks['favorite_rate']*100, benchmarks['favorite_rate']*200,
        ))

    with tab3:
        st.subheader("🎯 发布策略建议")

        col1, col2 = st.columns(2)

        with col1:
            cyber_card(
                title="📅 发布时间建议",
                content="""
                **黄金发布时间段：**

                1. **午休时间** 12:00-13:00
                   - 打工人午休刷视频

                2. **下班后** 18:00-20:00
                   - 一天中最活跃时段

                3. **深夜档** 21:00-23:00
                   - 学生党/夜猫子活跃
                """,
                icon="⏰",
                color="purple"
            )

        with col2:
            cyber_card(
                title="🔥 内容策略建议",
                content="""
                **高播放视频的共同特征：**

                1. **强开头** - 前3秒抓住眼球
                2. **价值感** - 让观众觉得"涨知识"
                3. **情感共鸣** - 引发评论互动
                4. **实用性** - 收藏价值高
                """,
                icon="💎",
                color="pink"
            )

        st.markdown("---")

        st.markdown("""
        **发布频率建议：**

        | UP主级别 | 推荐频率 | 说明 |
        |---------|---------|------|
        | 小透明 | 每周2-3更 | 快速积累内容 |
        | 新人UP | 每周1-2更 | 保持质量，稳定输出 |
        | 成长UP | 每周1更 | 注重质量，打造爆款 |
        | 头部UP | 灵活安排 | 质量优先，保持神秘感 |
        """)

    with tab4:
        st.subheader("📋 综合优化报告")

        cyber_card(
            title=f"🎯 针对您（{input_followers:,}粉丝）的优化建议",
            content="""
            **建议视频时长：** 10-20分钟

            **关键指标目标：**
            - 互动得分 > {:.4f}
            - 完播率 > 50%

            **立即执行：**
            1. ✅ 优化视频时长至建议区间
            2. ✅ 提升开头3秒吸引力
            3. ✅ 在视频中适当位置引导互动
            """.format(benchmarks['engagement_score']),
            icon="📋",
            color="green"
        )

        st.markdown("""
        ### 🏆 内容质量自检表

        | 检查项 | 建议 |
        |-------|------|
        | 视频开头3秒有吸引力 | 重新设计开头 |
        | 标题清晰表达内容 | 避免标题党，要有亮点 |
        | 视频有实用/娱乐价值 | 思考观众能获得什么 |
        | 有明确的互动引导 | 适时提醒点赞、投币、收藏 |
        | 画面和音质清晰 | 升级设备或调整环境 |
        | 节奏把控良好 | 删除废话，保持紧凑 |
        """)


if __name__ == "__main__":
    main()