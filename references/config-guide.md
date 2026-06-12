# MiMo Code 配置指南

## 配置文件位置

| 位置 | 说明 |
|------|------|
| `.mimocode/mimocode.json` | 项目级配置 |
| `~/.config/mimocode/mimocode.json` | 全局配置 |
| `~/.config/mimocode/tui.json` | TUI 配置（主题、快捷键） |

## 核心配置项

### 基本配置

```jsonc
{
  "$schema": "https://mimo.xiaomi.com/config.json",
  "model": "mimo/mimo-v2.5-pro",
  "small_model": "mimo/mimo-v2.5-pro",
  "default_agent": "build",
  "share": "manual",
  "autoupdate": true
}
```

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `model` | 默认主模型 | - |
| `small_model` | 轻量任务模型 | - |
| `default_agent` | 默认代理 | `build` |
| `share` | 会话分享模式 | `manual` |
| `autoupdate` | 自动更新 | `true` |

### Provider 配置

```jsonc
{
  "provider": {
    "anthropic": {
      "options": {
        "timeout": 600000,
        "setCacheKey": true
      }
    }
  }
}
```

### 权限配置

```jsonc
{
  "permission": {
    "*": "ask",
    "bash": {
      "*": "ask",
      "git status *": "allow",
      "git diff *": "allow",
      "npm test *": "allow"
    },
    "read": "allow",
    "edit": "ask"
  }
}
```

| 权限值 | 说明 |
|--------|------|
| `allow` | 允许，无需审批 |
| `ask` | 询问用户 |
| `deny` | 禁止 |

### 压缩配置

```jsonc
{
  "compaction": {
    "auto": true,
    "prune": true,
    "tail_turns": 2
  }
}
```

### 监视器配置

```jsonc
{
  "watcher": {
    "ignore": ["node_modules/**", "dist/**"]
  }
}
```

### MCP 配置

```jsonc
{
  "mcp": {
    "server-name": {
      "command": "node",
      "args": ["server.js"]
    }
  }
}
```

### 插件配置

```jsonc
{
  "plugin": ["mimocode-helicone-session"]
}
```

### 指令文件

```jsonc
{
  "instructions": ["CONTRIBUTING.md"]
}
```

### 禁用的 Provider

```jsonc
{
  "disabled_providers": ["openai", "gemini"]
}
```

## 变量替换

配置值中可引用环境变量和文件内容：

```jsonc
{
  "model": "{env:MIMOCODE_MODEL}",
  "provider": {
    "anthropic": {
      "options": {
        "apiKey": "{env:ANTHROPIC_API_KEY}",
        "baseURL": "{file:~/.secrets/anthropic-endpoint}"
      }
    }
  }
}
```

## 配置示例

### 完整配置示例

```jsonc
{
  "$schema": "https://mimo.xiaomi.com/config.json",
  "model": "mimo/mimo-v2.5-pro",
  "small_model": "mimo/mimo-v2.5-pro",
  "default_agent": "build",
  "share": "manual",
  "autoupdate": true,
  "permission": {
    "*": "ask",
    "bash": {
      "*": "ask",
      "git status *": "allow",
      "git diff *": "allow",
      "grep *": "allow"
    },
    "read": "allow",
    "edit": "ask"
  },
  "compaction": {
    "auto": true,
    "prune": true,
    "tail_turns": 2
  },
  "watcher": {
    "ignore": ["node_modules/**", "dist/**"]
  }
}
```

## 参考

- [官方文档 - 配置文件](https://mimo.xiaomi.com/zh/mimocode/config-files)
- [官方文档 - 权限](https://mimo.xiaomi.com/zh/mimocode/permissions)
