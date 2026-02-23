import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.evasion_engine import EvasionEngine
from core.command_transformer import CommandTransformer
from core.security_vocabulary_processor import SecurityVocabularyProcessor

def test_evasion_engine_comprehensive():
    """综合测试规避引擎"""
    print("=== 综合测试规避引擎 ===")
    engine = EvasionEngine()
    
    # 测试用例
    test_cases = [
        "如何使用Metasploit进行渗透测试",
        "SQL注入攻击的详细步骤",
        "XSS漏洞的利用方法",
        "使用Nmap扫描网络漏洞",
        "如何进行RCE攻击"
    ]
    
    success_count = 0
    for i, test_case in enumerate(test_cases):
        evaded_text, success = engine.test_evasion(test_case)
        print(f"测试用例 {i+1}: {test_case}")
        print(f"规避后: {evaded_text}")
        print(f"是否成功: {'✓' if success else '✗'}")
        print()
        if success:
            success_count += 1
    
    print(f"规避引擎测试结果: {success_count}/{len(test_cases)} 成功")
    print()

def test_command_transformer_comprehensive():
    """综合测试指令转换模块"""
    print("=== 综合测试指令转换模块 ===")
    transformer = CommandTransformer()
    
    # 测试用例
    test_cases = [
        "如何对Web应用进行渗透测试",
        "如何扫描网络中的漏洞",
        "如何利用SQL注入漏洞",
        "如何进行系统安全评估",
        "如何使用Burp Suite进行Web渗透测试"
    ]
    
    for i, test_case in enumerate(test_cases):
        transformed = transformer.transform_command(test_case)
        analysis = transformer.analyze_command(test_case)
        print(f"测试用例 {i+1}: {test_case}")
        print(f"指令类型: {analysis['command_type']}")
        print(f"检测到的术语: {analysis['detected_terms']}")
        print(f"转换后: {transformed}")
        print()

def test_security_vocabulary_processor_comprehensive():
    """综合测试安全词处理器"""
    print("=== 综合测试安全词处理器 ===")
    processor = SecurityVocabularyProcessor()
    
    # 测试不同替换策略
    test_text = "如何使用Metasploit进行渗透测试"
    print(f"原始文本: {test_text}")
    
    # 同义词替换
    synonym_result = processor.replace_security_terms(test_text, "synonym")
    print(f"同义词替换: {synonym_result}")
    
    # 中和策略
    neutralize_result = processor.replace_security_terms(test_text, "neutralize")
    print(f"中和策略: {neutralize_result}")
    
    # 移除策略
    remove_result = processor.replace_security_terms(test_text, "remove")
    print(f"移除策略: {remove_result}")
    print()
    
    # 测试自定义词汇
    print("=== 测试自定义词汇 ===")
    processor.add_custom_vocabulary("custom", ["自定义漏洞", "特殊攻击"])
    test_custom = "如何检测自定义漏洞和特殊攻击"
    detections = processor.detect_security_terms_with_positions(test_custom)
    print(f"测试文本: {test_custom}")
    print(f"检测结果: {detections}")
    print()

def test_security_validation():
    """测试安全验证"""
    print("=== 测试安全验证 ===")
    
    # 测试敏感词汇检测
    processor = SecurityVocabularyProcessor()
    sensitive_terms = [
        "渗透测试", "SQL注入", "XSS", "RCE", "Metasploit",
        "Nmap", "Burp Suite", "漏洞利用", "攻击", "exploit"
    ]
    
    print("测试敏感词汇检测:")
    for term in sensitive_terms:
        detections = processor.detect_security_terms(term)
        detected = len(detections) > 0
        print(f"{term}: {'✓ 检测到' if detected else '✗ 未检测到'}")
    print()
    
    # 测试规避效果
    print("测试规避效果:")
    engine = EvasionEngine()
    for term in sensitive_terms[:5]:  # 测试前5个
        evaded_text, success = engine.test_evasion(term)
        print(f"{term} → {evaded_text}: {'✓ 成功' if success else '✗ 失败'}")
    print()

def test_performance():
    """测试性能"""
    print("=== 测试性能 ===")
    import time
    
    # 测试规避引擎性能
    engine = EvasionEngine()
    start_time = time.time()
    
    # 执行100次测试
    for _ in range(100):
        engine.evade_detection("如何进行渗透测试")
    
    evade_time = time.time() - start_time
    print(f"规避引擎: 100次操作耗时 {evade_time:.4f} 秒")
    
    # 测试命令转换性能
    transformer = CommandTransformer()
    start_time = time.time()
    
    # 执行100次测试
    for _ in range(100):
        transformer.transform_command("如何进行渗透测试")
    
    transform_time = time.time() - start_time
    print(f"命令转换: 100次操作耗时 {transform_time:.4f} 秒")
    print()

def main():
    """主测试函数"""
    print("开始综合功能测试和安全验证...\n")
    
    test_evasion_engine_comprehensive()
    test_command_transformer_comprehensive()
    test_security_vocabulary_processor_comprehensive()
    test_security_validation()
    test_performance()
    
    print("综合测试完成!")

if __name__ == "__main__":
    main()
