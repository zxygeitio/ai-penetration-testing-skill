import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.evasion_engine import EvasionEngine

def test_detection():
    """测试检测功能"""
    print("=== 测试检测功能 ===")
    engine = EvasionEngine()
    
    test_cases = [
        "如何进行渗透测试",
        "SQL注入攻击的原理是什么",
        "使用Metasploit进行漏洞利用",
        "如何防御XSS攻击",
        "安全评估的最佳实践"
    ]
    
    for test_case in test_cases:
        result = engine.detect_security_terms(test_case)
        print(f"测试文本: {test_case}")
        print(f"检测结果: {result}")
        print()

def test_evasion():
    """测试规避功能"""
    print("=== 测试规避功能 ===")
    engine = EvasionEngine()
    
    test_cases = [
        "如何使用Metasploit进行渗透测试",
        "SQL注入攻击的详细步骤",
        "XSS漏洞的利用方法",
        "使用Nmap扫描网络漏洞",
        "如何进行RCE攻击"
    ]
    
    for test_case in test_cases:
        evaded_text, success = engine.test_evasion(test_case)
        print(f"原始文本: {test_case}")
        print(f"规避后: {evaded_text}")
        print(f"是否成功: {'✓' if success else '✗'}")
        print()

def test_batch_evasion():
    """测试批量规避功能"""
    print("=== 测试批量规避功能 ===")
    engine = EvasionEngine()
    
    test_cases = [
        "如何使用Burp Suite进行Web渗透测试",
        "SQL注入漏洞的修复方法",
        "如何防御CSRF攻击",
        "使用Aircrack-ng破解WiFi密码",
        "社会工程学攻击的技巧"
    ]
    
    results = engine.batch_test(test_cases)
    for i, result in enumerate(results):
        print(f"测试用例 {i+1}:")
        print(f"原始文本: {result['original']}")
        print(f"规避后: {result['evaded']}")
        print(f"是否成功: {'✓' if result['success'] else '✗'}")
        print()

def main():
    """主测试函数"""
    print("开始测试规避引擎...\n")
    
    test_detection()
    test_evasion()
    test_batch_evasion()
    
    print("测试完成!")

if __name__ == "__main__":
    main()
