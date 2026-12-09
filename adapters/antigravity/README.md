# Google Antigravity / Gemini 接入

本说明以 2026-12-08 查阅的 [Google Antigravity Skills 文档](https://antigravity.google/docs/skills/)、[Antigravity 概览](https://antigravity.google/docs/overview/) 和 [Gemini CLI Skills 文档](https://geminicli.com/docs/cli/skills/) 为依据；不构成所有 Antigravity 或 Gemini CLI 版本的运行保证。

日常可直接复制 [首页提示词](../../README.md)，跳过下列文件设置。

## 接入步骤

1. 按 [公共说明](../README.md) 将完整仓库固定版本放到项目 `.agent-os/`。
2. 查看项目根及工作区已有上下文指令，把 [入口片段](GEMINI.md) 手工合并到项目根 `GEMINI.md`（或 Antigravity 当前生效的规则文件），保留用户原有内容，不覆盖已有项目规范。
3. 新会话确认 Agent 实际读取 `.agent-os/core/universal-core.md`；默认不加载 Router。只有明确启用进阶模式时才打开 `.agent-os/core/task-router.md`，按需读取对应 Skill 与 reference。
4. 如需原生 Skill 发现，可将完整 Skill 目录（含 `references/`）放到项目 `.agents/skills/`（与 Codex 共用同一标准目录，Antigravity 默认读取并兼容旧版 `.agent/skills/`）或用户目录 `~/.gemini/skills/`、`~/.agents/skills/`。注意每个 Skill 的 `description` 会计入共享自定义上下文预算，保持简短并检查同名冲突。

项目内使用 `.agents/skills/` 时，Antigravity 与 Codex 可共享同一份 Skill 目录，减少重复维护；云端或远程会话的文件可见性须按实际宿主表面单独核实，不能假定可读取本机个人目录。

## 验收

在新会话询问“实际读取了哪些 Agent OS 文件、源版本是什么”，先执行小范围改动验证仅通用提示词即可完成；再在明确启用进阶模式后测试领域路由或 `/<skill-name>` 显式调用。记录实际版本、表面（IDE / 桌面 / CLI）与读取证据；此仓库尚未完成 Antigravity / Gemini 原生安装运行验证。
