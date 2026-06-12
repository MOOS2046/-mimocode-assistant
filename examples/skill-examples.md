# Skill 配置示例

## Git 发布 Skill

`~/.config/mimocode/skills/git-release/SKILL.md`：

```markdown
---
name: git-release
description: Create consistent releases and changelogs
---

## What I do

- Draft release notes from merged PRs
- Propose a version bump
- Provide a copy-pasteable `gh release create` command

## When to use me

Use this when you are preparing a tagged release.
Ask clarifying questions if the target versioning scheme is unclear.
```

## 代码审查 Skill

`~/.config/mimocode/skills/code-review/SKILL.md`：

```markdown
---
name: code-review
description: Reviews code for quality, security, and best practices
---

## 触发场景

### 显式调用

- 关键词：代码审查、review、检查代码
- 短语：帮我审查一下、这段代码有问题吗

### 自动触发

- 用户提交代码审查请求时

## 标准流程

### 1. 理解代码

- 读取代码文件
- 理解代码逻辑

### 2. 检查维度

- 正确性：逻辑是否正确？
- 安全性：是否有安全漏洞？
- 性能：是否有性能问题？
- 可维护性：代码是否清晰？

### 3. 输出报告

```markdown
## 代码审查报告

### 问题列表

| # | 行号 | 级别 | 问题 | 建议 |
|---|------|------|------|------|
| 1 | 10 | 🔴 | 问题描述 | 建议修改 |

### 整体评价

[整体评价]
```

## 红线规则

| 规则 | 说明 |
|------|------|
| 禁止直接修改代码 | 只提建议，不改代码 |
| 禁止模糊评价 | 必须给出具体问题和建议 |
```

## 天气查询 Skill

`~/.config/mimocode/skills/weather-query/SKILL.md`：

```markdown
---
name: weather-query
description: 查询天气信息，支持国内城市和国际城市
---

## 触发场景

### 显式调用

- 关键词：天气、气温、下雨
- 短语：今天天气怎么样、明天会下雨吗

## 标准流程

### 1. 识别城市

从用户输入中提取城市名称。

### 2. 查询天气

使用 websearch 查询天气信息。

### 3. 输出结果

```markdown
## {城市} 天气

- 温度：{温度}
- 天气：{天气状况}
- 风力：{风力}
```
```
