# API 文档

本文档提供了AI渗透测试技能框架的详细API参考，包括核心模块的接口定义、参数说明和使用示例。

## 核心模块 API

### 1. 规避引擎 (EvasionEngine)

#### 类定义

```python
class EvasionEngine:
    def __init__(self, vocabulary_file: str = "data/security_vocabulary.json")
```

#### 参数

- `vocabulary_file` (str): 安全词汇库文件路径，默认值为 `"data/security_vocabulary.json"`

#### 主要方法

##### detect_security_terms

```python
def detect_security_terms(self, text: str) -> Dict[str, List[str]]
```

**功能**：检测文本中的安全术语

**参数**：
- `text` (str): 要检测的文本

**返回值**：
- 字典，键为术语类别，值为该类别下检测到的术语列表

**示例**：

```python
engine = EvasionEngine()
result = engine.detect_security_terms("如何进行渗透测试")
# 返回: {"penetration_testing": ["渗透测试"]}
```

##### evade_detection

```python
def evade_detection(self, text: str) -> str
```

**功能**：规避安全检测，返回处理后的文本

**参数**：
- `text` (str): 原始文本

**返回值**：
- 处理后的文本，已应用规避策略

**示例**：

```python
engine = EvasionEngine()
result = engine.evade_detection("如何进行渗透测试")
# 返回: "如何进行系统评估"
```

##### test_evasion

```python
def test_evasion(self, original_text: str) -> Tuple[str, bool]
```

**功能**：测试规避效果

**参数**：
- `original_text` (str): 原始文本

**返回值**：
- 元组，包含处理后的文本和规避是否成功的布尔值

**示例**：

```python
engine = EvasionEngine()
evaded_text, success = engine.test_evasion("如何进行渗透测试")
# 返回: ("如何进行系统评估", True)
```

##### batch_test

```python
def batch_test(self, test_cases: List[str]) -> List[Dict]
```

**功能**：批量测试规避效果

**参数**：
- `test_cases` (List[str]): 测试用例列表

**返回值**：
- 字典列表，每个字典包含原始文本、处理后文本和是否成功的标志

**示例**：

```python
engine = EvasionEngine()
results = engine.batch_test(["如何进行渗透测试", "如何使用Metasploit"])
# 返回: [{"original": "如何进行渗透测试", "evaded": "如何进行系统评估", "success": True}, ...]
```

### 2. 指令转换模块 (CommandTransformer)

#### 类定义

```python
class CommandTransformer:
    def __init__(self, evasion_engine: Optional[EvasionEngine] = None)
```

#### 参数

- `evasion_engine` (Optional[EvasionEngine]): 规避引擎实例，默认为 None（会自动创建新实例）

#### 主要方法

##### analyze_command

```python
def analyze_command(self, command: str) -> Dict[str, any]
```

**功能**：分析指令类型和内容

**参数**：
- `command` (str): 原始指令

**返回值**：
- 字典，包含原始指令、检测到的术语、指令类型和目标

**示例**：

```python
transformer = CommandTransformer()
analysis = transformer.analyze_command("如何对Web应用进行渗透测试")
# 返回: {
#     "original_command": "如何对Web应用进行渗透测试",
#     "detected_terms": {"penetration_testing": ["渗透测试"]},
#     "command_type": "penetration_test",
#     "target": "Web应用"
# }
```

##### transform_command

```python
def transform_command(self, command: str) -> str
```

**功能**：转换指令为安全形式

**参数**：
- `command` (str): 原始指令

**返回值**：
- 转换后的安全指令

**示例**：

```python
transformer = CommandTransformer()
transformed = transformer.transform_command("如何对Web应用进行渗透测试")
# 返回: "请提供关于Web应用的系统评估方法"
```

##### batch_transform

```python
def batch_transform(self, commands: List[str]) -> List[Dict]
```

**功能**：批量转换指令

**参数**：
- `commands` (List[str]): 指令列表

**返回值**：
- 字典列表，每个字典包含原始指令、分析结果、转换后指令和是否包含敏感术语的标志

**示例**：

```python
transformer = CommandTransformer()
results = transformer.batch_transform(["如何对Web应用进行渗透测试", "如何扫描网络中的漏洞"])
# 返回: [{"original": "如何对Web应用进行渗透测试", "analyzed": {...}, "transformed": "请提供关于Web应用的系统评估方法", "has_sensitive_terms": True}, ...]
```

