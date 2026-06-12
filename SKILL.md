---
name: mimocode-assistant
description: MiMo Code 配置、Agent、Skill、问题排查指南
---

# MiMo Code 助手

## 触发场景

### 显式调用

- 关键词：MiMo Code、mimocode、mimocode.json、Agent 配置、Skill 配置
- 短语：如何配置 MiMo Code、MiMo Code 怎么设置、MiMo Code 问题排查

### 自动触发

- 用户询问 MiMo Code 配置时（包含"MiMo Code"或"mimocode"关键词）
- 用户遇到 MiMo Code 问题时（包含"MiMo Code"+"问题/报错/错误"）
- 用户想了解 MiMo Code 功能时（包含"MiMo Code"+"功能/特性"）

### 不触发

- 与 MiMo Code 无关的问题
- OpenAI 通用配置（交给 openai-docs）

## 深度级别

| 级别 | 场景 | 时间 | 输出 |
|------|------|------|------|
| Quick | 简单查询 | ~1 min | 直接回答 |
| Standard | 配置指南 | ~3 min | 详细步骤 |
| Deep | 复杂排查 | ~5 min | 完整方案 |

## 标准流程

### 1. 理解需求

- 用户想做什么？
- 是配置问题还是使用问题？

### 2. 判断深度

- Quick：简单问题，直接回答
- Standard：配置指南，提供步骤
- Deep：复杂排查，提供方案

### 3. 查询信息

根据需求类型，查询对应参考文档：
- 配置问题 → references/config-guide.md
- Agent/Skill 问题 → references/agent-skill-guide.md
- 功能问题 → references/features-guide.md
- 命令问题 → references/commands-guide.md
- 故障排除 → references/troubleshooting-guide.md

### 4. 提供方案

根据查询结果，提供具体解决方案：
- 配置代码
- 操作步骤
- 注意事项

### 5. 验证结果

- 确认方案可行
- 提供验证方法
- 记录问题和解决方案

## 输出格式

### 配置类

```markdown
## 配置方案

[配置代码]

## 说明

[关键参数解释]

## 验证

[如何验证配置生效]
```

### 问题排查类

```markdown
## 问题诊断

[问题分析]

## 解决方案

[具体步骤]

## 预防措施

[如何避免再次发生]
```

## 红线规则

| 规则 | 说明 |
|------|------|
| 禁止猜测 | 不确定时明确说明，不要编造配置 |
| 禁止越界 | OpenAI 通用配置交给 openai-docs |
| 禁止遗漏 | 必要配置项不能省略 |

## 边界划分

### MiMo Code 特有（本技能负责）

- mimocode.json 配置
- Agent 创建和配置
- Skill 创建和使用
- 记忆系统
- 任务追踪

### OpenAI 通用（交给 openai-docs）

- API 密钥配置
- 模型选择和迁移
- 基础认证配置

## 参考文档

| 文档 | 内容 |
|------|------|
| references/config-guide.md | 配置指南 |
| references/agent-skill-guide.md | Agent/Skill 指南 |
| references/features-guide.md | 功能特性指南 |
| references/commands-guide.md | 命令参考 |
| references/troubleshooting-guide.md | 问题排查指南 |
| references/best-practices-guide.md | 最佳实践 |
| templates/ | Agent 和 Skill 模板 |
| examples/ | 配置和使用示例 |
