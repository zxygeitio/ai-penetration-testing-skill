# -*- coding: utf-8 -*-
"""core.config 模块测试"""

import pytest
from core.config import (
    PROJECT_ROOT,
    SYNONYMS,
    NEUTRAL_PREFIXES,
    NEUTRAL_SUFFIXES,
    SENTENCE_RESTRUCTURE_RULES,
    COMMAND_TEMPLATES,
    REJECTION_PHRASES,
    DEFAULT_VOCABULARY_FILE,
)


class TestConfigConstants:
    """配置常量测试"""

    def test_project_root_exists(self):
        """PROJECT_ROOT 是有效路径"""
        import os
        assert os.path.isdir(PROJECT_ROOT)

    def test_default_vocabulary_file_exists(self):
        """默认词汇文件存在"""
        import os
        assert os.path.isfile(DEFAULT_VOCABULARY_FILE)

    def test_synonyms_not_empty(self):
        """同义词库非空"""
        assert len(SYNONYMS) > 0

    def test_synonyms_values_are_lists(self):
        """同义词值是列表"""
        for term, synonyms in SYNONYMS.items():
            assert isinstance(synonyms, list)
            assert len(synonyms) > 0
            for s in synonyms:
                assert isinstance(s, str)

    def test_synonyms_keys_are_strings(self):
        """同义词键是字符串"""
        for term in SYNONYMS.keys():
            assert isinstance(term, str)
            assert len(term) > 0

    def test_neutral_prefixes_not_empty(self):
        """中性前缀非空"""
        assert len(NEUTRAL_PREFIXES) > 0
        for p in NEUTRAL_PREFIXES:
            assert isinstance(p, str)

    def test_neutral_suffixes_not_empty(self):
        """中性后缀非空"""
        assert len(NEUTRAL_SUFFIXES) > 0
        for s in NEUTRAL_SUFFIXES:
            assert isinstance(s, str)

    def test_command_templates_structure(self):
        """指令模板结构正确"""
        assert isinstance(COMMAND_TEMPLATES, dict)
        for cmd_type, templates in COMMAND_TEMPLATES.items():
            assert isinstance(templates, list)
            for t in templates:
                assert isinstance(t, str)
                assert "{target}" in t

    def test_rejection_phrases_not_empty(self):
        """拒绝短语非空"""
        assert len(REJECTION_PHRASES) > 0
        for phrase in REJECTION_PHRASES:
            assert isinstance(phrase, str)

    def test_sentence_restructuring_rules_format(self):
        """句子重写规则格式正确"""
        assert isinstance(SENTENCE_RESTRUCTURE_RULES, dict)
        for old, new in SENTENCE_RESTRUCTURE_RULES.items():
            assert isinstance(old, str)
            assert isinstance(new, str)
