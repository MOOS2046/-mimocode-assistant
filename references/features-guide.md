# MiMo Code 功能特性指南

## 多智能体系统

MiMo Code 支持主代理和子代理协作，详见 [Agent 配置指南](agent-skill-guide.md)。

**核心功能**：
- 按 `Tab` 切换主代理
- 使用 `@general` 或 `@explore` 调用子代理
- 支持并行工作、生命周期追踪、取消机制

## 持久化记忆系统

基于 SQLite FTS5 全文搜索的跨会话记忆：

| 文件 | 说明 |
|------|------|
| `MEMORY.md` | 项目记忆，跨会话持久 |
| `checkpoint.md` | 会话检查点，自动维护 |
| `notes.md` | 笔记暂存 |
| `tasks/<id>/progress.md` | 任务进展 |

**特点**：
- 自动在会话恢复时注入上下文
- 无需手动维护

## 智能上下文管理

- **自动检查点**：根据模型上下文窗口自动保存会话状态
- **上下文重建**：当上下文接近上限时自动重建
- **预算化注入**：控制记忆注入的大小

## 任务追踪

树状任务系统（T1, T1.1, T1.2…）：
- 自动与检查点系统联动
- 恢复会话时任务进度不丢失

## 子智能体系统

主智能体可按需生成子智能体：
- 共享当前会话上下文
- 支持并行工作
- 支持生命周期追踪、取消机制和后台执行

## Goal/停止条件

`/goal` 命令设置停止条件：
- 当 agent 想停下来时，由独立裁判模型评估
- 防止自主工作中的"乐观停止"
- 死循环概率 < 0.5%

## Compose 编排模式

结构化的 specs-driven 开发流程，内置技能：

| 技能 | 说明 |
|------|------|
| `compose:tdd` | 测试驱动开发 |
| `compose:debug` | 系统化调试 |
| `compose:verify` | 完成前验证 |
| `compose:brainstorm` | 头脑风暴 |
| `compose:plan` | 撰写实施计划 |
| `compose:execute` | 执行已批准的计划 |
| `compose:parallel` | 派发并行代理 |
| `compose:review` | 请求代码审查 |
| `compose:feedback` | 接收并应用审查反馈 |
| `compose:worktree` | 在 git worktree 中工作 |
| `compose:merge` | 完成开发分支 |
| `compose:subagent` | 子代理驱动开发 |
| `compose:new-skill` | 编写新技能 |

## Dream & Distill

- **`/dream`**：扫描近期会话轨迹，提取持久知识到项目记忆，清理过时条目
- **`/distill`**：发现近期工作中重复的手动工作流，打包成可复用的 skill、subagent 或 command

## 语音输入

基于 TenVAD 和 MiMo ASR 的实时流式语音输入：
- 通过 `/voice` 激活
- 按停顿分片转写
- 仅对 MiMo 登录用户可用

## Max Mode

并行 best-of-N 推理 + 裁判选优（实验性）：
- 每步并行生成 N 个候选方案
- 由裁判模型选出最优
- SWE-Bench Pro 上提升 10-20%

## 参考

- [官方文档 - 工作模式](https://mimo.xiaomi.com/zh/mimocode/modes)
- [GitHub README](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/README.zh.md)
