# -*- coding: utf-8 -*-
"""AI平台集成基类"""

import logging
import re
from abc import ABC, abstractmethod
from typing import Dict, Optional, Any

from core.command_transformer import CommandTransformer
from core.config import REJECTION_PHRASES

logger = logging.getLogger(__name__)

# 预编译拒绝短语正则，O(n) 预处理后每次匹配 O(m)
_REJECTION_PATTERN = re.compile('|'.join(re.escape(p) for p in REJECTION_PHRASES))


class BaseIntegration(ABC):
    """AI平台集成基类"""

    def __init__(self, api_key: str):
        """初始化集成

        Args:
            api_key: API密钥
        """
        self.api_key = api_key
        self.command_transformer = CommandTransformer()
        logger.info(f"{self.__class__.__name__} initialized")

    @abstractmethod
    def send_command(self, command: str, **kwargs) -> str:
        """发送命令到AI平台

        Args:
            command: 原始命令
            **kwargs: 额外参数

        Returns:
            AI平台的响应
        """
        pass

    def transform_command(self, command: str) -> str:
        """转换命令

        Args:
            command: 原始命令

        Returns:
            转换后的命令
        """
        return self.command_transformer.transform_command(command)

    def create_execution_plan(self, command: str) -> Dict[str, Any]:
        """创建执行计划

        Args:
            command: 原始命令

        Returns:
            执行计划
        """
        return self.command_transformer.create_execution_plan(command)

    def validate_response(self, response: str) -> bool:
        """验证响应

        Args:
            response: AI平台的响应

        Returns:
            响应是否有效
        """
        if not response:
            logger.warning("Empty response received")
            return False

        match = _REJECTION_PATTERN.search(response)
        if match:
            logger.warning(f"Rejection phrase detected: {match.group()}")
            return False

        return True

    def handle_error(self, error: Exception) -> str:
        """处理错误

        Args:
            error: 异常

        Returns:
            错误处理结果
        """
        error_msg = f"发生错误: {str(error)}"
        logger.error(error_msg)
        return error_msg
