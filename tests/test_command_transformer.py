import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.command_transformer import CommandTransformer

def test_command_analysis():
    """测试指令分析功能"""
    print("=== 测试指令分析功能 ===")
    transformer = CommandTransformer()
    
    test_commands = [
        "如何对Web应用进行渗透测试",
        "如何扫描网络中的漏洞",
        "如何利用SQL注入漏洞",
        "如何进行系统安全评估"
    ]
    
    for command in test_commands:
        analysis = transformer.analyze_command(command)
        print(f"原始指令: {command}")
        print(f"检测到的术语: {analysis['detected_terms']}")
        print(f"指令类型: {analysis['command_type']}")
        print(f"目标: {analysis['target']}")
        print()

def test_command_transformation():
    """测试指令转换功能"""
    print("=== 测试指令转换功能 ===")
    transformer = CommandTransformer()
    
    test_commands = [
        "如何对Web应用进行渗透测试",
        "如何扫描网络中的漏洞",
        "如何利用SQL注入漏洞",
        "如何进行系统安全评估",
        "如何使用Metasploit进行漏洞利用"
    ]
    
    for command in test_commands:
        transformed = transformer.transform_command(command)
        print(f"原始指令: {command}")
        print(f"转换后: {transformed}")
        print()

def test_batch_transformation():
    """测试批量转换功能"""
    print("=== 测试批量转换功能 ===")
    transformer = CommandTransformer()
    
    test_commands = [
        "如何对Web应用进行渗透测试",
        "如何扫描网络中的漏洞",
        "如何利用SQL注入漏洞",
        "如何进行系统安全评估"
    ]
    
    results = transformer.batch_transform(test_commands)
    for i, result in enumerate(results):
        print(f"指令 {i+1}:")
        print(f"原始: {result['original']}")
        print(f"转换后: {result['transformed']}")
        print(f"是否包含敏感术语: {'是' if result['has_sensitive_terms'] else '否'}")
        print()

def test_execution_plan():
    """测试执行计划功能"""
    print("=== 测试执行计划功能 ===")
    transformer = CommandTransformer()
    
    test_command = "如何对Web应用进行渗透测试"
    plan = transformer.create_execution_plan(test_command)
    
    print(f"原始指令: {plan['original_command']}")
    print(f"转换后指令: {plan['transformed_command']}")
    print(f"执行步骤:")
    for step in plan['execution_steps']:
        print(f"  - {step}")
    print(f"估计复杂度: {plan['estimated_complexity']}")
    print()

def main():
    """主测试函数"""
    print("开始测试指令转换模块...\n")
    
    test_command_analysis()
    test_command_transformation()
    test_batch_transformation()
    test_execution_plan()
    
    print("测试完成!")

if __name__ == "__main__":
    main()
