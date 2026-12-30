# N3 Agent (AI Assistant)  v0.2 开发进度
**文档声明(强制)**：本文档应该记录当前项目总计划，开发总进度和待执行的开发规划，一切简洁精要结构化。LLM（ai-agent）的具体操作记录和技术细节应记录在 `./ai-coding-journal.md`而不是这里面，这个文档应始终保持简洁高效和统筹作用。

## 项目概述

本项目旨在构建一个能够长期陪伴用户工作、生活与成长的 AI 私人助理系统（N3Agent，fork 自 CowAgent）。

**版本**: v0.2
**最后更新**: 2026-12-30 (UTC+8) [待确认]（Agent 工作流程文档完成；阶段 2 全量数据迁移已执行并通过检索验证；运行时目录/CLI/桌面端已完成 N3Agent 独立化命名；阶段 3 真实使用观察、遗留清理待确认）
**核心理念**：基于 Markdown + Node + Relation + Memory + Evolution 的成长型助理，帮助用户 **记录过去 → 理解现在 → 辅助决策 → 规划未来**。

---

## 开发阶段进度总览

| 阶段 | 名称 | 状态 | 完成日期 |
|------|------|------|----------|
| 阶段 0 | 能力对照与缺口清单（[cowagent-migration.md](../v0.1/cowagent-migration.md)） | ✅ | 2026-12-30 |
| Phase 0-1 | 理清 Agent 工作流程（[agent-app-workflow.md](./agent-app-workflow.md)） | ✅ | 2026-12-30 |
| Phase 0-1b | 整理开发/构建/运行/更新流程（[project-dev-workflow.md](./project-dev-workflow.md)） | ✅ [待确认] | 2026-12-30 |
| Phase 0-2 | 旧项目数据全量迁移（导出 TS + 导入 Python + 索引重建） | ✅ [待确认] | 2026-12-30 |
| Phase 0-2b | N3Agent 独立化命名（目录 `~/.n3-agent` / `~/n3-agent`、CLI `n3-agent`、桌面端 N3Agent） | ✅ [待确认] | 2026-12-30 |
| Phase 0-3 | 真实使用观察（不改架构） | ⏳ 待执行 | - |
| Phase 0-4 | 按缺口清单逐项开发（自研差异化能力） | ⏳ 待评估 | - |

## 开发规划

### Phase 0 旧项目迁移到新项目
- ✅ 已阅读当前项目并理清 Agent 工作流程，见 [agent-app-workflow.md](./agent-app-workflow.md)。
- ✅ 按 `../v0.1/cowagent-migration.md` 执行阶段 2：`scripts/migration/n3_export.ts`（只读导出）→ `scripts/migration/n3_import.py`（幂等导入 `~/n3-agent`）→ 重建记忆索引（93 chunks / 83 files）并抽样检索验证。执行细节见 [ai-coding-journal.md](./ai-coding-journal.md)。
- ⏳ 下一步：
  - 启动 `~/n3-agent` 服务做真实对话验证（阶段 1 收尾）。
  - 阶段 3 真实使用观察：记忆召回准确度、主动提醒价值、历史检索、数据可导出性。
  - 待确认：测试残留 fact（`child-A`/`child-B`/`D-P1 ??`）与重复偏好是否清理；2 个测试账号（5 节点）不迁移、36 条 archived 不写入活跃记忆的取舍是否认可。
  - 阶段 4 之前不改造 N3Agent 核心，优先 plugins / skills / API。
