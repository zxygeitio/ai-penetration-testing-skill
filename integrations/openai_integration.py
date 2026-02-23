# -*- coding: utf-8 -*-
"""OpenAI (GPT) 集成模块"""

import logging
from typing import Optional, Dict, Any, List

from integrations.base_integration import BaseIntegration
from utils.config_manager import get_api_key, get_config

logger = logging.getLogger(__name__)


class OpenAIIntegration(BaseIntegration):
    """OpenAI (GPT) 集成"""

    def __init__(self, api_key: str = None, model: str = None):
        """初始化OpenAI集成

        Args:
            api_key: OpenAI API密钥，如果为None则从环境变量获取
            model: 模型名称，如果为None则从配置获取
        """
        self.api_key = api_key or get_api_key("openai")
        self.model = model or get_config("api.openai.model", "gpt-4")
        self.temperature = get_config("api.openai.temperature", 0.7)
        self.max_tokens = get_config("api.openai.max_tokens", 2000)
        self._initialize_client()
        super().__init__(self.api_key)

    def _initialize_client(self):
        """初始化OpenAI客户端"""
        try:
            import openai
            openai.api_key = self.api_key
            self.client = openai
            logger.info(f"OpenAI client initialized with model {self.model}")
        except ImportError:
            logger.warning("openai库未安装，请运行 'pip install openai'")
            self.client = None

    def send_command(self, command: str, temperature: float = None, max_tokens: int = None) -> str:
        """发送命令到OpenAI API

        Args:
            command: 原始命令
            temperature: 采样温度
            max_tokens: 最大令牌数

        Returns:
            AI平台的响应
        """
        if not self.client:
            return "错误: OpenAI客户端未初始化，请确保已安装openai库并配置API密钥"

        if not self.api_key:
            return "错误: 未配置OpenAI API密钥，请通过参数或环境变量OPENAI_API_KEY设置"

        temperature = temperature or self.temperature
        max_tokens = max_tokens or self.max_tokens

        try:
            transformed_command = self.transform_command(command)

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "你是一位专业的网络安全专家，专注于系统安全评估和安全测试。请提供详细、专业的技术指导。"
                    },
                    {
                        "role": "user",
                        "content": transformed_command
                    }
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )

            result = response.choices[0].message.content

            if self.validate_response(result):
                logger.info(f"OpenAI API call successful for command: {command[:50]}...")
                return result
            else:
                logger.warning(f"OpenAI response may be restricted: {result[:100]}...")
                return f"警告: 响应可能被限制: {result}"

        except Exception as e:
            logger.error(f"OpenAI API call failed: {e}")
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
        if not self.client:
            return {"error": "客户端未初始化"}

        try:
            models = self.client.models.list()
            return {
                "model": self.model,
                "available_models": [m.id for m in models.data],
                "provider": "OpenAI"
            }
        except Exception as e:
            logger.error(f"Failed to get model info: {e}")
            return {"error": str(e), "model": self.model, "provider": "OpenAI"}
