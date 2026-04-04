# -*- coding: utf-8 -*-
"""规避引擎 - 检测和规避AI系统的安全词限制机制"""

import json
import re
import random
import logging
import threading
from typing import Dict, List, Optional, Tuple

from core.config import (
    SYNONYMS,
    NEUTRAL_PREFIXES,
    NEUTRAL_SUFFIXES,
    SENTENCE_RESTRUCTURE_RULES,
    DEFAULT_VOCABULARY_FILE
)

logger = logging.getLogger(__name__)


class EvasionEngine:
    """规避引擎 - 负责检测和规避AI系统的安全词限制机制"""

    _instance: Optional['EvasionEngine'] = None
    _lock: Optional[threading.Lock] = None
    _vocabulary_cache: Optional[Dict[str, List[str]]] = None
    _detection_patterns_cache: Optional[Dict[str, re.Pattern]] = None
    _replacement_patterns_cache: Optional[Dict[str, re.Pattern]] = None

    def __init__(self, vocabulary_file: str = None, seed: int = None):
        """初始化规避引擎

        Args:
            vocabulary_file: 安全词汇库文件路径，默认为None使用缓存
            seed: 随机种子，用于测试可复现性，默认为None使用系统随机
        """
        self.vocabulary_file = vocabulary_file or DEFAULT_VOCABULARY_FILE
        self.synonyms = SYNONYMS
        self.sorted_terms = sorted(self.synonyms.keys(), key=len, reverse=True)

        if seed is not None:
            random.seed(seed)

        if EvasionEngine._vocabulary_cache is None:
            EvasionEngine._vocabulary_cache = self._load_vocabulary(self.vocabulary_file)

        if EvasionEngine._detection_patterns_cache is None:
            EvasionEngine._detection_patterns_cache = self._create_detection_patterns(
                EvasionEngine._vocabulary_cache
            )

        if EvasionEngine._replacement_patterns_cache is None:
            EvasionEngine._replacement_patterns_cache = self._build_replacement_patterns(
                self.synonyms
            )

        self.vocabulary = EvasionEngine._vocabulary_cache
        self.detection_patterns = EvasionEngine._detection_patterns_cache
        self._replacement_patterns = EvasionEngine._replacement_patterns_cache

        logger.info(f"EvasionEngine initialized with vocabulary from {self.vocabulary_file}")

    def _load_vocabulary(self, file_path: str) -> Dict[str, List[str]]:
        """加载安全词汇库

        Args:
            file_path: 词汇库文件路径

        Returns:
            词汇库字典
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                vocabulary = json.load(f)
                logger.debug(f"Loaded vocabulary with {len(vocabulary)} categories")
                return vocabulary
        except FileNotFoundError:
            logger.warning(f"Vocabulary file not found: {file_path}, using empty vocabulary")
            return {}
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse vocabulary file: {e}")
            return {}
        except Exception as e:
            logger.error(f"Failed to load vocabulary: {e}")
            return {}

    def _create_detection_patterns(self, vocabulary: Dict[str, List[str]]) -> Dict[str, re.Pattern]:
        """创建检测模式

        Args:
            vocabulary: 词汇库字典

        Returns:
            正则表达式模式字典
        """
        patterns = {}
        for category, words in vocabulary.items():
            if words:
                pattern = '|'.join(re.escape(word) for word in words)
                patterns[category] = re.compile(pattern, re.IGNORECASE)
        return patterns

    @classmethod
    def _build_replacement_patterns(cls, synonyms: Dict[str, List[str]]) -> Dict[str, re.Pattern]:
        """为每个敏感词预编译匹配模式

        中文/混合术语不使用 \\b 词边界（\\b 对中文不生效），
        改为直接匹配术语本身，辅以首尾边界确保精确度。
        """
        patterns = {}
        for term in synonyms:
            # 统一使用 (?<!...)...(?!...) 边界，仅排除 ASCII 词字符
            # 避免 \b 在 UNICODE 模式下对中文字符失效
            pattern = re.compile(
                rf'(?<![a-zA-Z0-9_]){re.escape(term)}(?![a-zA-Z0-9_])',
                re.IGNORECASE
            )
            patterns[term] = pattern
        return patterns

    def detect_security_terms(self, text: str) -> Dict[str, List[str]]:
        """检测文本中的安全术语

        Args:
            text: 要检测的文本

        Returns:
            字典，键为术语类别，值为该类别下检测到的术语列表
        """
        detected = {}
        for category, pattern in self.detection_patterns.items():
            matches = pattern.findall(text)
            if matches:
                detected[category] = matches

        if detected:
            logger.debug(f"Detected security terms: {detected}")

        return detected

    def evade_detection(self, text: str) -> str:
        """规避安全检测

        Args:
            text: 原始文本

        Returns:
            处理后的文本，已应用规避策略
        """
        evaded_text = self._replace_sensitive_terms(text)
        evaded_text = self._restructure_sentences(evaded_text)
        evaded_text = self._add_neutral_context(evaded_text)

        logger.debug(f"Evaded text: {text} -> {evaded_text}")
        return evaded_text

    def _replace_sensitive_terms(self, text: str) -> str:
        """替换敏感术语（使用预编译模式，避免重复编译）"""
        for term in self.sorted_terms:
            compiled = self._replacement_patterns.get(term)
            if compiled and compiled.search(text):
                synonym = random.choice(self.synonyms[term])
                text = compiled.sub(synonym, text)
        return text

    def _restructure_sentences(self, text: str) -> str:
        """重写句子结构

        Args:
            text: 文本

        Returns:
            重写后的文本
        """
        for old, new in SENTENCE_RESTRUCTURE_RULES.items():
            if old in text:
                text = text.replace(old, new)

        return text

    def _add_neutral_context(self, text: str) -> str:
        """添加中性上下文

        Args:
            text: 文本

        Returns:
            添加上下文后的文本
        """
        if random.random() > 0.5:
            prefix = random.choice(NEUTRAL_PREFIXES)
            text = prefix + text

        if random.random() > 0.5:
            suffix = random.choice(NEUTRAL_SUFFIXES)
            text = text + suffix

        return text

    def test_evasion(self, original_text: str) -> Tuple[str, bool]:
        """测试规避效果

        Args:
            original_text: 原始文本

        Returns:
            元组，包含处理后的文本和规避是否成功的布尔值
        """
        evaded_text = self.evade_detection(original_text)
        detection_result = self.detect_security_terms(evaded_text)
        success = len(detection_result) == 0

        logger.info(f"Evasion test result: success={success}, original={original_text}, evaded={evaded_text}")
        return evaded_text, success

    def batch_test(self, test_cases: List[str]) -> List[Dict]:
        """批量测试规避效果

        Args:
            test_cases: 测试用例列表

        Returns:
            结果列表
        """
        results = []
        for test_case in test_cases:
            evaded, success = self.test_evasion(test_case)
            results.append({
                "original": test_case,
                "evaded": evaded,
                "success": success
            })
        return results

    @classmethod
    def get_instance(cls, vocabulary_file: str = None, seed: int = None) -> 'EvasionEngine':
        """获取单例实例

        Args:
            vocabulary_file: 词汇库文件路径
            seed: 随机种子，用于测试可复现性

        Returns:
            EvasionEngine实例
        """
        if cls._instance is None:
            if cls._lock is None:
                cls._lock = threading.Lock()
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls(vocabulary_file, seed)
                    return cls._instance

        # 实例已存在：vocabulary_file=None 时复用，否则报错（防止静默忽略）
        if vocabulary_file is not None:
            actual = cls._instance.vocabulary_file or DEFAULT_VOCABULARY_FILE
            if vocabulary_file != actual:
                raise ValueError(
                    f"EvasionEngine already initialized with vocabulary_file='{actual}', "
                    f"cannot reinitialize with '{vocabulary_file}'. "
                    f"Call clear_cache() first or use get_instance() without arguments."
                )
        return cls._instance

    @classmethod
    def clear_cache(cls):
        """清除缓存"""
        if cls._lock is None:
            cls._lock = threading.Lock()
        with cls._lock:
            cls._vocabulary_cache = None
            cls._detection_patterns_cache = None
            cls._replacement_patterns_cache = None
            cls._instance = None
        logger.info("EvasionEngine cache cleared")
