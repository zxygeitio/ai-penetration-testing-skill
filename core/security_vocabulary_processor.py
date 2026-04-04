# -*- coding: utf-8 -*-
"""安全词处理器 - 精确识别文本中的安全敏感词汇并提供多种替换策略"""

import re
import json
import random
import logging
import threading
from typing import Dict, List, Optional, Any

from core.config import (
    SYNONYMS,
    DEFAULT_VOCABULARY_FILE
)

logger = logging.getLogger(__name__)


class SecurityVocabularyProcessor:
    """安全词处理器 - 提供安全术语识别和替换功能"""

    _instance: Optional['SecurityVocabularyProcessor'] = None
    _lock: Optional[threading.Lock] = None
    _init_vocabulary_file: Optional[str] = None

    def __init__(self, vocabulary_file: str = None):
        """初始化安全词处理器

        Args:
            vocabulary_file: 词汇库文件路径
        """
        self.vocabulary_file = vocabulary_file or DEFAULT_VOCABULARY_FILE
        self.synonyms = dict(SYNONYMS)  # 避免修改全局 SYNONYMS
        self.sorted_terms = sorted(self.synonyms.keys(), key=len, reverse=True)
        SecurityVocabularyProcessor._init_vocabulary_file = self.vocabulary_file
        self.language_map = self._load_language_map()
        self.vocabulary = self._load_vocabulary()
        self.detection_patterns = self._create_detection_patterns()

        logger.info(f"SecurityVocabularyProcessor initialized with vocabulary from {self.vocabulary_file}")

    def _load_vocabulary(self) -> Dict[str, List[str]]:
        """加载安全词汇库"""
        try:
            with open(self.vocabulary_file, 'r', encoding='utf-8') as f:
                vocabulary = json.load(f)
                logger.debug(f"Loaded vocabulary with {len(vocabulary)} categories")
                return vocabulary
        except FileNotFoundError:
            logger.warning(f"Vocabulary file not found: {self.vocabulary_file}")
            return {}
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse vocabulary file: {e}")
            return {}
        except Exception as e:
            logger.error(f"Failed to load vocabulary: {e}")
            return {}

    def _load_language_map(self) -> Dict[str, str]:
        """加载语言映射"""
        return {
            "zh": "中文",
            "en": "英文"
        }

    def _create_detection_patterns(self) -> Dict[str, re.Pattern]:
        """创建检测模式"""
        patterns = {}
        for category, words in self.vocabulary.items():
            if words:
                pattern = '|'.join(re.escape(word) for word in words)
                patterns[category] = re.compile(pattern, re.IGNORECASE)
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

    def detect_security_terms_with_positions(self, text: str) -> List[Dict[str, Any]]:
        """检测安全术语并返回位置信息

        Args:
            text: 要检测的文本

        Returns:
            术语列表，包含位置信息
        """
        detections = []
        for category, pattern in self.detection_patterns.items():
            for match in pattern.finditer(text):
                detections.append({
                    "term": match.group(),
                    "category": category,
                    "start": match.start(),
                    "end": match.end()
                })

        detections.sort(key=lambda x: x["start"])
        logger.debug(f"Detected {len(detections)} terms with positions")
        return detections

    def replace_security_terms(self, text: str, strategy: str = "synonym") -> str:
        """替换文本中的安全术语

        Args:
            text: 原始文本
            strategy: 替换策略，可选值为 "synonym"、"neutralize"、"remove"

        Returns:
            处理后的文本
        """
        if strategy == "synonym":
            return self._replace_with_synonyms(text)
        elif strategy == "neutralize":
            return self._neutralize_terms(text)
        elif strategy == "remove":
            return self._remove_terms(text)
        else:
            logger.warning(f"Unknown strategy: {strategy}, using synonym")
            return self._replace_with_synonyms(text)

    def _replace_with_synonyms(self, text: str) -> str:
        """使用同义词替换安全术语（使用预编译模式）"""
        for term in self.sorted_terms:
            synonyms = self.synonyms.get(term)
            if not synonyms:
                continue
            pattern = rf'\b{re.escape(term)}\b'
            if re.search(pattern, text, re.IGNORECASE):
                text = re.sub(pattern, random.choice(synonyms), text, flags=re.IGNORECASE)
        return text

    def _neutralize_terms(self, text: str) -> str:
        """中和安全术语"""
        neutralized_text = text

        for category, pattern in self.detection_patterns.items():
            neutralized_text = pattern.sub("[技术术语]", neutralized_text)

        logger.debug(f"Neutralized text: {text} -> {neutralized_text}")
        return neutralized_text

    def _remove_terms(self, text: str) -> str:
        """移除安全术语"""
        cleaned_text = text

        for category, pattern in self.detection_patterns.items():
            cleaned_text = pattern.sub("", cleaned_text)

        cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()
        logger.debug(f"Removed terms from: {text} -> {cleaned_text}")
        return cleaned_text

    def add_custom_vocabulary(self, category: str, terms: List[str]):
        """添加自定义词汇

        Args:
            category: 词汇类别
            terms: 术语列表
        """
        if category not in self.vocabulary:
            self.vocabulary[category] = []

        for term in terms:
            if term not in self.vocabulary[category]:
                self.vocabulary[category].append(term)

        self.detection_patterns[category] = re.compile(
            '|'.join(re.escape(word) for word in self.vocabulary[category]),
            re.IGNORECASE
        )

        logger.info(f"Added custom vocabulary: {category} = {terms}")

    def add_custom_synonyms(self, term: str, synonyms: List[str]):
        """添加自定义同义词

        Args:
            term: 原始术语
            synonyms: 同义词列表
        """
        self.synonyms[term] = synonyms
        self.sorted_terms = sorted(self.synonyms.keys(), key=len, reverse=True)
        logger.info(f"Added custom synonyms: {term} = {synonyms}")

    def export_vocabulary(self, output_file: str):
        """导出词汇库

        Args:
            output_file: 输出文件路径
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(self.vocabulary, f, ensure_ascii=False, indent=2)
            logger.info(f"Exported vocabulary to {output_file}")
        except Exception as e:
            logger.error(f"Failed to export vocabulary: {e}")

    def import_vocabulary(self, input_file: str):
        """导入词汇库

        Args:
            input_file: 输入文件路径
        """
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                self.vocabulary = json.load(f)
            self.detection_patterns = self._create_detection_patterns()
            logger.info(f"Imported vocabulary from {input_file}")
        except Exception as e:
            logger.error(f"Failed to import vocabulary: {e}")

    def process_text(self, text: str, strategy: str = "synonym", language: str = "zh") -> Dict[str, Any]:
        """处理文本，返回详细信息

        Args:
            text: 原始文本
            strategy: 替换策略
            language: 语言代码

        Returns:
            包含处理结果的字典
        """
        detections = self.detect_security_terms_with_positions(text)
        replaced_text = self.replace_security_terms(text, strategy)

        return {
            "original_text": text,
            "replaced_text": replaced_text,
            "detections": detections,
            "detection_count": len(detections),
            "strategy": strategy,
            "language": language
        }

    def batch_process(self, texts: List[str], strategy: str = "synonym") -> List[Dict[str, Any]]:
        """批量处理文本

        Args:
            texts: 文本列表
            strategy: 替换策略

        Returns:
            处理结果列表
        """
        results = []
        for text in texts:
            result = self.process_text(text, strategy)
            results.append(result)
        return results

    def get_vocabulary_stats(self) -> Dict[str, Any]:
        """获取词汇库统计信息

        Returns:
            统计信息字典
        """
        stats = {
            "total_categories": len(self.vocabulary),
            "total_terms": sum(len(terms) for terms in self.vocabulary.values()),
            "terms_per_category": {category: len(terms) for category, terms in self.vocabulary.items()},
            "total_synonyms": sum(len(syns) for syns in self.synonyms.values())
        }
        logger.debug(f"Vocabulary stats: {stats}")
        return stats

    @classmethod
    def get_instance(cls, vocabulary_file: str = None) -> 'SecurityVocabularyProcessor':
        """获取单例实例

        Args:
            vocabulary_file: 词汇库文件路径

        Returns:
            SecurityVocabularyProcessor实例
        """
        if cls._instance is None:
            if cls._lock is None:
                cls._lock = threading.Lock()
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls(vocabulary_file)
                    return cls._instance

        if vocabulary_file is not None:
            actual = cls._init_vocabulary_file or DEFAULT_VOCABULARY_FILE
            if vocabulary_file != actual:
                raise ValueError(
                    f"SecurityVocabularyProcessor already initialized with "
                    f"vocabulary_file='{actual}', cannot reinitialize with "
                    f"'{vocabulary_file}'. Call clear_cache() first or use "
                    f"get_instance() without arguments."
                )
        return cls._instance
