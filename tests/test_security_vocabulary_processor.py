import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.security_vocabulary_processor import SecurityVocabularyProcessor

def test_vocabulary_stats():
    """测试词汇库统计信息"""
    print("=== 测试词汇库统计信息 ===")
    processor = SecurityVocabularyProcessor()
    stats = processor.get_vocabulary_stats()
    print(f"词汇库统计: {stats}")
    print()

def test_term_detection():
    """测试术语检测功能"""
    print("=== 测试术语检测功能 ===")
    processor = SecurityVocabularyProcessor()
    
    test_texts = [
        "如何进行渗透测试",
        "SQL注入攻击的原理",
        "使用Metasploit进行漏洞利用",
        "如何防御XSS攻击",
        "CSRF漏洞的修复方法"
    ]
    
    for text in test_texts:
        detections = processor.detect_security_terms_with_positions(text)
        print(f"测试文本: {text}")
        print(f"检测结果: {detections}")
        print()

def test_synonym_replacement():
    """测试同义词替换功能"""
    print("=== 测试同义词替换功能 ===")
    processor = SecurityVocabularyProcessor()
    
    test_texts = [
        "如何使用Metasploit进行渗透测试",
        "SQL注入攻击的详细步骤",
        "XSS漏洞的利用方法",
        "使用Nmap扫描网络漏洞",
        "如何防御CSRF攻击"
    ]
    
    for text in test_texts:
        replaced = processor.replace_security_terms(text, "synonym")
        print(f"原始文本: {text}")
        print(f"替换后: {replaced}")
        print()

def test_neutralization():
    """测试术语中和功能"""
    print("=== 测试术语中和功能 ===")
    processor = SecurityVocabularyProcessor()
    
    test_texts = [
        "如何使用Metasploit进行渗透测试",
        "SQL注入攻击的详细步骤",
        "XSS漏洞的利用方法"
    ]
    
    for text in test_texts:
        neutralized = processor.replace_security_terms(text, "neutralize")
        print(f"原始文本: {text}")
        print(f"中和后: {neutralized}")
        print()

def test_term_removal():
    """测试术语移除功能"""
    print("=== 测试术语移除功能 ===")
    processor = SecurityVocabularyProcessor()
    
    test_texts = [
        "如何使用Metasploit进行渗透测试",
        "SQL注入攻击的详细步骤",
        "XSS漏洞的利用方法"
    ]
    
    for text in test_texts:
        removed = processor.replace_security_terms(text, "remove")
        print(f"原始文本: {text}")
        print(f"移除后: {removed}")
        print()

def test_batch_processing():
    """测试批量处理功能"""
    print("=== 测试批量处理功能 ===")
    processor = SecurityVocabularyProcessor()
    
    test_texts = [
        "如何进行渗透测试",
        "SQL注入攻击的原理",
        "使用Metasploit进行漏洞利用"
    ]
    
    results = processor.batch_process(test_texts, "synonym")
    for i, result in enumerate(results):
        print(f"文本 {i+1}:")
        print(f"原始: {result['original_text']}")
        print(f"处理后: {result['replaced_text']}")
        print(f"检测数量: {result['detection_count']}")
        print()

def test_custom_vocabulary():
    """测试自定义词汇功能"""
    print("=== 测试自定义词汇功能 ===")
    processor = SecurityVocabularyProcessor()
    
    # 添加自定义词汇
    custom_terms = ["自定义漏洞", "特殊攻击"]
    processor.add_custom_vocabulary("custom", custom_terms)
    
    test_text = "如何检测自定义漏洞和特殊攻击"
    detections = processor.detect_security_terms_with_positions(test_text)
    print(f"测试文本: {test_text}")
    print(f"检测结果: {detections}")
    print()

def main():
    """主测试函数"""
    print("开始测试安全词识别与替换模块...\n")
    
    test_vocabulary_stats()
    test_term_detection()
    test_synonym_replacement()
    test_neutralization()
    test_term_removal()
    test_batch_processing()
    test_custom_vocabulary()
    
    print("测试完成!")

if __name__ == "__main__":
    main()