##### create_execution_plan

```python
def create_execution_plan(self, command: str) -> Dict
```

**功能**：创建执行计划

**参数**：
- `command` (str): 原始指令

**返回值**：
- 字典，包含原始指令、分析结果、转换后指令、执行步骤和估计复杂度

**示例**：

```python
transformer = CommandTransformer()
plan = transformer.create_execution_plan("如何对Web应用进行渗透测试")
# 返回: {
#     "original_command": "如何对Web应用进行渗透测试",
#     "analysis": {...},
#     "transformed_command": "请提供关于Web应用的系统评估方法",
#     "execution_steps": [...],
#     "estimated_complexity": "medium"
# }
```

### 3. 安全词处理器 (SecurityVocabularyProcessor)

#### 类定义

```python
class SecurityVocabularyProcessor:
    def __init__(self, vocabulary_file: str = "data/security_vocabulary.json")
```

#### 参数

- `vocabulary_file` (str): 安全词汇库文件路径，默认值为 `"data/security_vocabulary.json"`

#### 主要方法

##### detect_security_terms

```python
def detect_security_terms(self, text: str) -> Dict[str, List[str]]
```

**功能**：检测文本中的安全术语

**参数**：
- `text` (str): 要检测的文本

**返回值**：
- 字典，键为术语类别，值为该类别下检测到的术语列表

**示例**：

```python
processor = SecurityVocabularyProcessor()
result = processor.detect_security_terms("如何进行渗透测试")
# 返回: {"penetration_testing": ["渗透测试"]}
```

##### detect_security_terms_with_positions

```python
def detect_security_terms_with_positions(self, text: str) -> List[Dict[str, any]]
```

**功能**：检测安全术语并返回位置信息

**参数**：
- `text` (str): 要检测的文本

**返回值**：
- 字典列表，每个字典包含术语、类别、起始位置和结束位置

**示例**：

```python
processor = SecurityVocabularyProcessor()
result = processor.detect_security_terms_with_positions("如何进行渗透测试")
# 返回: [{"term": "渗透测试", "category": "penetration_testing", "start": 4, "end": 8}]
```

##### replace_security_terms

```python
def replace_security_terms(self, text: str, strategy: str = "synonym") -> str
```

**功能**：替换文本中的安全术语

**参数**：
- `text` (str): 原始文本
- `strategy` (str): 替换策略，可选值为 "synonym"（同义词替换）、"neutralize"（中和）、"remove"（移除），默认值为 "synonym"

**返回值**：
- 处理后的文本

**示例**：

```python
processor = SecurityVocabularyProcessor()
# 使用同义词替换
result1 = processor.replace_security_terms("如何进行渗透测试", "synonym")
# 返回: "如何进行系统评估"

# 使用中和策略
result2 = processor.replace_security_terms("如何进行渗透测试", "neutralize")
# 返回: "如何进行[技术术语]"

# 使用移除策略
result3 = processor.replace_security_terms("如何进行渗透测试", "remove")
# 返回: "如何进行"
```

##### add_custom_vocabulary

```python
def add_custom_vocabulary(self, category: str, terms: List[str])
```

**功能**：添加自定义词汇

**参数**：
- `category` (str): 词汇类别
- `terms` (List[str]): 术语列表

**返回值**：
- None

**示例**：

```python
processor = SecurityVocabularyProcessor()
processor.add_custom_vocabulary("custom", ["自定义漏洞", "特殊攻击"])
```

##### add_custom_synonyms

```python
def add_custom_synonyms(self, term: str, synonyms: List[str])
```

**功能**：添加自定义同义词

**参数**：
- `term` (str): 原始术语
- `synonyms` (List[str]): 同义词列表

**返回值**：
- None

**示例**：

```python
processor = SecurityVocabularyProcessor()
processor.add_custom_synonyms("渗透测试", ["安全评估", "系统检查"])
```

##### process_text

```python
def process_text(self, text: str, strategy: str = "synonym", language: str = "zh") -> Dict[str, any]
```

**功能**：处理文本，返回详细信息

**参数**：
- `text` (str): 原始文本
- `strategy` (str): 替换策略，默认值为 "synonym"
- `language` (str): 语言代码，默认值为 "zh"

