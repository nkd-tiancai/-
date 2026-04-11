# -*- coding: utf-8 -*-
"""
B站视频播放量预测页面 - 赛博朋克霓虹风格
"""

import streamlit as st
import sys
import os

# 添加模块路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from components.cyberpunk import inject_cyberpunk_css
from components.cards import cyber_card, cyber_hologram_number
from components.charts import plot_feature_importance
from modules.predictor import load_predictor, FEATURE_IMPORTANCE

# 注入CSS
inject_cyberpunk_css()


def main():
    st.title("🎯 B站视频播放量预测")
    st.markdown("输入视频早期数据，预测最终播放量")
    st.markdown("---")

    # 加载预测器
    predictor, error = load_predictor()

    if error:
        st.error(error)
        st.info("请先使用左侧「数据采集」功能抓取B站视频数据")
        return

    # 创建两列布局
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.subheader("📥 输入视频早期数据")
        st.caption("请输入视频发布后的早期数据（建议1小时内）")

        duration = st.number_input(
            "视频时长（秒）",
            min_value=1,
            value=180,
            help="视频总时长，单位秒。如：180表示3分钟"
        )

        likes = st.number_input(
            "点赞数",
            min_value=0,
            value=100,
            help="当前获得的点赞数"
        )

        shares = st.number_input(
            "分享数",
            min_value=0,
            value=20,
            help="当前获得的分享数"
        )

        coins = st.number_input(
            "投币数",
            min_value=0,
            value=10,
            help="当前获得的投币数"
        )

        followers = st.number_input(
            "UP主粉丝数",
            min_value=0,
            value=50000,
            help="UP主的当前粉丝总数"
        )

        if st.button("🚀 开始预测", use_container_width=True, type="primary"):
            with st.spinner("预测中..."):
                try:
                    pred, lower, upper = predictor.predict_with_confidence(
                        duration_seconds=duration,
                        like_count=likes,
                        share_count=shares,
                        coin_count=coins,
                        up_follower_count=followers
                    )

                    with col2:
                        st.subheader("📊 预测结果")

                        # 全息投影数字
                        cyber_hologram_number(
                            number=f"{pred:,}",
                            label="预测最终播放量"
                        )

                        # 置信区间
                        st.markdown(f"""
                        <div style="
                            background: var(--bg-card);
                            border: 1px solid var(--border);
                            border-radius: 10px;
                            padding: 15px;
                            margin: 15px 0;
                            text-align: center;
                        ">
                            <div style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 8px;">
                                置信区间 (±15%)
                            </div>
                            <div style="
                                font-family: var(--font-display);
                                font-size: 1.5rem;
                                color: var(--neon-purple);
                                text-shadow: 0 0 10px var(--neon-purple);
                            ">
                                {lower:,} ~ {upper:,}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                        # 基础数据摘要
                        st.markdown(f"""
                        <div style="color: var(--text-secondary); font-size: 0.85rem; text-align: center;">
                            基于 {likes:,} 赞 / {shares:,} 分享 / {coins:,} 投币 / {followers:,} 粉丝
                        </div>
                        """, unsafe_allow_html=True)

                        st.markdown("---")

                        # 特征贡献
                        with st.expander("📋 查看特征贡献度"):
                            fig, ax = st.subplots(figsize=(10, 6))
                            plot_feature_importance(ax=ax)
                            st.pyplot(fig)

                        st.info("💡 预测置信区间约为 ±15%，实际播放量受内容质量、推荐算法等因素影响")

                except Exception as e:
                    st.error(f"预测出错: {str(e)}")

    with col2:
        st.subheader("📊 预测结果")
        st.markdown("""
        <div style="
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 40px;
            text-align: center;
            margin: 20px 0;
        ">
            <div style="color: var(--text-secondary); font-size: 1rem;">
                👈 请在左侧输入数据后点击「开始预测」
            </div>
        </div>
        """, unsafe_allow_html=True)

    # 预测说明
    st.markdown("---")
    st.subheader("📖 预测说明")

    with st.expander("如何使用预测功能"):
        st.markdown("""
        **使用步骤：**

        1. **准备数据**：收集视频发布后早期的数据（建议1小时内的数据）
        2. **输入参数**：
           - 视频时长（秒）
           - 当前点赞数
           - 当前分享数
           - 当前投币数
           - UP主粉丝数
        3. **获取预测**：点击预测按钮获取最终播放量估算

        ---

        **预测原理：**

        - 模型基于 HistGradientBoostingRegressor 算法
        - 通过早期互动数据（点赞、分享、投币）推算视频的互动率
        - 结合UP主粉丝基础和视频时长进行综合预测
        """)

    # 示例场景
    st.markdown("---")
    st.subheader("💡 示例预测场景")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **新UP主小透明**

        | 参数 | 数值 |
        |------|------|
        | 时长 | 3分钟 (180秒) |
        | 点赞 | 10 |
        | 分享 | 2 |
        | 投币 | 1 |
        | 粉丝 | 100 |

        预期播放量较低，新UP主需要持续输出优质内容。
        """)

    with col2:
        st.markdown("""
        **成熟UP主热门视频**

        | 参数 | 数值 |
        |------|------|
        | 时长 | 10分钟 (600秒) |
        | 点赞 | 5000 |
        | 分享 | 1000 |
        | 投币 | 500 |
        | 粉丝 | 50万 |

        预期播放量较高，成熟UP主+优质内容=爆款潜力。
        """)


if __name__ == "__main__":
    main()