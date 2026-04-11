# d:/claude code/b站项目/Streamlit_app/components/cyberpunk.py
"""赛博朋克霓虹风格CSS与动画定义"""

CYBERPUNK_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;500;600;700&family=Inter:wght@300;400;500;600&family=Noto+Sans+SC:wght@300;400;500;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  /* 背景色 */
  --bg-base: #0a0a0f;
  --bg-card: #12121a;
  --bg-input: #0f0f14;
  --border: #1f1f2e;
  --border-bright: #2a2a3e;

  /* 霓虹色 */
  --neon-cyan: #00f5ff;
  --neon-purple: #bf5fff;
  --neon-pink: #ff0080;
  --neon-green: #39ff14;
  --neon-orange: #ff6b00;
  --neon-yellow: #ffff00;

  /* 文字 */
  --text-primary: #e0e6ed;
  --text-secondary: #6b7280;
  --text-dim: #3f3f50;

  /* 发光效果 */
  --glow-cyan: 0 0 20px rgba(0, 245, 255, 0.5);
  --glow-purple: 0 0 20px rgba(191, 95, 255, 0.5);
  --glow-pink: 0 0 20px rgba(255, 0, 128, 0.5);
  --glow-green: 0 0 20px rgba(57, 255, 20, 0.5);

  /* 字体 */
  --font-display: 'Orbitron', 'Rajdhani', sans-serif;
  --font-body: 'Inter', 'Noto Sans SC', sans-serif;
  --font-mono: 'JetBrains Mono', monospace;
}

/* 全局基础 */
.stApp {
  background-color: var(--bg-base) !important;
  color: var(--text-primary);
  font-family: var(--font-body);
}

/* Glitch动画 */
@keyframes glitch {
  0%, 100% { clip-path: inset(0 0 0 0); transform: translate(0); }
  10% { clip-path: inset(10% 0 85% 0); transform: translate(-2px, 2px); }
  20% { clip-path: inset(20% 0 70% 0); transform: translate(2px, -2px); }
  30% { clip-path: inset(30% 0 55% 0); transform: translate(-1px, 1px); }
  40% { clip-path: inset(40% 0 40% 0); transform: translate(1px, -1px); }
  50% { clip-path: inset(50% 0 25% 0); transform: translate(-2px, 2px); }
  60% { clip-path: inset(60% 0 10% 0); transform: translate(2px, -2px); }
  70% { clip-path: inset(70% 0 0% 0); transform: translate(-1px, 1px); }
  80% { clip-path: inset(80% 0 0% 0); transform: translate(1px, -1px); }
  90% { clip-path: inset(90% 0 0% 0); transform: translate(-2px, 2px); }
}

@keyframes glitch-color {
  0%, 100% { text-shadow: var(--glow-cyan); }
  25% { text-shadow: -3px 0 var(--neon-pink), 3px 0 var(--neon-cyan); }
  50% { text-shadow: 3px 0 var(--neon-purple), -3px 0 var(--neon-pink); }
  75% { text-shadow: -3px 0 var(--neon-cyan), 3px 0 var(--neon-purple); }
}

/* 扫描线动画 */
@keyframes scanline {
  0% { background-position: 0 0; }
  100% { background-position: 0 100vh; }
}

/* 霓虹脉冲 */
@keyframes neon-pulse {
  0%, 100% {
    box-shadow: var(--glow-cyan), inset 0 0 20px rgba(0, 245, 255, 0.1);
    border-color: var(--neon-cyan);
  }
  50% {
    box-shadow: 0 0 40px rgba(0, 245, 255, 0.8), inset 0 0 30px rgba(0, 245, 255, 0.2);
    border-color: rgba(0, 245, 255, 0.8);
  }
}

@keyframes neon-pulse-pink {
  0%, 100% { box-shadow: var(--glow-pink); }
  50% { box-shadow: 0 0 40px rgba(255, 0, 128, 0.8); }
}

/* 边框流光 */
@keyframes border-flow {
  0% { background: conic-gradient(from 0deg, var(--neon-cyan), var(--neon-purple), var(--neon-pink), var(--neon-cyan)); }
  100% { background: conic-gradient(from 360deg, var(--neon-cyan), var(--neon-purple), var(--neon-pink), var(--neon-cyan)); }
}

@keyframes border-flow-spin {
  from { --angle: 0deg; }
  to { --angle: 360deg; }
}

