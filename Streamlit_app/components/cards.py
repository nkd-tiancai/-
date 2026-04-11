# d:/claude code/b站项目/Streamlit_app/components/cards.py
"""赛博朋克风格卡片组件"""
import streamlit as st
from typing import Optional

def cyber_card(
    title: str,
    content: str,
    icon: Optional[str] = None,
    color: str = "cyan",  # cyan, purple, pink, green
    glow: bool = True
) -> None:
    """渲染一个赛博朋克风格卡片"""
    color_map = {
        "cyan": "var(--neon-cyan)",
        "purple": "var(--neon-purple)",
        "pink": "var(--neon-pink)",
        "green": "var(--neon-green)"
    }
    glow_map = {
        "cyan": "var(--glow-cyan)",
        "purple": "var(--glow-purple)",
        "pink": "var(--glow-pink)",
        "green": "var(--glow-green)"
    }
    border_color = color_map.get(color, color_map["cyan"])
    glow_effect = glow_map.get(color, glow_map["cyan"]) if glow else "none"

    title_html = f"{icon} {title}" if icon else title

    st.markdown(f"""
    <div style="
        background: var(--bg-card);
        border: 1px solid {border_color};
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0;
        transition: all 0.3s ease;
        {'box-shadow: ' + glow_effect if glow else ''}
    ">
        <h3 style="
            margin: 0 0 10px 0;
            color: {border_color};
            font-family: var(--font-display);
            font-weight: 600;
        ">{title_html}</h3>
        <p style="
            margin: 0;
            color: var(--text-secondary);
            font-family: var(--font-body);
        ">{content}</p>
    </div>
    """, unsafe_allow_html=True)


def cyber_metric_card(
    label: str,
    value: str,
    delta: Optional[str] = None,
    color: str = "cyan"
) -> None:
    """霓虹风格指标卡片"""
    color_map = {
        "cyan": "var(--neon-cyan)",
        "purple": "var(--neon-purple)",
        "pink": "var(--neon-pink)",
        "green": "var(--neon-green)"
    }
    neon_color = color_map.get(color, color_map["cyan"])

    delta_html = ""
    if delta:
        delta_html = f'<span style="color: var(--neon-green); font-size: 0.9rem;">{delta}</span>'

    st.markdown(f"""
    <div class="cyber-glass" style="padding: 20px; text-align: center; margin: 10px 0;">
        <div style="
            color: var(--text-secondary);
            font-size: 0.9rem;
            margin-bottom: 8px;
            font-family: var(--font-body);
        ">{label}</div>
        <div style="
            font-family: var(--font-display);
            font-size: 2.5rem;
            font-weight: 700;
            color: {neon_color};
            text-shadow: 0 0 20px {neon_color};
            margin: 10px 0;
        ">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


def cyber_status_card(
    status: str,  # "green", "yellow", "cyan"
    label: str,
    details: str
) -> None:
    """状态指示器卡片"""
    status_colors = {
        "green": "var(--neon-green)",
        "yellow": "var(--neon-yellow)",
        "cyan": "var(--neon-cyan)"
    }
    bg_color = status_colors.get(status, status_colors["cyan"])

    st.markdown(f"""
    <div style="
        padding: 15px;
        background: rgba(18, 18, 26, 0.7);
        backdrop-filter: blur(12px);
        border: 1px solid rgba({bg_color}, 0.3);
        border-radius: 10px;
        margin-bottom: 15px;
    ">
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
            <span style="
                display: inline-block;
                width: 10px;
                height: 10px;
                border-radius: 50%;
                background: {bg_color};
                box-shadow: 0 0 10px {bg_color};
            "></span>
            <strong style="color: var(--text-primary);">{label}</strong>
        </div>
        <div style="color: var(--text-secondary); font-size: 0.9rem;">{details}</div>
    </div>
    """, unsafe_allow_html=True)


def cyber_feature_card(
    icon: str,
    title: str,
    description: str,
    link_text: str = "进入"
) -> None:
    """功能模块卡片（用于首页导航）"""
    st.markdown(f"""
    <div class="cyber-glass" style="padding: 25px; margin: 15px 0; position: relative; overflow: hidden;">
        <div style="
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: linear-gradient(
                45deg,
                transparent 40%,
                rgba(0, 245, 255, 0.03) 50%,
                transparent 60%
            );
            pointer-events: none;
        "></div>
        <div style="position: relative; z-index: 1;">
            <div style="font-size: 2.5rem; margin-bottom: 15px;">{icon}</div>
            <h3 style="
                color: var(--neon-cyan);
                font-family: var(--font-display);
                font-weight: 600;
                margin: 0 0 10px 0;
            ">{title}</h3>
            <p style="
                color: var(--text-secondary);
                font-family: var(--font-body);
                margin: 0 0 15px 0;
                line-height: 1.6;
            ">{description}</p>
            <div style="color: var(--neon-cyan); font-size: 0.85rem; font-family: var(--font-body);">📌 {link_text}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def cyber_hologram_number(number: str, label: str = "") -> None:
    """全息投影数字展示"""
    label_html = f'<div style="color: var(--text-secondary); font-size: 0.9rem;">{label}</div>' if label else ''

    st.markdown(f"""
    <div style="text-align: center; padding: 30px;">
        <div style="
            font-family: var(--font-display);
            font-weight: 900;
            font-size: 4rem;
            color: var(--neon-cyan);
            text-shadow:
                0 0 10px var(--neon-cyan),
                0 0 20px var(--neon-cyan),
                0 0 40px var(--neon-cyan),
                0 0 80px rgba(0, 245, 255, 0.5);
            margin: 20px 0;
        ">{number}</div>
        {label_html}
    </div>
    """, unsafe_allow_html=True)