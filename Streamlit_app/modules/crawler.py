# d:/claude code/b站项目/Streamlit_app/modules/crawler.py
"""B站视频数据采集模块"""
import requests
import time
import random
from dataclasses import dataclass
from typing import Optional, Callable
from datetime import datetime

from utils.logging import get_logger
from utils.data import DataManager

app_logger = get_logger("bilibili_app")
data_logger = get_logger("bilibili_data")

@dataclass
class CrawlResult:
    """采集结果"""
    success: bool
    total_collected: int
    new_count: int
    message: str

@dataclass
class CrawlConfig:
    """采集配置"""
    keyword: str = "金铲铲"
    duration: str = "0"  # 0=全部, 1=<10min, 2=10-30min, 3=30-60min, 4=>60min
    order: str = "pubdate"  # pubdate/click/totalrank
    max_pages: int = 5
    timeout: int = 10
    retry: int = 3

class BilibiliCrawler:
    """B站视频采集器"""

    DURATION_LABELS = {
        "0": "全部",
        "1": "10分钟以下",
        "2": "10-30分钟",
        "3": "30-60分钟",
        "4": "60分钟以上"
    }

    ORDER_LABELS = {
        "pubdate": "最新上传",
        "click": "点击最高",
        "totalrank": "综合排序"
    }

    def __init__(self, config: Optional[CrawlConfig] = None):
        self.config = config or CrawlConfig()
        self.data_manager = DataManager()

    def _get_headers(self) -> dict:
        return {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Referer": "https://www.bilibili.com/",
            "Origin": "https://www.bilibili.com",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9"
        }

    def _safe_request(self, url: str) -> Optional[dict]:
        """带重试的安全请求"""
        for attempt in range(self.config.retry):
            try:
                r = requests.get(url, headers=self._get_headers(), timeout=self.config.timeout)
                r.raise_for_status()
                return r.json()
            except requests.exceptions.JSONDecodeError:
                data_logger.warning(f"请求返回非JSON (尝试 {attempt+1}/{self.config.retry})")
                if attempt < self.config.retry - 1:
                    time.sleep(attempt + 1)
            except Exception as e:
                data_logger.error(f"请求失败: {e}")
                if attempt < self.config.retry - 1:
                    time.sleep(1)
        return None

    def _get_fan_count(self, mid: int) -> int:
        """获取UP主粉丝数"""
        fan_data = self._safe_request(
            f"https://api.bilibili.com/x/relation/stat?vmid={mid}"
        )
        if fan_data:
            return fan_data.get("data", {}).get("follower", 0)
        return 0

    def crawl_page(self, page: int) -> list[dict]:
        """采集单页视频"""
        search_url = (
            f"https://api.bilibili.com/x/web-interface/search/type"
            f"?search_type=video&keyword={self.config.keyword}"
            f"&duration={self.config.duration}&order={self.config.order}&page={page}"
        )

        data = self._safe_request(search_url)
        if not data or data.get("code") != 0:
            data_logger.error(f"搜索接口返回异常 (页{page})")
            return []

        videos = data.get("data", {}).get("result", [])
        results = []

        for v in videos:
            bvid = v.get("bvid")
            if not bvid:
                continue

            view_data = self._safe_request(
                f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"
            )

            if not view_data:
                continue

            try:
                stat = view_data.get("data", {}).get("stat", {})
                owner = view_data.get("data", {}).get("owner", {})
                follower = self._get_fan_count(owner.get('mid', 0))

                results.append({
                    "title": v.get("title", "").replace("<em class=\"keyword\">", "").replace("</em>", ""),
                    "bvid": bvid,
                    "play_count": stat.get("view", 0),
                    "like_count": stat.get("like", 0),
                    "coin_count": stat.get("coin", 0),
                    "favorite_count": stat.get("favorite", 0),
                    "share_count": stat.get("share", 0),
                    "up_follower_count": follower,
                    "up_name": v.get("author", ""),
                    "duration": v.get("duration", 0),
                    "crawl_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
            except Exception as e:
                data_logger.warning(f"处理视频 {bvid} 出错: {e}")
                continue

        return results

    def crawl(
        self,
        progress_callback: Optional[Callable[[int, int], None]] = None
    ) -> CrawlResult:
        """
        执行采集
        progress_callback(page, total) 用于进度回调
        """
        app_logger.info(
            f"开始采集: keyword={self.config.keyword}, "
            f"duration={self.DURATION_LABELS.get(self.config.duration)}, "
            f"order={self.ORDER_LABELS.get(self.config.order)}, "
            f"max_pages={self.config.max_pages}"
        )

        all_videos = []

        for page in range(1, self.config.max_pages + 1):
            if progress_callback:
                progress_callback(page, self.config.max_pages)

            videos = self.crawl_page(page)
            all_videos.extend(videos)

            data_logger.info(f"第 {page}/{self.config.max_pages} 页: 采集到 {len(videos)} 条")

            # 礼貌性延迟
            time.sleep(random.uniform(1.0, 2.0))

        if not all_videos:
            return CrawlResult(
                success=False,
                total_collected=0,
                new_count=0,
                message="未采集到任何数据，可能是网络问题或API限制"
            )

        # 智能合并
        total, new_count = self.data_manager.merge(all_videos)

        app_logger.info(f"采集完成: 本次{len(all_videos)}条, 合并后{total}条, 新增{new_count}条")

        return CrawlResult(
            success=True,
            total_collected=total,
            new_count=new_count,
            message=f"成功采集 {len(all_videos)} 条视频，合并后总计 {total} 条"
        )