# Agent 和 Skill 配置指南

## Agent 配置

### 内置 Agent

| Agent | 类型 | 说明 |
|-------|------|------|
| **build** | 主代理 | 默认，完整工具权限，用于开发 |
| **plan** | 主代理 | 只读分析模式，适合代码探索和方案设计 |
| **compose** | 主代理 | 编排模式，适合 specs-driven 开发 |
| **general** | 子代理 | 通用代理，用于研究复杂问题 |
| **explore** | 子代理 | 快速只读代理，用于探索代码库 |

### 创建自定义 Agent

#### JSON 配置

在 `mimocode.json` 中配置：

```jsonc
{
  "agent": {
    "code-reviewer": {
      "description": "Reviews code for best practices",
      "mode": "subagent",
      "model": "mimo/mimo-v2.5-pro",
      "prompt": "You are a code reviewer.",
      "temperature": 0.1,
      "tools": {
        "write": false,
        "edit": false,
        "bash": false
      }
    }
  }
}
```

#### Markdown 配置

在 `~/.config/mimocode/agents/` 或 `.mimocode/agents/` 创建文件：

`~/.config/mimocode/agents/code-reviewer.md`：

```markdown
---
description: Reviews code for quality and best practices
mode: subagent
model: mimo/mimo-v2.5-pro
temperature: 0.1
tools:
  write: false
  edit: false
  bash: false
---

You are in code review mode. Focus on code quality and best practices.
```

### Agent 配置项

| 配置项 | 说明 | 必需 |
|--------|------|------|
| `description` | Agent 描述 | 是 |
| `mode` | 模式（primary/subagent/all） | 否 |
| `model` | 使用的模型 | 否 |
| `prompt` | 系统提示词 | 否 |
| `temperature` | 温度参数 | 否 |
| `tools` | 工具权限 | 否 |
| `permission` | 权限配置 | 否 |

### Agent 权限配置

```jsonc
{
  "agent": {
    "code-reviewer": {
      "permission": {
        "skill": {
          "multi-search-engine": "allow"
        }
      }
    }
  }
}
```

## Skill 配置

### 创建 Skill

1. 创建目录：`~/.config/mimocode/skills/skill-name/`
2. 创建文件：`SKILL.md`

### SKILL.md 格式

```markdown
---
name: skill-name
description: 一句话描述
---

# Skill 名称

## 触发场景

[何时使用]

## 标准流程

[详细步骤]

## 输出格式

[输出模板]

## 红线规则

[禁止事项]
```

### Frontmatter 规范

| 字段 | 必需 | 说明 |
|------|------|------|
| `name` | 是 | Skill 名称（小写+连字符） |
| `description` | 是 | Skill 描述 |
| `hidden` | 否 | 是否隐藏 |

**注意**：MiMo Code 只认这三个字段，其他字段会被忽略。

### Skill 放置位置

| 位置 | 说明 |
|------|------|
| `~/.config/mimocode/skills/` | 全局 Skill |
| `.mimocode/skills/` | 项目级 Skill |
| `.claude/skills/` | 兼容目录 |
| `.agents/skills/` | 兼容目录 |
| `.codex/skills/` | 兼容目录 |
| `.opencode/skills/` | 兼容目录 |

### Skill 权限配置

在 `mimocode.json` 中配置：

```jsonc
{
  "permission": {
    "skill": {
      "*": "allow",
      "internal-*": "deny",
      "experimental-*": "ask"
    }
  }
}
```

## 切换 Agent

- 按 `Tab` 键在主代理之间循环切换
- 使用 `@general` 或 `@explore` 调用子代理

## 参考

- [官方文档 - Agents](https://mimo.xiaomi.com/zh/mimocode/agents)
- [官方文档 - Skills](https://mimo.xiaomi.com/zh/mimocode/skills)
