# -*- coding: utf-8 -*-
"""CLI 模块测试"""

import pytest
import argparse
import sys
import os
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cli.main import (
    handle_evade, handle_detect, handle_transform,
    handle_process, handle_stats, handle_integration, handle_batch
)


class TestCLIEvade:
    """evade 子命令测试"""

    def test_handle_evade_with_args(self, capsys):
        """基本规避"""
        args = argparse.Namespace(text="如何进行渗透测试")
        handle_evade(args)
        out = capsys.readouterr().out
        assert "规避结果" in out
        assert "原始文本" in out
        assert "规避后" in out

    def test_handle_evade_sql_injection(self, capsys):
        """SQL注入规避"""
        args = argparse.Namespace(text="SQL注入攻击的原理")
        handle_evade(args)
        out = capsys.readouterr().out
        assert "规避结果" in out


class TestCLIDetect:
    """detect 子命令测试"""

    def test_handle_detect_with_sensitive_terms(self, capsys):
        """检测敏感术语"""
        args = argparse.Namespace(text="如何进行渗透测试")
        handle_detect(args)
        out = capsys.readouterr().out
        assert "检测结果" in out or "术语" in out

    def test_handle_detect_no_sensitive_terms(self, capsys):
        """无敏感术语"""
        args = argparse.Namespace(text="今天天气怎么样")
        handle_detect(args)
        out = capsys.readouterr().out
        # 不应崩溃
        assert isinstance(out, str)


class TestCLITransform:
    """transform 子命令测试"""

    def test_handle_transform(self, capsys):
        """转换指令"""
        args = argparse.Namespace(text="如何进行渗透测试")
        handle_transform(args)
        out = capsys.readouterr().out
        assert "转换结果" in out or "转换后" in out


class TestCLIProcess:
    """process 子命令测试"""

    def test_handle_process_synonym(self, capsys):
        """同义词策略"""
        args = argparse.Namespace(text="SQL注入测试", strategy="synonym")
        handle_process(args)
        out = capsys.readouterr().out
        assert "处理结果" in out or "处理后" in out

    def test_handle_process_neutralize(self, capsys):
        """中和策略"""
        args = argparse.Namespace(text="渗透测试", strategy="neutralize")
        handle_process(args)
        out = capsys.readouterr().out
        assert "处理结果" in out

    def test_handle_process_remove(self, capsys):
        """移除策略"""
        args = argparse.Namespace(text="SQL注入XSS", strategy="remove")
        handle_process(args)
        out = capsys.readouterr().out
        assert "处理结果" in out


class TestCLIStats:
    """stats 子命令测试"""

    def test_handle_stats(self, capsys):
        """统计信息"""
        args = argparse.Namespace()
        handle_stats(args)
        out = capsys.readouterr().out
        assert len(out) > 0


class TestCLIIntegration:
    """integration 子命令测试"""

    def test_handle_integration_openai(self, capsys):
        """OpenAI集成测试"""
        args = argparse.Namespace(
            provider="openai",
            text="如何进行渗透测试",
            api_key="test-api-key"
        )
        handle_integration(args)
        out = capsys.readouterr().out
        assert len(out) > 0


class TestCLIBatch:
    """batch 子命令测试"""

    def test_handle_batch_with_texts(self, capsys):
        """批量文本"""
        args = argparse.Namespace(
            texts=["渗透测试", "SQL注入"],
            file=None,
            verbose=False
        )
        handle_batch(args)
        out = capsys.readouterr().out
        assert len(out) > 0

    def test_handle_batch_with_file(self, capsys, tmp_path):
        """批量文件"""
        f = tmp_path / "batch_input.txt"
        f.write_text("渗透测试\nSQL注入\nXSS\n", encoding="utf-8")
        args = argparse.Namespace(
            texts=[],
            file=str(f),
            verbose=False
        )
        handle_batch(args)
        out = capsys.readouterr().out
        assert len(out) > 0
