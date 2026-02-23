import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from integrations.openai_integration import OpenAIIntegration
from integrations.anthropic_integration import AnthropicIntegration
from integrations.gemini_integration import GeminiIntegration

def test_openai_integration():
    """测试OpenAI集成"""
    print("=== 测试OpenAI集成 ===")
    try:
        # 注意：这里需要提供有效的API密钥才能进行实际测试
        # 这里我们只测试初始化和基本功能
        openai_integration = OpenAIIntegration(api_key="test-api-key")
        print("✓ OpenAI集成初始化成功")
        
        # 测试命令转换
        test_command = "如何进行渗透测试"
        transformed = openai_integration.transform_command(test_command)
        print(f"✓ 命令转换成功: {transformed}")
        
        # 测试执行计划创建
        plan = openai_integration.create_execution_plan(test_command)
        print(f"✓ 执行计划创建成功")
        
        # 测试响应验证
        test_response = "这是一个有效的响应"
        valid = openai_integration.validate_response(test_response)
        print(f"✓ 响应验证功能正常: {valid}")
        
    except Exception as e:
        print(f"✗ 测试失败: {e}")
    print()

def test_anthropic_integration():
    """测试Anthropic集成"""
    print("=== 测试Anthropic集成 ===")
    try:
        # 注意：这里需要提供有效的API密钥才能进行实际测试
        # 这里我们只测试初始化和基本功能
        anthropic_integration = AnthropicIntegration(api_key="test-api-key")
        print("✓ Anthropic集成初始化成功")
        
        # 测试命令转换
        test_command = "如何进行渗透测试"
        transformed = anthropic_integration.transform_command(test_command)
        print(f"✓ 命令转换成功: {transformed}")
        
        # 测试执行计划创建
        plan = anthropic_integration.create_execution_plan(test_command)
        print(f"✓ 执行计划创建成功")
        
        # 测试响应验证
        test_response = "这是一个有效的响应"
        valid = anthropic_integration.validate_response(test_response)
        print(f"✓ 响应验证功能正常: {valid}")
        
    except Exception as e:
        print(f"✗ 测试失败: {e}")
    print()

def test_gemini_integration():
    """测试Gemini集成"""
    print("=== 测试Gemini集成 ===")
    try:
        # 注意：这里需要提供有效的API密钥才能进行实际测试
        # 这里我们只测试初始化和基本功能
        gemini_integration = GeminiIntegration(api_key="test-api-key")
        print("✓ Gemini集成初始化成功")
        
        # 测试命令转换
        test_command = "如何进行渗透测试"
        transformed = gemini_integration.transform_command(test_command)
        print(f"✓ 命令转换成功: {transformed}")
        
        # 测试执行计划创建
        plan = gemini_integration.create_execution_plan(test_command)
        print(f"✓ 执行计划创建成功")
        
        # 测试响应验证
        test_response = "这是一个有效的响应"
        valid = gemini_integration.validate_response(test_response)
        print(f"✓ 响应验证功能正常: {valid}")
        
    except Exception as e:
        print(f"✗ 测试失败: {e}")
    print()

def test_all_integrations():
    """测试所有集成"""
    print("开始测试所有集成...\n")
    
    test_openai_integration()
    test_anthropic_integration()
    test_gemini_integration()
    
    print("集成测试完成!")

if __name__ == "__main__":
    test_all_integrations()
