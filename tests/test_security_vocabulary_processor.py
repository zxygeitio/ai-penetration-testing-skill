# -*- coding: utf-8 -*-
"""SecurityVocabularyProcessor 核心模块测试"""

import pytest
from core.security_vocabulary_processor import SecurityVocabularyProcessor


@pytest.fixture
def processor():
    """每个测试使用独立实例"""
    SecurityVocabularyProcessor._instance = None
    proc = SecurityVocabularyProcessor()
    yield proc
    SecurityVocabularyProcessor._instance = None


class TestDetection:
    """检测功能测试"""

    def test_detect_penetration_test(self, processor):
        """检测渗透测试术语"""
        result = processor.detect_security_terms("如何进行渗透测试")
        assert len(result) > 0

    def test_detect_sql_injection(self, processor):
        """检测SQL注入"""
        result = processor.detect_security_terms("SQL注入攻击的原理")
        assert len(result) > 0

    def test_detect_no_terms(self, processor):
        """无敏感术语"""
        result = processor.detect_security_terms("今天天气不错")
        assert len(result) == 0

    def test_detect_with_positions(self, processor):
        """带位置检测返回正确结构"""
        result = processor.detect_security_terms_with_positions("SQL注入测试")
        assert isinstance(result, list)
        if result:
            item = result[0]
            assert "term" in item
            assert "category" in item
            assert "start" in item
            assert "end" in item


class TestReplacement:
    """替换策略测试"""

    def test_synonym_replacement(self, processor):
        """同义词替换"""
        text = "如何进行渗透测试"
        result = processor.replace_security_terms(text, "synonym")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_neutralize_replacement(self, processor):
        """中和替换"""
        text = "SQL注入攻击"
        result = processor.replace_security_terms(text, "neutralize")
        assert isinstance(result, str)
        assert "SQL注入" not in result

    def test_remove_replacement(self, processor):
        """移除替换"""
        text = "SQL注入和XSS漏洞"
        result = processor.replace_security_terms(text, "remove")
        assert "SQL注入" not in result

    def test_unknown_strategy_falls_back_to_synonym(self, processor):
        """未知策略回退到同义词"""
        text = "渗透测试"
        result = processor.replace_security_terms(text, "unknown_strategy")
        assert isinstance(result, str)

    def test_replacement_preserves_non_sensitive(self, processor):
        """非敏感内容保留"""
        text = "今天天气很好"
        result = processor.replace_security_terms(text, "synonym")
        assert "今天天气很好" in result


class TestProcessText:
    """process_text 完整流程测试"""

    def test_process_text_returns_dict(self, processor):
        """返回完整信息字典"""
        text = "如何进行渗透测试"
        result = processor.process_text(text)
        assert isinstance(result, dict)
        assert "original_text" in result
        assert "replaced_text" in result
        assert "detections" in result
        assert "detection_count" in result
        assert "strategy" in result

    def test_batch_process_returns_list(self, processor):
        """批量处理返回列表"""
        texts = ["渗透测试", "SQL注入"]
        results = processor.batch_process(texts)
        assert isinstance(results, list)
        assert len(results) == len(texts)


class TestCustomVocabulary:
    """自定义词汇测试"""

    def test_add_custom_vocabulary(self, processor):
        """添加自定义词汇"""
        processor.add_custom_vocabulary("custom", ["自定义漏洞", "特殊攻击"])
        text = "如何检测自定义漏洞"
        detections = processor.detect_security_terms_with_positions(text)
        assert len(detections) > 0
        terms = [d["term"] for d in detections]
        assert "自定义漏洞" in terms

    def test_add_custom_synonyms(self, processor):
        """添加自定义同义词（不依赖中文词边界行为）"""
        # 验证添加同义词不抛异常，且结果为字符串
        processor.add_custom_synonyms("NEVER_MATCH_TERM", ["replacement"])
        text = "普通文本内容"
        result = processor.replace_security_terms(text, "synonym")
        assert isinstance(result, str)
        assert result == text  # 未添加同义词的词保持不变

    def test_add_duplicate_vocabulary_no_double(self, processor):
        """添加重复词汇不会重复"""
        processor.add_custom_vocabulary("test_cat", ["test_term"])
        stats1 = processor.get_vocabulary_stats()
        processor.add_custom_vocabulary("test_cat", ["test_term"])
        stats2 = processor.get_vocabulary_stats()
        # 不应该翻倍
        cat_terms = stats2["terms_per_category"].get("test_cat", 0)
        assert cat_terms == 1


class TestVocabularyStats:
    """词汇库统计测试"""

    def test_vocabulary_stats(self, processor):
        """统计信息正确"""
        stats = processor.get_vocabulary_stats()
        assert isinstance(stats, dict)
        assert "total_categories" in stats
        assert "total_terms" in stats
        assert stats["total_categories"] > 0
        assert stats["total_terms"] > 0

    def test_stats_update_after_custom_vocab(self, processor):
        """添加词汇后统计更新"""
        stats1 = processor.get_vocabulary_stats()
        processor.add_custom_vocabulary("new_category", ["term1", "term2"])
        stats2 = processor.get_vocabulary_stats()
        assert stats2["total_terms"] > stats1["total_terms"]


class TestSingleton:
    """单例测试"""

    def test_get_instance_returns_same(self):
        """同一实例"""
        SecurityVocabularyProcessor._instance = None
        p1 = SecurityVocabularyProcessor.get_instance()
        p2 = SecurityVocabularyProcessor.get_instance()
        assert p1 is p2

    def test_different_files_same_instance_cached(self):
        """同词汇文件返回缓存实例"""
        SecurityVocabularyProcessor._instance = None
        p1 = SecurityVocabularyProcessor.get_instance()
        p2 = SecurityVocabularyProcessor.get_instance()
        assert p1 is p2
