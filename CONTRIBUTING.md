# 贡献指南

感谢您对 AI 渗透测试技能框架的兴趣！我们欢迎任何形式的贡献，包括但不限于：

- 🐛 报告 Bug
- 💡 提出新功能或改进建议
- 📝 完善文档
- 💻 提交代码修复或新功能
- 🌍 翻译文档

## 开发环境设置

### 1. 克隆项目

```bash
git clone https://github.com/yourusername/ai-penetration-testing-skill.git
cd ai-penetration-testing-skill
```

### 2. 创建虚拟环境

```bash
# 使用 venv
python -m venv venv
source venv/bin/activate  # Linux/macOS
# 或
venv\Scripts\activate  # Windows

# 使用 conda
conda create -n ai-skill python=3.9
conda activate ai-skill
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_evasion_engine.py

# 运行测试并显示详细输出
pytest -v
```

## 代码规范

### Python 代码规范

- 遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/) 代码风格
- 使用 4 空格缩进
- 使用类型注解（Type Hints）
- 添加 docstrings 说明函数功能

### 命名规范

- 类名：`PascalCase`（如 `EvasionEngine`）
- 函数/变量：`snake_case`（如 `evade_detection`）
- 常量：`UPPER_SNAKE_CASE`（如 `DEFAULT_VOCABULARY_FILE`）

### 提交信息规范

使用清晰的提交信息，格式如下：

```
<类型>(<范围>): <描述>

[可选的正文]

[可选的脚注]
```

**类型说明：**
- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建过程或辅助工具变动

**示例：**
```
feat(evasion): 添加新的同义词替换策略

增加了对更多安全术语的同义词映射，提高了规避成功率。
支持用户自定义同义词库。

Closes #123
```

## Pull Request 流程

### 1. 创建分支

```bash
git checkout -b feature/your-feature-name
# 或
git checkout -b fix/bug-description
```

### 2. 开发并提交

```bash
# 进行代码修改
git add .
git commit -m "feat: 添加新功能"
```

### 3. 推送并创建 PR

```bash
git push origin feature/your-feature-name
```

然后在 GitHub 上创建 Pull Request。

### 4. PR 描述模板

```markdown
## 描述
简要说明这个 PR 做了什么

## 改动的类型
- [ ] Bug 修复
- [ ] 新功能
- [ ] 破坏性变更
- [ ] 文档更新

## 测试
- [ ] 我已添加测试来验证我的更改
- [ ] 所有现有测试都通过了

## 截图（如适用）
添加截图以帮助理解改动
```

## 问题反馈

### Bug 报告

请使用 GitHub Issues 并包含以下信息：

1. **问题描述**：清晰描述问题
2. **复现步骤**：如何重现问题
3. **预期行为**：应该发生什么
4. **实际行为**：实际发生了什么
5. **环境信息**：Python 版本、操作系统等
6. **日志/截图**：相关错误信息或截图

### 功能请求

请包含：
1. **功能描述**：你想要的功能
2. **使用场景**：这个功能将在什么场景下使用
3. **替代方案**：是否有其他解决方案

## 代码审查流程

1. 至少一名维护者审查代码
2. 检查代码风格和测试覆盖率
3. 确保所有测试通过
4. 确认文档已更新（如适用）

## 行为准则

- 尊重他人，保持友善
- 接受建设性批评
- 关注社区利益
- 遵守开源精神

## 联系方式

- GitHub Issues: 用于 Bug 报告和功能请求
- 邮件: security@example.com

---

感谢您的贡献！ 🎉
