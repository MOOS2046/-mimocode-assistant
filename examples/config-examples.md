# MiMo Code 配置示例

## 基础配置

```jsonc
{
  "$schema": "https://mimo.xiaomi.com/config.json",
  "model": "mimo/mimo-v2.5-pro",
  "default_agent": "build"
}
```

## 完整配置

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

## 自定义 Agent 配置

```jsonc
{
  "agent": {
    "code-reviewer": {
      "description": "Reviews code for best practices",
      "mode": "subagent",
      "model": "mimo/mimo-v2.5-pro",
      "temperature": 0.1,
      "tools": {
        "write": false,
        "edit": false
      }
    }
  }
}
```

## 权限配置

```jsonc
{
  "permission": {
    "*": "ask",
    "bash": {
      "*": "ask",
      "git *": "allow",
      "npm *": "allow",
      "rm *": "deny"
    },
    "edit": {
      "*": "deny",
      "packages/web/src/content/docs/*.mdx": "allow"
    }
  }
}
```

## MCP 配置

```jsonc
{
  "mcp": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/dir"]
    }
  }
}
```
