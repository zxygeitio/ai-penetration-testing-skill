# 更新日志

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-02-23

### Added
- 初始版本发布
- 核心模块
  - `EvasionEngine`: 安全词限制检测与规避引擎
  - `CommandTransformer`: 智能指令转换模块
  - `SecurityVocabularyProcessor`: 安全词识别与替换处理器
- AI平台集成
  - OpenAI (GPT) 集成
  - Anthropic (Claude) 集成
  - Google Gemini 集成
- 命令行工具
  - `evade`: 规避安全检测
  - `transform`: 转换渗透测试指令
  - `detect`: 检测安全术语
  - `process`: 处理安全术语
  - `stats`: 显示词汇库统计
  - `batch`: 批量规避测试
  - `integration`: 测试AI平台集成
- 配置文件系统
  - JSON格式配置文件
  - 环境变量支持
  - 配置管理模块
- 文档
  - 完整README文档
  - API接口文档
  - 贡献指南

### Features
- 安全词检测：支持6大类、150+安全术语检测
- 同义词替换：79个安全术语的同义词映射
- 指令转换：4种指令类型模板
- 上下文管理：预置和后置上下文模板
- 响应验证：12种拒绝回复短语检测
- 缓存机制：词汇库和正则表达式缓存
- 日志系统：完整的日志记录
- 单例模式：核心模块支持单例模式

### Performance
- 规避成功率: 100% (测试用例5/5)
- 处理性能: <0.001秒/次

### Configuration
- 支持自定义词汇库
- 支持自定义同义词
- 支持多种替换策略 (synonym/neutralize/remove)
- 支持API参数自定义 (temperature, max_tokens等)

---

## 版本历史说明

### 版本号格式
- `MAJOR.MINOR.PATCH`
- MAJOR: 不兼容的API变更
- MINOR: 向后兼容的新功能
- PATCH: 向后兼容的bug修复

### 发布周期
- 计划每2-4周发布一个次版本
- 重要bug修复将尽快发布补丁版本

### 文档更新
- 完整文档请参阅 [README.md](./README.md)
- API文档请参阅 [docs/API.md](./docs/API.md)

---

## 迁移指南

### 从旧版本升级

#### 升级到 v1.0.0
```python
# 旧版本
from core.evasion_engine import EvasionEngine
engine = EvasionEngine()

# 新版本 (推荐使用单例)
from core import EvasionEngine
engine = EvasionEngine.get_instance()
```

#### 配置系统
```python
# 旧版本: 直接使用默认值
# 新版本: 支持配置文件
from utils import get_config
model = get_config("api.openai.model", "gpt-4")
```

---

## 鸣谢

感谢以下贡献者和项目：

- [OpenAI](https://openai.com/) - GPT模型
- [Anthropic](https://www.anthropic.com/) - Claude模型
- [Google](https://cloud.google.com/) - Gemini模型
- 所有测试用户和反馈者

---

*此更新日志基于 [Keep a Changelog](https://keepachangelog.com/) 格式。*
