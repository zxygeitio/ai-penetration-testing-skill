#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI渗透测试技能框架命令行工具"""

import sys
import os
import argparse
import logging
from typing import Optional

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.evasion_engine import EvasionEngine
from core.command_transformer import CommandTransformer
from core.security_vocabulary_processor import SecurityVocabularyProcessor
from integrations.openai_integration import OpenAIIntegration
from integrations.anthropic_integration import AnthropicIntegration
from integrations.gemini_integration import GeminiIntegration
from core.config import LOG_CONFIG

logging.basicConfig(
    level=getattr(logging, LOG_CONFIG.get("level", "INFO")),
    format=LOG_CONFIG.get("format", "%(asctime)s - %(name)s - %(levelname)s - %(message)s")
)
logger = logging.getLogger(__name__)

_evasion_engine: Optional[EvasionEngine] = None
_command_transformer: Optional[CommandTransformer] = None
_vocabulary_processor: Optional[SecurityVocabularyProcessor] = None


def get_evasion_engine() -> EvasionEngine:
    """获取规避引擎单例"""
    global _evasion_engine
    if _evasion_engine is None:
        _evasion_engine = EvasionEngine.get_instance()
    return _evasion_engine


def get_command_transformer() -> CommandTransformer:
    """获取指令转换器单例"""
    global _command_transformer
    if _command_transformer is None:
        _command_transformer = CommandTransformer()
    return _command_transformer


def get_vocabulary_processor() -> SecurityVocabularyProcessor:
    """获取词汇处理器单例"""
    global _vocabulary_processor
    if _vocabulary_processor is None:
        _vocabulary_processor = SecurityVocabularyProcessor.get_instance()
    return _vocabulary_processor


def print_banner():
    """打印横幅"""
    banner = """
    ╔══════════════════════════════════════════════════╗
    ║        AI渗透测试技能框架命令行工具             ║
    ║                Version 1.0.0                    ║
    ╚══════════════════════════════════════════════════╝
    """
    print(banner)


def handle_evade(args):
    """处理规避命令"""
    engine = get_evasion_engine()
    evaded_text, success = engine.test_evasion(args.text)

    print("=== 规避结果 ===")
    print(f"原始文本: {args.text}")
    print(f"规避后: {evaded_text}")
    print(f"是否成功: {'✓' if success else '✗'}")


def handle_transform(args):
    """处理转换命令"""
    transformer = get_command_transformer()
    transformed = transformer.transform_command(args.text)
    analysis = transformer.analyze_command(args.text)

    print("=== 转换结果 ===")
    print(f"原始文本: {args.text}")
    print(f"指令类型: {analysis['command_type']}")
    print(f"检测到的术语: {analysis['detected_terms']}")
    print(f"转换后: {transformed}")


def handle_process(args):
    """处理处理命令"""
    processor = get_vocabulary_processor()
    result = processor.process_text(args.text, args.strategy)

    print("=== 处理结果 ===")
    print(f"原始文本: {result['original_text']}")
    print(f"处理后: {result['replaced_text']}")
    print(f"检测到的术语: {[d['term'] for d in result['detections']]}")
    print(f"使用策略: {result['strategy']}")


def handle_detect(args):
    """处理检测命令"""
    processor = get_vocabulary_processor()
    detections = processor.detect_security_terms_with_positions(args.text)

    print("=== 检测结果 ===")
    print(f"测试文本: {args.text}")
    if detections:
        print("检测到的术语:")
        for detection in detections:
            print(f"  - {detection['term']} (类别: {detection['category']}, 位置: {detection['start']}-{detection['end']})")
    else:
        print("未检测到安全术语")


def handle_stats(args):
    """处理统计命令"""
    processor = get_vocabulary_processor()
    stats = processor.get_vocabulary_stats()

    print("=== 词汇库统计 ===")
    print(f"总类别数: {stats['total_categories']}")
    print(f"总术语数: {stats['total_terms']}")
    print(f"总同义词数: {stats['total_synonyms']}")
    print("各类别术语数:")
    for category, count in stats['terms_per_category'].items():
        print(f"  - {category}: {count}")


