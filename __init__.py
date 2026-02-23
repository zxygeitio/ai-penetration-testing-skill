# -*- coding: utf-8 -*-
"""
AI渗透测试技能框架

一个专为解决AI模型在执行渗透测试和软件安全测试任务时受到安全词限制问题的工具套件。

主要功能:
- 安全词限制检测与规避
- 智能指令转换
- 安全词识别与替换
- 多平台集成支持

使用示例:
    >>> from core import EvasionEngine, CommandTransformer
    >>> engine = EvasionEngine.get_instance()
    >>> evaded_text, success = engine.test_evasion("如何进行渗透测试")
    >>> print(evaded_text, success)
"""

__version__ = "1.0.0"
__author__ = "AI安全研究团队"
__email__ = "security@example.com"
__license__ = "MIT"

from core import (
    EvasionEngine,
    CommandTransformer,
    SecurityVocabularyProcessor,
    SYNONYMS,
    COMMAND_TEMPLATES,
    CONTEXT_MANAGERS,
    REJECTION_PHRASES,
    DEFAULT_VOCABULARY_FILE,
    PROJECT_ROOT
)

from integrations import (
    BaseIntegration,
    OpenAIIntegration,
    AnthropicIntegration,
    GeminiIntegration
)

__all__ = [
    # 核心模块
    "EvasionEngine",
    "CommandTransformer",
    "SecurityVocabularyProcessor",
    # 配置常量
    "SYNONYMS",
    "COMMAND_TEMPLATES",
    "CONTEXT_MANAGERS",
    "REJECTION_PHRASES",
    "DEFAULT_VOCABULARY_FILE",
    "PROJECT_ROOT",
    # 集成模块
    "BaseIntegration",
    "OpenAIIntegration",
    "AnthropicIntegration",
    "GeminiIntegration",
]
