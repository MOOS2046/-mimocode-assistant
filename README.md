# MiMo Code 助手

[MiMo Code](https://mimo.xiaomi.com/zh/mimocode) 配置、Agent、Skill、问题排查指南。

## 功能特性

- **配置指南**：mimocode.json、Provider、模型配置
- **Agent 配置**：创建、配置、权限
- **Skill 配置**：创建、使用、权限
- **问题排查**：常见问题解决方案
- **命令参考**：斜杠命令、快捷键、CLI
- **最佳实践**：官方推荐使用方式

## 安装

### 方式 1：克隆仓库

```bash
git clone https://github.com/MOOS2046/mimocode-assistant.git ~/.config/mimocode/skills/mimocode-assistant
```

### 方式 2：下载 ZIP

1. 下载 ZIP 文件
2. 解压到 `~/.config/mimocode/skills/mimocode-assistant`

## 使用

安装后重启 MiMo Code，即可使用：

```
如何配置 MiMo Code 的权限？
```

```
帮我创建一个代码审查 Agent
```

```
MiMo Code 启动报错怎么办？
```

## 目录结构

```
mimocode-assistant/
├── SKILL.md                              # 主文档
├── agents/openai.yaml                    # UI 元数据
├── references/                           # 参考文档
│   ├── config-guide.md                   # 配置指南
│   ├── agent-skill-guide.md              # Agent/Skill 指南
│   ├── features-guide.md                 # 功能特性指南
│   ├── commands-guide.md                 # 命令参考
│   ├── troubleshooting-guide.md          # 问题排查指南
│   └── best-practices-guide.md           # 最佳实践
├── templates/                            # 模板
├── examples/                             # 示例
└── scripts/validate-config.py            # 配置验证脚本
```

## 参考

- [MiMo Code 官方文档](https://mimo.xiaomi.com/zh/mimocode/)
- [MiMo Code GitHub](https://github.com/XiaomiMiMo/MiMo-Code)

## 许可证

[MIT License](LICENSE)
