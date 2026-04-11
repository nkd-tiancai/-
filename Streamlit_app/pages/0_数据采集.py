# -*- coding: utf-8 -*-
"""
B站视频数据采集页面 - 赛博朋克风格
"""

import streamlit as st
import os
import sys
from datetime import datetime

# 页面配置
st.set_page_config(
    page_title="数据采集 - B站视频分析",
    page_icon="🔄",
    layout="wide"
)

# 添加模块路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

# 导入组件
from components.cyberpunk import inject_cyberpunk_css
from components.cards import cyber_card, cyber_status_card
from modules.crawler import BilibiliCrawler, CrawlConfig
from config import get_config

# 注入CSS
inject_cyberpunk_css()


def main():
    st.title("🔄 B站视频数据采集")
    st.markdown("从B站官方API抓取视频数据，支持增量更新")
    st.markdown("---")

    config = get_config()
    json_path = config.data_path

    # 显示现有数据状态
    st.subheader("📊 当前数据状态")

    if os.path.exists(json_path):
        try:
            import json
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            cyber_card(
                title="数据已就绪",
                content=f"已采集 {len(data)} 条视频数据",
                icon="✅",
                color="green"
            )
        except Exception:
            st.warning("⚠️ 数据文件存在但读取失败")
    else:
        cyber_card(
            title="暂无数据",
            content="请开始采集以获取视频数据",
            icon="⚠️",
            color="yellow"
        )

    st.markdown("---")

    # 采集参数
    st.subheader("⚙️ 采集参数设置")

    col1, col2 = st.columns(2)

    with col1:
        keyword = st.text_input(
            "搜索关键词",
            value="金铲铲",
            help="要搜索的视频关键词"
        )

        duration_options = {
            "0": "全部",
            "1": "10分钟以下",
            "2": "10-30分钟",
            "3": "30-60分钟",
            "4": "60分钟以上"
        }
        duration = st.selectbox(
            "时长筛选",
            options=list(duration_options.keys()),
            format_func=lambda x: duration_options[x],
            index=0
        )

    with col2:
        order_options = {
            "pubdate": "最新上传",
            "click": "点击最高",
            "totalrank": "综合排序"
        }
        order = st.selectbox(
            "排序方式",
            options=list(order_options.keys()),
            format_func=lambda x: order_options[x],
            index=0
        )

        max_pages = st.slider(
            "抓取页数",
            min_value=1,
            max_value=20,
            value=5,
            help="每页约40条视频，建议5-10页"
        )

    st.markdown("---")

    # 开始采集按钮
    if st.button("🚀 开始采集", type="primary", use_container_width=True):
        st.info(f"开始采集：关键词='{keyword}' | 时长={duration_options[duration]} | 排序={order_options[order]} | {max_pages}页")

        progress_bar = st.progress(0)
        status_text = st.empty()

        def update_progress(page, total):
            progress = page / total
            progress_bar.progress(progress)
            status_text.text(f"正在抓取第 {page}/{total} 页...")

        with st.spinner("采集中，请勿关闭页面..."):
            crawl_config = CrawlConfig(
                keyword=keyword,
                duration=duration,
                order=order,
                max_pages=max_pages
            )
            crawler = BilibiliCrawler(config=crawl_config)
            result = crawler.crawl(progress_callback=update_progress)

        progress_bar.progress(1.0)
        status_text.text("采集完成！")

        if result.success:
            st.success(f"✅ {result.message}")
            st.info("📌 数据已更新，可使用「播放量预测」或「数据分析」功能")
        else:
            st.warning(f"⚠️ {result.message}")

    st.markdown("---")

    with st.expander("📖 采集说明"):
        st.markdown("""
        **注意事项：**

        - 每次采集建议不超过10页，避免触发API限制
        - 关键词相同的数据会与历史数据合并去重
        - 多次采集不同关键词可扩充数据多样性
        - 采集过程会有随机延时，模拟正常访问
        """)


if __name__ == "__main__":
    main()