/* 文字闪烁 */
@keyframes text-flicker {
  0%, 100% { opacity: 1; }
  41% { opacity: 1; }
  42% { opacity: 0.8; }
  43% { opacity: 1; }
  45% { opacity: 0.3; }
  46% { opacity: 1; }
}

/* 玻璃拟态 */
.cyber-glass {
  background: rgba(18, 18, 26, 0.7);
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  border: 1px solid rgba(0, 245, 255, 0.1);
  border-radius: 12px;
}

.cyber-glass-strong {
  background: rgba(18, 18, 26, 0.85);
  backdrop-filter: blur(16px) saturate(200%);
  -webkit-backdrop-filter: blur(16px) saturate(200%);
  border: 1px solid rgba(0, 245, 255, 0.15);
  border-radius: 16px;
}

/* 霓虹发光文字 */
.cyber-text-glow {
  color: var(--neon-cyan);
  text-shadow: var(--glow-cyan);
  font-family: var(--font-display);
}

.cyber-text-glow-pink {
  color: var(--neon-pink);
  text-shadow: var(--glow-pink);
}

.cyber-text-glow-purple {
  color: var(--neon-purple);
  text-shadow: var(--glow-purple);
}

/* Glitch标题 */
.cyber-glitch-title {
  font-family: var(--font-display);
  font-weight: 900;
  font-size: 3rem;
  color: var(--text-primary);
  position: relative;
  animation: glitch-color 3s infinite;
}

.cyber-glitch-title::before,
.cyber-glitch-title::after {
  content: attr(data-text);
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.cyber-glitch-title::before {
  color: var(--neon-cyan);
  animation: glitch 2s infinite;
  clip-path: inset(0 0 50% 0);
}

.cyber-glitch-title::after {
  color: var(--neon-pink);
  animation: glitch 2s infinite reverse;
  clip-path: inset(50% 0 0 0);
}

/* 扫描线背景 */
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

/* 侧边栏 */
[data-testid="stSidebar"] {
  background: var(--bg-card) !important;
  border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .cyber-glass {
  border-color: rgba(0, 245, 255, 0.05);
}

/* 按钮样式 */
.cyber-button {
  background: linear-gradient(135deg, rgba(0, 245, 255, 0.2) 0%, rgba(191, 95, 255, 0.2) 100%);
  border: 1px solid var(--neon-cyan);
  border-radius: 8px;
  color: var(--neon-cyan);
  font-family: var(--font-display);
  font-weight: 600;
  padding: 12px 24px;
  transition: all 0.3s ease;
  cursor: pointer;
}

.cyber-button:hover {
  background: linear-gradient(135deg, rgba(0, 245, 255, 0.4) 0%, rgba(191, 95, 255, 0.4) 100%);
  box-shadow: var(--glow-cyan);
  transform: translateY(-2px);
}

/* 卡片样式 */
.cyber-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 20px;
  transition: all 0.3s ease;
}

.cyber-card:hover {
  border-color: var(--neon-cyan);
  box-shadow: var(--glow-cyan);
}

.cyber-card-purple:hover {
  border-color: var(--neon-purple);
  box-shadow: var(--glow-purple);
}

.cyber-card-pink:hover {
  border-color: var(--neon-pink);
  box-shadow: var(--glow-pink);
}

/* 输入框 */
.cyber-input input {
  background: var(--bg-input) !important;
  border: 1px solid var(--border) !important;
  border-radius: 8px !important;
  color: var(--text-primary) !important;
  font-family: var(--font-mono) !important;
  transition: all 0.3s ease;
}

.cyber-input input:focus {
  border-color: var(--neon-cyan) !important;
  box-shadow: var(--glow-cyan) !important;
  outline: none !important;
}

/* 指标卡片 */
.cyber-metric {
  font-family: var(--font-display);
  font-size: 2.5rem;
  font-weight: 700;
  color: var(--neon-cyan);
  text-shadow: var(--glow-cyan);
}

/* 标签页 */
.cyber-tabs > div[data-baseweb="tab-list"] {
  background: var(--bg-card);
  border-radius: 8px;
  padding: 4px;
  gap: 4px;
}

.cyber-tabs > div[data-baseweb="tab"] {
  color: var(--text-secondary);
  border-radius: 6px;
  transition: all 0.3s ease;
}

.cyber-tabs > div[data-baseweb="tab"]:hover {
  color: var(--text-primary);
  background: var(--border);
}

.cyber-tabs > div[data-baseweb="tab"][aria-selected="true"] {
  background: var(--bg-card);
  color: var(--neon-cyan);
  border: 1px solid var(--neon-cyan);
}

/* 表格 */
.cyber-table {
  background: var(--bg-card) !important;
  border-color: var(--border) !important;
}

.cyber-table th {
  background: var(--bg-card) !important;
  color: var(--neon-cyan) !important;
  font-family: var(--font-display);
  border-bottom: 2px solid var(--neon-cyan) !important;
}

.cyber-table td {
  color: var(--text-primary) !important;
  border-color: var(--border) !important;
}

.cyber-table tr:hover {
  background: rgba(0, 245, 255, 0.05) !important;
}

/* 进度条 */
.cyber-progress > div > div > div {
  background: linear-gradient(90deg, var(--neon-cyan), var(--neon-purple), var(--neon-pink)) !important;
  border-radius: 4px;
}

/* 滑块 */
.cyber-slider > div > div > div > div {
  background: var(--neon-cyan) !important;
  box-shadow: var(--glow-cyan) !important;
}

/* 滚动条 */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: var(--bg-base);
}

