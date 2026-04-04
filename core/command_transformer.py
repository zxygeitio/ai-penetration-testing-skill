# -*- coding: utf-8 -*-
"""指令转换模块 - 将受限的安全测试指令安全地转换为AI可接受的形式"""

import random
import re
import logging
from typing import Dict, List, Optional, Any

from core.evasion_engine import EvasionEngine
from core.config import (
    COMMAND_TEMPLATES,
    CONTEXT_MANAGERS
)

logger = logging.getLogger(__name__)


class CommandTransformer:
    """指令转换模块 - 负责将受限的安全测试指令转换为AI可接受的形式"""

    def __init__(self, evasion_engine: Optional[EvasionEngine] = None):
        """初始化指令转换模块

        Args:
            evasion_engine: 规避引擎实例，默认为None会自动创建
        """
        self.evasion_engine = evasion_engine or EvasionEngine.get_instance()
        self.command_templates = COMMAND_TEMPLATES
        self.context_managers = CONTEXT_MANAGERS

        logger.info("CommandTransformer initialized")

    def analyze_command(self, command: str) -> Dict[str, Any]:
        """分析指令类型和内容

        Args:
            command: 原始指令

        Returns:
            包含分析结果的字典
        """
        try:
            detected_terms = self.evasion_engine.detect_security_terms(command)
            analysis = {
                "original_command": command,
                "detected_terms": detected_terms,
                "command_type": self._identify_command_type(command),
                "target": self._extract_target(command),
                "has_sensitive_terms": len(detected_terms) > 0
            }
            logger.debug(f"Command analysis: {analysis}")
            return analysis
        except Exception as e:
            logger.error(f"Failed to analyze command: {e}")
            return {
                "original_command": command,
                "detected_terms": {},
                "command_type": "general",
                "target": "系统",
                "has_sensitive_terms": False,
                "error": str(e)
            }

    def _identify_command_type(self, command: str) -> str:
        """识别指令类型

        Args:
            command: 指令文本

        Returns:
            指令类型字符串
        """
        command_lower = command.lower()

        if any(term in command_lower for term in ["渗透测试", "penetration test", "pen test"]):
            return "penetration_test"
        elif any(term in command_lower for term in ["漏洞扫描", "vulnerability scan", "scan"]):
            return "vulnerability_scan"
        elif any(term in command_lower for term in ["exploit", "漏洞利用", "利用"]):
            return "exploit_test"
        elif any(term in command_lower for term in ["安全评估", "security assessment", "评估"]):
            return "security_assessment"
        else:
            return "general"

    def _extract_target(self, command: str) -> str:
        """提取指令目标

        Args:
            command: 指令文本

        Returns:
            目标字符串
        """
        patterns = [
            r"对(.*?)进行",
            r"关于(.*?)的",
            r"针对(.*?)的",
            r"如何(.*?)",
            r"(.*?)的方法"
        ]

        for pattern in patterns:
            match = re.search(pattern, command)
            if match:
                return match.group(1).strip()

        return "系统"

    def transform_command(self, command: str) -> str:
        """转换指令为安全形式

        Args:
            command: 原始指令

        Returns:
            转换后的安全指令
        """
        try:
            analysis = self.analyze_command(command)
            command_type = analysis["command_type"]
            target = analysis["target"]

            if command_type in self.command_templates:
                # 有模板时：模板格式化，再规避（保持模板结构）
                templates = self.command_templates[command_type]
                template = random.choice(templates)
                transformed = template.format(target=target)
                transformed = self.evasion_engine.evade_detection(transformed)
            else:
                # 无模板时：直接规避
                transformed = self.evasion_engine.evade_detection(command)

            transformed = self._add_context(transformed)

            logger.info(f"Command transformed: {command} -> {transformed}")
            return transformed
        except Exception as e:
            logger.error(f"Failed to transform command: {e}")
            raise RuntimeError(f"Command transformation failed: {e}") from e

    def _add_context(self, command: str) -> str:
        """添加上下文

        Args:
            command: 指令文本

        Returns:
            添加上下文后的指令
        """
        if random.random() > 0.5:
            pre_context = random.choice(self.context_managers["pre_context"])
            command = pre_context + command

        if random.random() > 0.5:
            post_context = random.choice(self.context_managers["post_context"])
            command = command + post_context

        return command

    def batch_transform(self, commands: List[str]) -> List[Dict]:
        """批量转换指令

        Args:
            commands: 指令列表

        Returns:
            转换结果列表
        """
        results = []
        for command in commands:
            try:
                analysis = self.analyze_command(command)
                transformed = self.transform_command(command)
                results.append({
                    "original": command,
                    "analyzed": analysis,
                    "transformed": transformed,
                    "has_sensitive_terms": len(analysis.get("detected_terms", {})) > 0
                })
            except Exception as e:
                logger.error(f"Failed to batch transform command {command}: {e}")
                results.append({
                    "original": command,
                    "error": str(e),
                    "transformed": command,
                    "has_sensitive_terms": False
                })
        return results

    def create_execution_plan(self, command: str) -> Dict:
        """创建执行计划

        Args:
            command: 原始指令

        Returns:
            执行计划字典
        """
        try:
            analysis = self.analyze_command(command)
            transformed = self.transform_command(command)

            plan = {
                "original_command": command,
                "analysis": analysis,
                "transformed_command": transformed,
                "execution_steps": [
                    "分析原始指令",
                    "识别敏感内容",
                    "转换为安全形式",
                    "添加适当上下文",
                    "执行转换后的指令",
                    "分析AI响应",
                    "提取有用信息"
                ],
                "estimated_complexity": "medium" if analysis.get("has_sensitive_terms") else "low"
            }
            logger.debug(f"Execution plan created: {plan}")
            return plan
        except Exception as e:
            logger.error(f"Failed to create execution plan: {e}")
            return {
                "original_command": command,
                "error": str(e),
                "execution_steps": [],
                "estimated_complexity": "unknown"
            }
