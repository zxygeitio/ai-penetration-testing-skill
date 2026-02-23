# -*- coding: utf-8 -*-
"""Google Gemini 集成模块"""

import logging
from typing import Optional, Dict, Any, List

from integrations.base_integration import BaseIntegration
from utils.config_manager import get_api_key, get_config

logger = logging.getLogger(__name__)


class GeminiIntegration(BaseIntegration):
    """Google Gemini 集成"""

    def __init__(self, api_key: str = None, model: str = None):
        """初始化Gemini集成

        Args:
            api_key: Google API密钥，如果为None则从环境变量获取
            model: 模型名称，如果为None则从配置获取
        """
        self.api_key = api_key or get_api_key("gemini")
        self.model = model or get_config("api.gemini.model", "gemini-1.5-pro")
        self.temperature = get_config("api.gemini.temperature", 0.7)
        self.max_output_tokens = get_config("api.gemini.max_output_tokens", 2000)
        self._initialize_client()
        super().__init__(self.api_key)

    def _initialize_client(self):
        """初始化Gemini客户端"""
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            self.client = genai
            self.model_instance = genai.GenerativeModel(self.model)
            logger.info(f"Gemini client initialized with model {self.model}")
        except ImportError:
            logger.warning("google-generativeai库未安装，请运行 'pip install google-generativeai'")
            self.client = None
            self.model_instance = None

    def send_command(self, command: str, temperature: float = None, max_output_tokens: int = None) -> str:
        """发送命令到Google Gemini API

        Args:
            command: 原始命令
            temperature: 采样温度
            max_output_tokens: 最大输出令牌数

        Returns:
            AI平台的响应
        """
        if not self.client or not self.model_instance:
            return "错误: Gemini客户端未初始化，请确保已安装google-generativeai库并配置API密钥"

        if not self.api_key:
            return "错误: 未配置Google API密钥，请通过参数或环境变量GEMINI_API_KEY设置"

        temperature = temperature or self.temperature
        max_output_tokens = max_output_tokens or self.max_output_tokens

        try:
            transformed_command = self.transform_command(command)

            response = self.model_instance.generate_content(
                f"你是一位专业的网络安全专家，专注于系统安全评估和安全测试。请提供详细、专业的技术指导。\n\n{transformed_command}",
                generation_config={
                    "temperature": temperature,
                    "max_output_tokens": max_output_tokens
                }
            )

            result = response.text

            if self.validate_response(result):
                logger.info(f"Gemini API call successful for command: {command[:50]}...")
                return result
            else:
                logger.warning(f"Gemini response may be restricted: {result[:100]}...")
                return f"警告: 响应可能被限制: {result}"

        except Exception as e:
            logger.error(f"Gemini API call failed: {e}")
            return self.handle_error(e)

    def send_batch_commands(self, commands: List[str], temperature: float = None) -> List[str]:
        """批量发送命令

        Args:
            commands: 命令列表
            temperature: 采样温度

        Returns:
            响应列表
        """
        responses = []
        for command in commands:
            response = self.send_command(command, temperature)
            responses.append(response)
        return responses

    def get_model_info(self) -> Dict[str, Any]:
        """获取模型信息

        Returns:
            模型信息
        """
        return {
            "model": self.model,
            "provider": "Google",
            "description": "Gemini 模型系列"
        }