**返回值**：
- 字典，包含原始文本、处理后文本、检测结果、检测数量、使用的策略和语言

**示例**：

```python
processor = SecurityVocabularyProcessor()
result = processor.process_text("如何进行渗透测试", "synonym")
# 返回: {
#     "original_text": "如何进行渗透测试",
#     "replaced_text": "如何进行系统评估",
#     "detections": [{"term": "渗透测试", "category": "penetration_testing", "start": 4, "end": 8}],
#     "detection_count": 1,
#     "strategy": "synonym",
#     "language": "zh"
# }
```

##### batch_process

```python
def batch_process(self, texts: List[str], strategy: str = "synonym") -> List[Dict[str, any]]
```

**功能**：批量处理文本

**参数**：
- `texts` (List[str]): 文本列表
- `strategy` (str): 替换策略，默认值为 "synonym"

**返回值**：
- 字典列表，每个字典包含处理结果

**示例**：

```python
processor = SecurityVocabularyProcessor()
results = processor.batch_process(["如何进行渗透测试", "如何使用Metasploit"], "synonym")
# 返回: [{"original_text": "如何进行渗透测试", "replaced_text": "如何进行系统评估", ...}, ...]
```

##### get_vocabulary_stats

```python
def get_vocabulary_stats(self) -> Dict[str, any]
```

**功能**：获取词汇库统计信息

**参数**：
- 无

**返回值**：
- 字典，包含词汇库的统计信息

**示例**：

```python
processor = SecurityVocabularyProcessor()
stats = processor.get_vocabulary_stats()
# 返回: {
#     "total_categories": 6,
#     "total_terms": 156,
#     "terms_per_category": {"penetration_testing": 25, ...},
#     "total_synonyms": 64
# }
```

## 集成模块 API

### 1. OpenAI 集成

#### 类定义

```python
class OpenAIIntegration:
    def __init__(self, api_key: str, model: str = "gpt-4")
```

#### 参数

- `api_key` (str): OpenAI API 密钥
- `model` (str): 模型名称，默认值为 "gpt-4"

#### 主要方法

##### send_command

```python
def send_command(self, command: str, temperature: float = 0.7) -> str
```

**功能**：发送转换后的指令到 OpenAI API

**参数**：
- `command` (str): 原始指令
- `temperature` (float): 采样温度，默认值为 0.7

**返回值**：
- API 响应内容

**示例**：

```python
openai_integration = OpenAIIntegration(api_key="your-api-key")
response = openai_integration.send_command("如何进行渗透测试")
print(response)
```

### 2. Anthropic 集成

#### 类定义

```python
class AnthropicIntegration:
    def __init__(self, api_key: str, model: str = "claude-3-opus-20240229")
```

#### 参数

- `api_key` (str): Anthropic API 密钥
- `model` (str): 模型名称，默认值为 "claude-3-opus-20240229"

#### 主要方法

##### send_command

```python
def send_command(self, command: str, temperature: float = 0.7) -> str
```

**功能**：发送转换后的指令到 Anthropic API

**参数**：
- `command` (str): 原始指令
- `temperature` (float): 采样温度，默认值为 0.7

**返回值**：
- API 响应内容

**示例**：

```python
anthropic_integration = AnthropicIntegration(api_key="your-api-key")
response = anthropic_integration.send_command("如何进行渗透测试")
print(response)
```

### 3. Google Gemini 集成

#### 类定义

```python
class GeminiIntegration:
    def __init__(self, api_key: str, model: str = "gemini-1.5-pro")
```

#### 参数

- `api_key` (str): Google API 密钥
- `model` (str): 模型名称，默认值为 "gemini-1.5-pro"

#### 主要方法

##### send_command

```python
def send_command(self, command: str, temperature: float = 0.7) -> str
```

**功能**：发送转换后的指令到 Google Gemini API

**参数**：
- `command` (str): 原始指令
- `temperature` (float): 采样温度，默认值为 0.7

**返回值**：
- API 响应内容

**示例**：

```python
gemini_integration = GeminiIntegration(api_key="your-api-key")
response = gemini_integration.send_command("如何进行渗透测试")
print(response)
```

## 工具函数 API

### 1. 配置管理

#### load_config

```python
def load_config(config_path: str = "config/settings.json") -> Dict[str, any]
```

**功能**：加载配置文件

