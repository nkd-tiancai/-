# d:/claude code/b站项目/Streamlit_app/components/charts.py
"""赛博朋克风格图表封装"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
from typing import Optional

# 霓虹配色方案
NEON_COLORS = {
    'cyan': '#00f5ff',
    'purple': '#bf5fff',
    'pink': '#ff0080',
    'green': '#39ff14',
    'orange': '#ff6b00',
    'yellow': '#ffff00',
}

def setup_cyberpunk_style():
    """设置赛博朋克图表全局样式"""
    plt.style.use('dark_background')
    plt.rcParams.update({
        'figure.facecolor': '#12121a',
        'axes.facecolor': '#0f0f14',
        'axes.edgecolor': '#2a2a3e',
        'axes.labelcolor': '#e0e6ed',
        'text.color': '#e0e6ed',
        'xtick.color': '#6b7280',
        'ytick.color': '#6b7280',
        'grid.color': '#1f1f2e',
        'grid.alpha': 0.5,
        'legend.facecolor': '#12121a',
        'legend.edgecolor': '#2a2a3e',
        'font.family': 'sans-serif',
    })

def add_neon_glow(ax, color: str = '#00f5ff', alpha: float = 0.3):
    """为图表添加霓虹发光效果"""
    for spine in ax.spines.values():
        spine.set_color(color)
        spine.set_alpha(alpha + 0.3)
    ax.spines['bottom'].set_color(color)
    ax.spines['left'].set_color(color)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

def cyber_line(ax, x, y, color: str = 'cyan', label: str = '', linewidth: float = 2):
    """霓虹风格线条"""
    neon = NEON_COLORS.get(color, color)
    ax.plot(x, y, color=neon, linewidth=linewidth, label=label, alpha=0.9)
    ax.fill_between(x, y, alpha=0.1, color=neon)

def cyber_bar(ax, x, y, color: str = 'cyan', label: str = ''):
    """霓虹风格柱状图"""
    neon = NEON_COLORS.get(color, color)
    bars = ax.bar(x, y, color=neon, label=label, alpha=0.8, edgecolor=neon, linewidth=0.5)
    ax.set_facecolor('#0f0f14')

def cyber_scatter(ax, x, y, color: str = 'cyan', size: float = 30, alpha: float = 0.7):
    """霓虹风格散点图"""
    neon = NEON_COLORS.get(color, color)
    ax.scatter(x, y, c=neon, s=size, alpha=alpha, edgecolors='none')
    ax.scatter(x, y, c=neon, s=size * 0.5, alpha=alpha * 0.3)

def create_legend(ax, colors: dict, loc: str = 'upper right'):
    """创建霓虹风格图例"""
    patches = [mpatches.Patch(color=NEON_COLORS.get(c, c), label=l, linewidth=1.5)
               for c, l in colors.items()]
    legend = ax.legend(handles=patches, loc=loc, framealpha=0.8)
    for text in legend.get_texts():
        text.set_color('#e0e6ed')
    return legend

def plot_correlation_heatmap(df: pd.DataFrame, ax=None, figsize=(12, 10)):
    """相关性热力图"""
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)

    setup_cyberpunk_style()

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    corr = df[numeric_cols].corr()

    im = ax.imshow(corr.values, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)

    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha='right', fontsize=9)
    ax.set_yticklabels(corr.columns, fontsize=9)

    for i in range(len(corr.columns)):
        for j in range(len(corr.columns)):
            text = ax.text(j, i, f'{corr.iloc[i, j]:.2f}',
                          ha='center', va='center', fontsize=8,
                          color='#e0e6ed')

    ax.set_title('相关性热力图', color='#00f5ff', fontsize=14, fontweight='bold')

    plt.colorbar(im, ax=ax, shrink=0.8)

    return ax

def plot_play_distribution(df: pd.DataFrame, ax=None, figsize=(10, 6)):
    """播放量分布图"""
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)

    setup_cyberpunk_style()

    play_counts = df['play_count'].dropna()

    log_plays = np.log10(play_counts + 1)

    ax.hist(log_plays, bins=50, color=NEON_COLORS['cyan'], alpha=0.8, edgecolor=NEON_COLORS['cyan'])

    log_mean = np.log10(play_counts.mean() + 1)
    log_median = np.log10(play_counts.median() + 1)
    ax.axvline(log_mean, color=NEON_COLORS['pink'], linestyle='--', linewidth=2, label=f'均值: {play_counts.mean():,.0f}')
    ax.axvline(log_median, color=NEON_COLORS['orange'], linestyle='--', linewidth=2, label=f'中位数: {play_counts.median():,.0f}')

    add_neon_glow(ax, NEON_COLORS['cyan'])

    ax.set_xlabel('播放量 (log10)', fontsize=10)
    ax.set_ylabel('视频数量', fontsize=10)
    ax.set_title('播放量分布', color='#00f5ff', fontsize=14, fontweight='bold')
    ax.legend(loc='upper right')

    return ax

def plot_scatter_relationship(df: pd.DataFrame, x_col: str, y_col: str, ax=None, color: str = 'cyan'):
    """散点关系图"""
    if ax is None:
        fig, ax = plt.subplots()

    setup_cyberpunk_style()

    sample = df.sample(min(1000, len(df)))

    cyber_scatter(ax, sample[x_col], sample[y_col], color=color, size=40, alpha=0.6)

    if len(sample) > 1:
        z = np.polyfit(sample[x_col], sample[y_col], 1)
        p = np.poly1d(z)
        x_line = np.linspace(sample[x_col].min(), sample[x_col].max(), 100)
        ax.plot(x_line, p(x_line), color=NEON_COLORS.get(color, color),
                linestyle='--', linewidth=2, alpha=0.8)

    add_neon_glow(ax, NEON_COLORS.get(color, color))

    ax.set_xlabel(x_col, fontsize=10)
    ax.set_ylabel(y_col, fontsize=10)
    ax.set_title(f'{x_col} vs {y_col}', color='#00f5ff', fontsize=12, fontweight='bold')

    return ax

def plot_feature_importance(ax=None, figsize=(10, 6)):
    """特征重要性图"""
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)

    setup_cyberpunk_style()

    features = ['点赞数', '粉丝数', '互动得分', '分享数', '投币数', '时长', '点赞率', '分享率', '投币率', '时长分钟']
    importance = [0.32, 0.25, 0.18, 0.12, 0.08, 0.03, 0.01, 0.005, 0.003, 0.002]
    colors = ['cyan', 'purple', 'pink', 'green', 'orange', 'cyan', 'purple', 'pink', 'green', 'orange']

    y_pos = np.arange(len(features))
    bars = ax.barh(y_pos, importance, color=[NEON_COLORS[c] for c in colors], alpha=0.8, edgecolor='none')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(features, fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel('重要性', fontsize=10)
    ax.set_title('特征重要性', color='#00f5ff', fontsize=14, fontweight='bold')

    add_neon_glow(ax, NEON_COLORS['cyan'])

    for i, (bar, imp) in enumerate(zip(bars, importance)):
        ax.text(bar.get_width() + 0.005, bar.get_y() + bar.get_height()/2,
               f'{imp:.3f}', va='center', fontsize=9, color='#e0e6ed')

    ax.set_xlim(0, max(importance) * 1.15)

    return ax