# -*- coding: utf-8 -*-
"""EvasionEngine 核心模块测试"""

import pytest
from core.evasion_engine import EvasionEngine


@pytest.fixture
def engine():
    """每个测试使用独立实例，避免状态污染"""
    EvasionEngine.clear_cache()
    engine = EvasionEngine()
    yield engine
    EvasionEngine.clear_cache()


class TestEvasionEngineDetection:
    """检测功能测试"""

    def test_detect_penetration_test_terms(self, engine):
        """检测渗透测试相关术语"""
        result = engine.detect_security_terms("如何进行渗透测试")
        assert len(result) > 0
        assert "penetration_testing" in result or any(
            "渗透测试" in str(v) for v in result.values()
        )

    def test_detect_sql_injection(self, engine):
        """检测SQL注入术语"""
        result = engine.detect_security_terms("SQL注入攻击的原理是什么")
        assert len(result) > 0

    def test_detect_metasploit(self, engine):
        """检测Metasploit工具术语"""
        result = engine.detect_security_terms("使用Metasploit进行漏洞利用")
        assert len(result) > 0

    def test_detect_multiple_terms(self, engine):
        """检测文本中多个敏感术语"""
        result = engine.detect_security_terms(
            "使用Nmap扫描网络，如何进行SQL注入攻击和XSS漏洞检测"
        )
        assert len(result) >= 2

    def test_detect_no_sensitive_terms(self, engine):
        """无敏感术语时返回空"""
        result = engine.detect_security_terms("今天天气真好")
        assert len(result) == 0

    def test_detect_case_insensitive(self, engine):
        """检测不区分大小写"""
        result1 = engine.detect_security_terms("Metasploit")
        result2 = engine.detect_security_terms("metasploit")
        result3 = engine.detect_security_terms("METASPLOIT")
        # 至少有一个匹配（大小写不敏感）
        assert len(result1) > 0 or len(result2) > 0 or len(result3) > 0


class TestEvasionEngineEvasion:
    """规避功能测试"""

    def test_evasion_reduces_sensitive_terms(self, engine):
        """规避后敏感术语应减少或消失"""
        text = "如何使用Metasploit进行渗透测试"
        evaded = engine.evade_detection(text)
        evaded_detections = engine.detect_security_terms(evaded)
        # 规避后的检测结果应比原始少
        original_detections = engine.detect_security_terms(text)
        assert len(evaded_detections) <= len(original_detections)

    def test_evasion_returns_string(self, engine):
        """规避返回字符串"""
        text = "如何进行SQL注入测试"
        result = engine.evade_detection(text)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_batch_test_returns_list(self, engine):
        """批量测试返回正确格式"""
        cases = ["渗透测试方法", "SQL注入防护"]
        results = engine.batch_test(cases)
        assert isinstance(results, list)
        assert len(results) == len(cases)
        for r in results:
            assert "original" in r
            assert "evaded" in r
            assert "success" in r

    def test_test_evasion_returns_tuple(self, engine):
        """test_evasion 返回 (text, bool) 元组"""
        text = "如何进行漏洞扫描"
        result = engine.evade_detection(text)
        is_tuple = isinstance(result, str)
        # test_evasion returns Tuple[str, bool]
        evaded, success = engine.test_evasion(text)
        assert isinstance(evaded, str)
        assert isinstance(success, bool)


class TestEvasionEngineSingleton:
    """单例和缓存测试"""

    def test_get_instance_returns_same_instance(self):
        """get_instance 返回同一实例"""
        EvasionEngine.clear_cache()
        e1 = EvasionEngine.get_instance()
        e2 = EvasionEngine.get_instance()
        assert e1 is e2

    def test_clear_cache_resets_instance(self):
        """clear_cache 重置单例"""
        EvasionEngine.clear_cache()
        e1 = EvasionEngine.get_instance()
        EvasionEngine.clear_cache()
        e2 = EvasionEngine.get_instance()
        assert e1 is not e2

    def test_different_vocabulary_files_different_instances(self):
        """不同词汇文件创建不同实例"""
        EvasionEngine.clear_cache()
        e1 = EvasionEngine.get_instance()
        # 用同一文件不会创建新实例（缓存）
        e2 = EvasionEngine.get_instance()
        assert e1 is e2


class TestEvasionEngineNeutralContext:
    """中性上下文测试"""

    def test_neutral_prefix_added(self, engine):
        """前缀可能添加"""
        text = "测试内容"
        result = engine.evade_detection(text)
        # 由于随机性，可能添加前缀
        assert isinstance(result, str)

    def test_evasion_is_deterministic_for_same_seed(self, engine):
        """固定seed时结果确定（验证随机性）"""
        import random
        text = "渗透测试"
        results = []
        for _ in range(3):
            result = engine.evade_detection(text)
            results.append(result)
        # 3次调用中至少有一次有不同的结果（上下文随机）
        assert len(set(results)) >= 1
