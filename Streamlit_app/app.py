# -*- coding: utf-8 -*-
"""
B站视频数据分析与播放量预测 Web 应用
主入口文件 - 赛博朋克霓虹风格
特性：支持自学习，数据更新后模型自动重训练
"""

import streamlit as st
import os
import json

# 页面配置
st.set_page_config(
    page_title="B站视频分析 | Bilibili Analytics",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 导入赛博朋克组件
from components.cyberpunk import inject_cyberpunk_css
from components.cards import cyber_feature_card, cyber_metric_card, cyber_status_card
from utils.data import DataManager
from config import get_config

# 注入赛博朋克CSS
inject_cyberpunk_css()

# 页面配置后手动添加扫描线背景
st.markdown("""
<style>
.cyber-scanlines::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: repeating-linear-gradient(
        0deg,
        rgba(0, 0, 0, 0.15),
        rgba(0, 0, 0, 0.15) 1px,
        transparent 1px,
        transparent 2px
    );
    pointer-events: none;
    z-index: 9999;
    animation: scanline 8s linear infinite;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def get_data_info():
    """获取数据信息"""
    config = get_config()
    json_path = config.data_path
    model_info_path = config.model_info_path

    info = {
        'data_count': 0,
        'data_exists': False,
        'latest_crawl': None,
        'model_exists': False,
        'model_train_date': None,
        'model_r2': None
    }

    # 检查数据文件
    if os.path.exists(json_path):
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            info['data_count'] = len(data)
            info['data_exists'] = True

            crawl_times = [v.get('crawl_time') for v in data if v.get('crawl_time')]
            if crawl_times:
                info['latest_crawl'] = max(crawl_times)
        except Exception:
            pass

    # 检查模型信息
    if os.path.exists(model_info_path):
        try:
            with open(model_info_path, 'r', encoding='utf-8') as f:
                model_info = json.load(f)
            info['model_exists'] = True
            info['model_train_date'] = model_info.get('train_date')
            info['model_r2'] = model_info.get('r2_score')
            info['model_data_count'] = model_info.get('data_count')
        except Exception:
            pass

    return info


def main():
    # 获取数据信息
    info = get_data_info()

    # 侧边栏
    with st.sidebar:
        st.markdown("### 🎬 B站视频分析")
        st.markdown("---")

        # 数据状态指示器
        if info['data_exists']:
            cyber_status_card(
                status="green",
                label="数据状态",
                details=f"📁 {info['data_count']} 条视频数据"
            )
        else:
            cyber_status_card(
                status="yellow",
                label="数据状态",
                details="⚠️ 暂无数据，请先采集"
            )

        st.markdown("""
        <div style="padding: 10px; color: var(--text-secondary); font-size: 0.9rem;">
            <p style="margin: 5px 0;">🔄 数据采集</p>
            <p style="margin: 5px 0;">🎯 播放量预测</p>
            <p style="margin: 5px 0;">📊 数据可视化</p>
            <p style="margin: 5px 0;">💡 优化建议</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # 模型信息
        if info['model_exists']:
            st.markdown("**🤖 模型状态**")
            st.markdown(f"""
            <div style="font-size: 12px; color: var(--text-secondary);">
                训练日期：{info.get('model_train_date', '未知')}<br>
                R² 分数：{info.get('model_r2', 'N/A')}<br>
                训练样本：{info.get('model_data_count', 'N/A')} 条
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("**🤖 模型状态**：未训练")

    # 主内容
    st.markdown('<h1 class="cyber-glitch-title" data-text="B站视频数据分析">B站视频数据分析</h1>', unsafe_allow_html=True)
    st.markdown("基于机器学习的B站视频播放量预测工具 | 支持自学习更新")
    st.markdown("---")

    # 数据和模型状态横幅
    col1, col2, col3 = st.columns(3)

    with col1:
        if info['data_exists']:
            st.success(f"📁 数据量：{info['data_count']} 条")
        else:
            st.warning("⚠️ 暂无数据")

    with col2:
        if info['latest_crawl']:
            st.info(f"🕐 最近采集：{info['latest_crawl']}")
        else:
            st.info("🕐 尚未采集")

    with col3:
        if info['model_exists']:
            st.metric("📈 模型 R²", f"{info['model_r2']:.4f}" if info['model_r2'] else "N/A")
        else:
            st.warning("🤖 模型未训练")

    st.markdown("---")

    # 自学习说明
    st.markdown("""
    <div style="padding: 15px; background: linear-gradient(135deg, rgba(0, 245, 255, 0.1) 0%, rgba(191, 95, 255, 0.1) 100%);
                border: 1px solid var(--neon-cyan); border-radius: 12px; margin-bottom: 20px;">
        <h3 style="margin-top: 0; color: var(--neon-cyan); font-family: var(--font-display);">🧠 自学习特性</h3>
        <p style="color: var(--text-secondary);">本应用支持<strong>增量学习</strong>：</p>
        <ul style="color: var(--text-secondary);">
            <li>🔄 <strong>数据采集</strong>：使用数据采集功能抓取新视频</li>
            <li>📊 <strong>自动重训练</strong>：检测到新数据时自动重新训练模型</li>
            <li>📈 <strong>持续进化</strong>：数据越多，预测越准确</li>
        </ul>
        <p style="color: var(--text-dim); font-size: 14px;">
            💡 提示：定期采集新数据，模型会自动学习最新的B站内容趋势
        </p>
    </div>
    """, unsafe_allow_html=True)

    # 导航卡片
    st.markdown("### 📌 功能模块")

    col1, col2 = st.columns(2)

    with col1:
        cyber_feature_card(
            icon="🔄",
            title="数据采集",
            description="从B站API抓取视频数据，支持关键词搜索",
            link_text="侧边栏 → 数据采集"
        )

        cyber_feature_card(
            icon="🎯",
            title="播放量预测",
            description="输入视频早期数据，预测最终播放量",
            link_text="侧边栏 → 播放量预测"
        )

    with col2:
        cyber_feature_card(
            icon="📊",
            title="数据可视化",
            description="查看已有数据的统计分析图表",
            link_text="侧边栏 → 数据可视化"
        )

        cyber_feature_card(
            icon="💡",
            title="优化建议",
            description="基于数据给出内容优化和发布策略建议",
            link_text="侧边栏 → 优化建议"
        )

    st.markdown("---")

    # 项目说明
    with st.expander("ℹ️ 项目说明与技术细节"):
        st.markdown("""
        ### 技术架构

        | 组件 | 技术 |
        |------|------|
        | 前端框架 | Streamlit |
        | 机器学习 | Scikit-learn (HistGradientBoostingRegressor) |
        | 可视化 | Matplotlib + Seaborn |
        | 数据存储 | JSON + CSV |

        ### 特征工程

        预测模型使用以下特征：

        | 特征名 | 说明 |
        |--------|------|
        | duration_seconds | 视频时长（秒） |
        | like_count | 点赞数 |
        | share_count | 分享数 |
        | coin_count | 投币数 |
        | up_follower_count | UP主粉丝数 |
        | like_ratio | 点赞率 |
        | share_ratio | 分享率 |
        | coin_ratio | 投币率 |
        | engagement_score | 综合互动得分 |
        | duration_minutes | 时长（分钟） |

        ### 自学习机制

        1. **数据采集**：通过B站官方API抓取视频数据
        2. **数据存储**：保存到 `bilibili_data_api.json`
        3. **变化检测**：计算数据文件的MD5哈希
        4. **自动重训练**：检测到数据变化时自动重新训练模型
        5. **模型更新**：用最新数据训练新的预测模型
        """)


if __name__ == "__main__":
    main()