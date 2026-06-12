# MiMo Code 问题排查指南

## 启动问题

### MiMo Code 无法启动

**排查步骤**：

1. 检查日志文件：`~/.local/share/mimocode/log/`
2. 使用 `--print-logs` 运行查看输出
3. 使用 `mimo upgrade` 确保最新版本

**常见原因**：
- Node.js 版本不兼容
- 配置文件格式错误
- 权限问题

## 身份验证问题

### 身份验证失败

**排查步骤**：

1. 在 TUI 中使用 `/connect` 命令重新认证
2. 检查 API 密钥是否有效
3. 确保网络允许连接到提供商的 API

**常见原因**：
- API 密钥过期
- 网络代理问题
- 提供商服务不可用

## 模型问题

### 模型不可用

**排查步骤**：

1. 检查是否已通过提供商的身份验证
2. 验证配置中的模型名称是否正确（格式：`provider_id/model_id`）
3. 使用 `mimo models` 查看可用模型列表

**常见原因**：
- 模型名称格式错误
- 提供商未配置
- 模型已下线

### ProviderInitError

**排查步骤**：

1. 验证提供商是否已正确设置
2. 清除已存储的配置：`rm -rf ~/.local/share/mimocode`
3. 在 TUI 中使用 `/connect` 命令重新认证

### AI_APICallError

**排查步骤**：

1. 清除提供商包缓存：`rm -rf ~/.cache/mimocode`
2. 重新启动 MiMo Code

## Skill 问题

### Skill 未显示

**排查步骤**：

1. 确认 `SKILL.md` 文件名全部大写
2. 检查 frontmatter 是否包含 `name` 和 `description`
3. 确保 skill 名称唯一（重名会被静默覆盖）
4. 检查权限设置（设为 `deny` 的技能会被隐藏）

### Skill 未被触发

**排查步骤**：

1. 检查触发场景是否明确
2. 检查关键词是否准确
3. 尝试显式调用

## Linux 问题

### 复制/粘贴不可用

**解决方案**：

```bash
# X11 系统
apt install -y xclip
# 或
apt install -y xsel

# Wayland 系统
apt install -y wl-clipboard
```

## 参考

- [官方文档 - 故障排除](https://mimo.xiaomi.com/zh/mimocode/troubleshooting)