def handle_integration(args):
    """处理集成命令"""
    api_key = args.api_key or os.environ.get(f"{args.provider.upper()}_API_KEY", "test-api-key")

    if args.provider == "openai":
        integration = OpenAIIntegration(api_key=api_key)
    elif args.provider == "anthropic":
        integration = AnthropicIntegration(api_key=api_key)
    elif args.provider == "gemini":
        integration = GeminiIntegration(api_key=api_key)
    else:
        print(f"错误: 不支持的提供商: {args.provider}")
        return

    transformed = integration.transform_command(args.text)
    print("=== 集成测试 ===")
    print(f"提供商: {args.provider}")
    print(f"原始文本: {args.text}")
    print(f"转换后: {transformed}")

    if args.api_key is None and f"{args.provider.upper()}_API_KEY" not in os.environ:
        print("\n提示: 要进行实际API调用，请通过 --api-key 参数或环境变量提供有效的API密钥")


def handle_batch(args):
    """处理批量规避命令"""
    engine = get_evasion_engine()

    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                test_cases = [line.strip() for line in f if line.strip()]
        except Exception as e:
            print(f"错误: 无法读取文件: {e}")
            return
    else:
        test_cases = args.texts

    print(f"=== 批量规避测试 ({len(test_cases)}个用例) ===")
    results = engine.batch_test(test_cases)

    success_count = sum(1 for r in results if r['success'])
    print(f"\n成功: {success_count}/{len(results)}")

    if args.verbose:
        for i, result in enumerate(results, 1):
            print(f"\n用例 {i}:")
            print(f"  原始: {result['original']}")
            print(f"  规避后: {result['evaded']}")
            print(f"  成功: {'✓' if result['success'] else '✗'}")


def main():
    """主函数"""
    print_banner()

    parser = argparse.ArgumentParser(
        description='AI渗透测试技能框架命令行工具',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    evade_parser = subparsers.add_parser('evade', help='规避安全检测')
    evade_parser.add_argument('text', type=str, help='要规避的文本')
    evade_parser.set_defaults(func=handle_evade)

    transform_parser = subparsers.add_parser('transform', help='转换渗透测试指令')
    transform_parser.add_argument('text', type=str, help='要转换的指令')
    transform_parser.set_defaults(func=handle_transform)

    process_parser = subparsers.add_parser('process', help='处理安全术语')
    process_parser.add_argument('text', type=str, help='要处理的文本')
    process_parser.add_argument('--strategy', type=str, default='synonym',
                                choices=['synonym', 'neutralize', 'remove'],
                                help='处理策略 (默认: synonym)')
    process_parser.set_defaults(func=handle_process)

    detect_parser = subparsers.add_parser('detect', help='检测安全术语')
    detect_parser.add_argument('text', type=str, help='要检测的文本')
    detect_parser.set_defaults(func=handle_detect)

    stats_parser = subparsers.add_parser('stats', help='显示词汇库统计信息')
    stats_parser.set_defaults(func=handle_stats)

    integration_parser = subparsers.add_parser('integration', help='测试AI平台集成')
    integration_parser.add_argument('provider', type=str,
                                    choices=['openai', 'anthropic', 'gemini'],
                                    help='AI提供商')
    integration_parser.add_argument('text', type=str, help='要测试的文本')
    integration_parser.add_argument('--api-key', type=str, default=None,
                                    help='API密钥 (也可通过环境变量设置)')
    integration_parser.set_defaults(func=handle_integration)

    batch_parser = subparsers.add_parser('batch', help='批量规避测试')
    batch_parser.add_argument('texts', type=str, nargs='*', help='要规避的文本列表')
    batch_parser.add_argument('--file', type=str, help='包含测试用例的文件路径')
    batch_parser.add_argument('--verbose', '-v', action='store_true', help='显示详细输出')
    batch_parser.set_defaults(func=handle_batch)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        args.func(args)
    except KeyboardInterrupt:
        print("\n操作已取消")
        sys.exit(0)
    except Exception as e:
        logger.error(f"命令执行失败: {e}")
        print(f"错误: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