::-webkit-scrollbar-thumb {
  background: var(--border-bright);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: var(--neon-cyan);
}

/* 展开器 */
.streamlit-expanderHeader {
  background: var(--bg-card) !important;
  border: 1px solid var(--border) !important;
  border-radius: 8px !important;
  color: var(--text-primary) !important;
}

.streamlit-expanderHeader:hover {
  border-color: var(--neon-cyan) !important;
}

/* 分割线 */
hr {
  border-color: var(--border) !important;
}

/* 全息数字效果（用于预测结果） */
.cyber-hologram {
  font-family: var(--font-display);
  font-weight: 900;
  font-size: 4rem;
  color: var(--neon-cyan);
  text-shadow:
    0 0 10px var(--neon-cyan),
    0 0 20px var(--neon-cyan),
    0 0 40px var(--neon-cyan),
    0 0 80px rgba(0, 245, 255, 0.5);
  animation: text-flicker 4s infinite;
  position: relative;
}

.cyber-hologram::before {
  content: attr(data-text);
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  color: var(--neon-purple);
  opacity: 0.5;
  animation: glitch 3s infinite;
  clip-path: inset(0 0 50% 0);
}

/* 霓虹边框流光效果 */
.cyber-border-flow {
  position: relative;
  border-radius: 12px;
  background: var(--bg-card);
}

.cyber-border-flow::before {
  content: '';
  position: absolute;
  inset: -2px;
  border-radius: 14px;
  background: conic-gradient(
    from var(--angle, 0deg),
    var(--neon-cyan),
    var(--neon-purple),
    var(--neon-pink),
    var(--neon-cyan)
  );
  z-index: -1;
  animation: border-flow-spin 3s linear infinite;
}

/* 状态指示器 */
.cyber-status {
  display: inline-block;
  width: 10px;
  height: 10px;
  border-radius: 50%;
}

.cyber-status-green {
  background: var(--neon-green);
  box-shadow: var(--glow-green);
  animation: neon-pulse 2s infinite;
}

.cyber-status-yellow {
  background: var(--neon-yellow);
  box-shadow: 0 0 10px var(--neon-yellow);
}

.cyber-status-cyan {
  background: var(--neon-cyan);
  box-shadow: var(--glow-cyan);
  animation: neon-pulse 2s infinite;
}

/* 标签 */
.cyber-tag {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.85rem;
  font-weight: 500;
}

.cyber-tag-cyan {
  background: rgba(0, 245, 255, 0.15);
  color: var(--neon-cyan);
  border: 1px solid var(--neon-cyan);
}

.cyber-tag-purple {
  background: rgba(191, 95, 255, 0.15);
  color: var(--neon-purple);
  border: 1px solid var(--neon-purple);
}

.cyber-tag-pink {
  background: rgba(255, 0, 128, 0.15);
  color: var(--neon-pink);
  border: 1px solid var(--neon-pink);
}

.cyber-tag-green {
  background: rgba(57, 255, 20, 0.15);
  color: var(--neon-green);
  border: 1px solid var(--neon-green);
}
</style>
"""

def inject_cyberpunk_css():
    """注入赛博朋克CSS到Streamlit"""
    import streamlit as st
    st.markdown(CYBERPUNK_CSS, unsafe_allow_html=True)