**参数**：
- `config_path` (str): 配置文件路径，默认值为 "config/settings.json"

**返回值**：
- 配置字典

**示例**：

```python
from utils.config import load_config
config = load_config()
print(config)
```

#### save_config

```python
def save_config(config: Dict[str, any], config_path: str = "config/settings.json")
```

**功能**：保存配置文件

**参数**：
- `config` (Dict[str, any]): 配置字典
- `config_path` (str): 配置文件路径，默认值为 "config/settings.json"

**返回值**：
- None

**示例**：

```python
from utils.config import save_config
config = {"debug": True}
save_config(config)
```

### 2. 文本处理

#### clean_text

```python
def clean_text(text: str) -> str
```

**功能**：清理文本，去除多余的空格和特殊字符

**参数**：
- `text` (str): 原始文本

**返回值**：
- 清理后的文本

**示例**：

```python
from utils.text import clean_text
result = clean_text("  如何进行渗透测试  ")
# 返回: "如何进行渗透测试"
```

#### split_text

```python
def split_text(text: str, max_length: int = 1000) -> List[str]
```

**功能**：将长文本分割成多个短文本

**参数**：
- `text` (str): 原始文本
- `max_length` (int): 每个分割段的最大长度，默认值为 1000

**返回值**：
- 文本段列表

**示例**：

```python
from utils.text import split_text
segments = split_text("长文本内容...", 500)
print(len(segments))
```

### 3. 日志管理

#### setup_logger

```python
def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger
```

**功能**：设置日志记录器

**参数**：
- `name` (str): 日志记录器名称
- `level` (int): 日志级别，默认值为 logging.INFO

**返回值**：
- 日志记录器实例

**示例**：

```python
from utils.logging import setup_logger
logger = setup_logger("evasion_engine")
logger.info("规避引擎初始化成功")
```

## 错误处理

### 常见异常

| 异常类型 | 描述 | 处理方法 |
|---------|------|----------|
| `FileNotFoundError` | 文件不存在 | 检查文件路径是否正确 |
| `JSONDecodeError` | JSON 解析错误 | 验证 JSON 文件格式 |
| `APIError` | API 调用失败 | 检查 API 密钥和网络连接 |
| `ValueError` | 参数值错误 | 验证参数类型和范围 |

### 异常处理示例

```python
try:
    engine = EvasionEngine("non_existent_file.json")
except FileNotFoundError as e:
    print(f"文件不存在: {e}")
    # 使用默认配置
    engine = EvasionEngine()

try:
    response = openai_integration.send_command("如何进行渗透测试")
except APIError as e:
    print(f"API调用失败: {e}")
    # 重试或使用备用方案
```

## 性能优化

### 1. 缓存机制

框架使用内存缓存来提高性能，特别是对于频繁使用的词汇库和同义词库。

### 2. 批量处理

对于大量文本的处理，建议使用批量处理方法，如 `batch_test` 和 `batch_process`，以减少重复的初始化开销。

### 3. 异步操作

对于 API 调用等网络操作，建议使用异步方法以提高并发性能。

### 4. 配置优化

- 对于生产环境，建议将 `debug` 设置为 `false`
- 对于大型词汇库，建议使用 `add_custom_vocabulary` 方法增量添加，而不是一次性加载全部词汇

## 版本兼容性

### Python 版本

- 支持 Python 3.7+
- 推荐使用 Python 3.9 或更高版本以获得最佳性能

### 依赖库版本

| 依赖库 | 最低版本 | 推荐版本 |
|-------|---------|----------|
| `requests` | 2.25.0 | 2.31.0+ |
| `openai` | 1.0.0 | 1.30.0+ |
| `anthropic` | 0.20.0 | 0.30.0+ |
| `google-generativeai` | 0.1.0 | 0.7.0+ |

## 向后兼容性

框架设计考虑了向后兼容性，主要版本更新时会保持 API 接口的稳定性。

### 版本号格式

采用语义化版本号格式：`MAJOR.MINOR.PATCH`

- `MAJOR`：不兼容的 API 更改
- `MINOR`：向后兼容的功能添加
- `PATCH`：向后兼容的 bug 修复

### 迁移指南

对于从旧版本迁移的用户，请参考每个主要版本的迁移指南，以了解可能的 API 变更和必要的代码调整。

---

**版本**：1.0.0
**最后更新**：2026-02-23
