# MiMo Code 命令参考

## 斜杠命令

| 命令 | 说明 | 快捷键 |
|------|------|--------|
| `/help` | 显示帮助 | `ctrl+x h` |
| `/connect` | 添加提供商 | - |
| `/compact` | 压缩会话 | `ctrl+x c` |
| `/new` | 新建会话 | `ctrl+x n` |
| `/sessions` | 列出会话 | `ctrl+x l` |
| `/models` | 列出模型 | `ctrl+x m` |
| `/export` | 导出会话 | `ctrl+x x` |
| `/undo` | 撤销消息 | `ctrl+x u` |
| `/redo` | 重做消息 | `ctrl+x r` |
| `/share` | 分享会话 | `ctrl+x s` |
| `/thinking` | 切换思考块显示 | - |
| `/goal` | 设置停止条件 | - |
| `/voice` | 激活语音输入 | - |
| `/dream` | 提取持久知识 | - |
| `/distill` | 发现可复用工作流 | - |

## 快捷键

默认前导键为 `ctrl+x`：

### 会话管理

| 快捷键 | 说明 |
|--------|------|
| `ctrl+x n` | 新建会话 |
| `ctrl+x l` | 列出会话 |
| `ctrl+x c` | 压缩会话 |
| `ctrl+x s` | 分享会话 |

### 代理切换

| 快捷键 | 说明 |
|--------|------|
| `Tab` | 切换主代理 |
| `Shift+Tab` | 反向切换 |

### 消息操作

| 快捷键 | 说明 |
|--------|------|
| `ctrl+x u` | 撤销消息 |
| `ctrl+x r` | 重做消息 |
| `ctrl+x y` | 复制消息 |

### 导航

| 快捷键 | 说明 |
|--------|------|
| `PageUp/PageDown` | 翻页 |
| `ctrl+alt+b/f` | 逐行滚动 |

## CLI 命令

```bash
# 启动 MiMo Code
mimo

# 指定日志级别
mimo --log-level DEBUG

# 查看可用模型
mimo models

# 创建新代理
mimo agent create

# 升级 MiMo Code
mimo upgrade
```

## 参考

- [官方文档 - 斜杠命令速查](https://mimo.xiaomi.com/zh/mimocode/slash-commands)
- [官方文档 - 快捷键](https://mimo.xiaomi.com/zh/mimocode/keybinds)
- [官方文档 - CLI 命令](https://mimo.xiaomi.com/zh/mimocode/cli-subcommands)
