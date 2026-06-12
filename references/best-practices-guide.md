# MiMo Code 最佳实践

## 代理选择策略

| Agent | 场景 | 说明 |
|-------|------|------|
| **build** | 日常开发 | 需要完整工具权限 |
| **plan** | 代码分析 | 不进行实际修改 |
| **compose** | 复杂功能 | 需要结构化工作流 |

## 权限配置建议

### 推荐配置

```jsonc
{
  "permission": {
    "*": "ask",
    "bash": {
      "*": "ask",
      "git status *": "allow",
      "git diff *": "allow",
      "git log *": "allow",
      "grep *": "allow",
      "npm test *": "allow"
    },
    "read": "allow",
    "edit": "ask"
  }
}
```

### 配置原则

- **最小权限原则**：只授予必要的权限
- **读取允许**：`read` 通常可以设为 `allow`
- **编辑谨慎**：`edit` 建议设为 `ask`
- **命令分级**：常用命令设为 `allow`，危险命令设为 `deny`

## 记忆系统使用

### 项目记忆

在 `MEMORY.md` 中记录：
- 项目规则
- 架构决策
- 技术事实

### 会话检查点

系统自动维护，无需手动干预。

### 任务追踪

使用树状任务系统（T1, T1.1, T1.2）跟踪复杂任务。

### Dream & Distill

- 定期使用 `/dream` 提取知识
- 定期使用 `/distill` 发现可复用工作流

## 上下文管理

### 自动检查点

系统自动保存会话状态，无需手动干预。

### 手动压缩

使用 `/compact` 命令手动压缩会话。

### 上下文重建

当上下文接近上限时自动重建。

### 预算化注入

通过配置控制记忆注入的大小。

## Skill 开发

### 创建项目 Skill

在 `.mimocode/skills/` 中添加 `SKILL.md`。

### 创建全局 Skill

在 `~/.config/mimocode/skills/` 中添加 `SKILL.md`。

### Skill 最佳实践

- **描述要具体**：让代理能正确选择
- **触发要明确**：包含显式调用的关键词
- **流程要详细**：步骤清晰，逻辑递进
- **输出要规范**：提供统一的输出模板

## Agent 开发

### 创建自定义 Agent

使用 Markdown 文件定义专用代理。

### Agent 最佳实践

- **职责单一**：每个 Agent 专注一个领域
- **权限最小**：只授予必要的工具权限
- **提示词清晰**：明确 Agent 的角色和任务

## 参考

- [官方文档 - Agents](https://mimo.xiaomi.com/zh/mimocode/agents)
- [官方文档 - Skills](https://mimo.xiaomi.com/zh/mimocode/skills)
- [官方文档 - 权限](https://mimo.xiaomi.com/zh/mimocode/permissions)
