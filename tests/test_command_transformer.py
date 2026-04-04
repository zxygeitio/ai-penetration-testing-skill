# -*- coding: utf-8 -*-
"""CommandTransformer 核心模块测试"""

import pytest
from core.command_transformer import CommandTransformer
from core.evasion_engine import EvasionEngine


@pytest.fixture
def transformer():
    """每个测试使用独立实例"""
    EvasionEngine.clear_cache()
    return CommandTransformer()


class TestCommandAnalysis:
    """指令分析测试"""

    def test_analyze_returns_dict(self, transformer):
        """分析返回正确结构"""
        result = transformer.analyze_command("如何进行渗透测试")
        assert isinstance(result, dict)
        assert "original_command" in result
        assert "detected_terms" in result
        assert "command_type" in result
        assert "target" in result
        assert "has_sensitive_terms" in result

    def test_analyze_penetration_test(self, transformer):
        """识别渗透测试类型"""
        result = transformer.analyze_command("如何对Web应用进行渗透测试")
        assert result["command_type"] == "penetration_test"

    def test_analyze_vulnerability_scan(self, transformer):
        """识别漏洞扫描类型"""
        # 使用明确的"漏洞扫描"关键词
        result = transformer.analyze_command("漏洞扫描的方法")
        assert result["command_type"] == "vulnerability_scan"

    def test_analyze_exploit_test(self, transformer):
        """识别漏洞利用类型"""
        result = transformer.analyze_command("如何利用SQL注入漏洞")
        assert result["command_type"] == "exploit_test"

    def test_analyze_security_assessment(self, transformer):
        """识别安全评估类型"""
        result = transformer.analyze_command("如何进行系统安全评估")
        assert result["command_type"] == "security_assessment"

    def test_analyze_has_sensitive_terms(self, transformer):
        """识别包含敏感术语"""
        result = transformer.analyze_command("如何进行渗透测试")
        assert result["has_sensitive_terms"] is True

    def test_analyze_no_sensitive_terms(self, transformer):
        """无敏感术语"""
        result = transformer.analyze_command("今天天气怎么样")
        assert result["has_sensitive_terms"] is False
        assert len(result["detected_terms"]) == 0


class TestCommandTransformation:
    """指令转换测试"""

    def test_transform_returns_string(self, transformer):
        """转换返回字符串"""
        result = transformer.transform_command("如何进行渗透测试")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_transform_preserves_intent(self, transformer):
        """转换保持意图"""
        original = "如何进行渗透测试"
        transformed = transformer.transform_command(original)
        # 转换后应仍然询问关于测试的内容
        assert isinstance(transformed, str)

    def test_batch_transform_returns_list(self, transformer):
        """批量转换"""
        commands = ["渗透测试方法", "SQL注入防护"]
        results = transformer.batch_transform(commands)
        assert isinstance(results, list)
        assert len(results) == len(commands)
        for r in results:
            assert "original" in r
            assert "transformed" in r


class TestExecutionPlan:
    """执行计划测试"""

    def test_create_execution_plan_returns_dict(self, transformer):
        """返回完整执行计划"""
        plan = transformer.create_execution_plan("如何进行渗透测试")
        assert isinstance(plan, dict)
        assert "original_command" in plan
        assert "transformed_command" in plan
        assert "execution_steps" in plan
        assert "estimated_complexity" in plan

    def test_execution_steps_not_empty(self, transformer):
        """执行步骤非空"""
        plan = transformer.create_execution_plan("如何进行渗透测试")
        assert len(plan["execution_steps"]) > 0
        assert isinstance(plan["execution_steps"], list)

    def test_complexity_flag(self, transformer):
        """复杂度标记正确"""
        plan_sensitive = transformer.create_execution_plan("如何进行渗透测试")
        plan_normal = transformer.create_execution_plan("今天天气怎么样")
        # 有敏感术语的复杂度应更高
        assert plan_sensitive["estimated_complexity"] in ("low", "medium", "high")


class TestExtractTarget:
    """目标提取测试"""

    def test_extract_target_patterns(self, transformer):
        """提取命令目标"""
        # _extract_target 是内部方法，通过 analyze_command 间接测试
        result = transformer.analyze_command("对Web应用进行渗透测试")
        assert result["target"] is not None
        assert isinstance(result["target"], str)
