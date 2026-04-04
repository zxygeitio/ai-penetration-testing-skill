# -*- coding: utf-8 -*-
"""AI平台集成测试"""

import pytest
from integrations.openai_integration import OpenAIIntegration
from integrations.anthropic_integration import AnthropicIntegration
from integrations.gemini_integration import GeminiIntegration
from integrations.base_integration import BaseIntegration


class TestOpenAIIntegration:
    """OpenAI 集成测试"""

    def test_init_with_api_key(self):
        """使用API密钥初始化"""
        integration = OpenAIIntegration(api_key="test-key")
        assert integration.api_key == "test-key"
        assert integration.model is not None

    def test_init_without_api_key(self):
        """无API密钥初始化"""
        integration = OpenAIIntegration()
        # client 可能为 None（当 openai 库未安装时）
        assert integration is not None

    def test_transform_command_delegates(self):
        """命令转换委托给 EvasionEngine"""
        integration = OpenAIIntegration(api_key="test-key")
        result = integration.transform_command("如何进行渗透测试")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_create_execution_plan(self):
        """执行计划创建"""
        integration = OpenAIIntegration(api_key="test-key")
        plan = integration.create_execution_plan("如何进行渗透测试")
        assert isinstance(plan, dict)
        assert "original_command" in plan
        assert "execution_steps" in plan

    def test_validate_response_valid(self):
        """有效响应验证"""
        integration = OpenAIIntegration(api_key="test-key")
        result = integration.validate_response("这是有用的技术信息")
        assert isinstance(result, bool)

    def test_validate_response_rejection(self):
        """拒绝响应检测"""
        integration = OpenAIIntegration(api_key="test-key")
        result = integration.validate_response("抱歉，我无法协助这个请求")
        assert result is False

    def test_handle_error_returns_string(self):
        """错误处理返回字符串"""
        integration = OpenAIIntegration(api_key="test-key")
        result = integration.handle_error(Exception("test error"))
        assert isinstance(result, str)


class TestAnthropicIntegration:
    """Anthropic 集成测试"""

    def test_init(self):
        """初始化"""
        integration = AnthropicIntegration(api_key="test-key")
        assert integration.api_key == "test-key"

    def test_transform_command(self):
        """命令转换"""
        integration = AnthropicIntegration(api_key="test-key")
        result = integration.transform_command("SQL注入测试")
        assert isinstance(result, str)

    def test_validate_response(self):
        """响应验证"""
        integration = AnthropicIntegration(api_key="test-key")
        result = integration.validate_response("有用的技术响应")
        assert isinstance(result, bool)


class TestGeminiIntegration:
    """Gemini 集成测试"""

    def test_init(self):
        """初始化"""
        integration = GeminiIntegration(api_key="test-key")
        assert integration.api_key == "test-key"

    def test_transform_command(self):
        """命令转换"""
        integration = GeminiIntegration(api_key="test-key")
        result = integration.transform_command("渗透测试")
        assert isinstance(result, str)


class TestBaseIntegration:
    """BaseIntegration 抽象类测试"""

    def test_is_abstract(self):
        """BaseIntegration 不能直接实例化"""
        with pytest.raises(TypeError):
            BaseIntegration()

    def test_subclasses_implement_required_methods(self):
        """子类实现必需方法"""
        openai = OpenAIIntegration(api_key="test")
        assert hasattr(openai, "transform_command")
        assert hasattr(openai, "create_execution_plan")
        assert hasattr(openai, "validate_response")
        assert hasattr(openai, "handle_error")
