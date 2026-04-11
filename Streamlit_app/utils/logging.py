# d:/claude code/b站项目/Streamlit_app/utils/logging.py
import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional

class LogLevel:
    DEBUG = logging.DEBUG
    INFO = logging.INFO
    WARNING = logging.WARNING
    ERROR = logging.ERROR

_loggers = {}

def setup_logger(
    name: str,
    level: int = LogLevel.INFO,
    log_file: Optional[Path] = None
) -> logging.Logger:
    """配置日志器"""
    if name in _loggers:
        return _loggers[name]

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.handlers.clear()

    # 控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_formatter = logging.Formatter(
        '[%(asctime)s] %(name)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)

    # 文件处理器（可选）
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(level)
        file_formatter = logging.Formatter(
            '[%(asctime)s] %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

    _loggers[name] = logger
    return logger

def get_logger(name: str) -> logging.Logger:
    """获取已配置的日志器"""
    if name not in _loggers:
        return setup_logger(name)
    return _loggers[name]

# 预设日志器
app_logger = setup_logger("bilibili_app", LogLevel.INFO)
data_logger = setup_logger("bilibili_data", LogLevel.DEBUG)
model_logger = setup_logger("bilibili_model", LogLevel.INFO)