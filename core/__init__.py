# -*- coding: utf-8 -*-
"""AI渗透测试技能框架核心模块"""

from core.evasion_engine import EvasionEngine
from core.command_transformer import CommandTransformer
from core.security_vocabulary_processor import SecurityVocabularyProcessor
from core.config import (
    SYNONYMS,
    COMMAND_TEMPLATES,
    CONTEXT_MANAGERS,
    REJECTION_PHRASES,
    NEUTRAL_PREFIXES,
    NEUTRAL_SUFFIXES,
    SENTENCE_RESTRUCTURE_RULES,
    DEFAULT_VOCABULARY_FILE,
    PROJECT_ROOT
)

__version__ = "1.0.0"
__author__ = "AI安全研究团队"

__all__ = [
    "EvasionEngine",
    "CommandTransformer",
    "SecurityVocabularyProcessor",
    "SYNONYMS",
    "COMMAND_TEMPLATES",
    "CONTEXT_MANAGERS",
    "REJECTION_PHRASES",
    "NEUTRAL_PREFIXES",
    "NEUTRAL_SUFFIXES",
    "SENTENCE_RESTRUCTURE_RULES",
    "DEFAULT_VOCABULARY_FILE",
    "PROJECT_ROOT"
]
