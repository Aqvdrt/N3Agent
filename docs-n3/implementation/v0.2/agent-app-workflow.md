# N3Agent（fork 自 CowAgent）Agent 工作流程

**状态**：[待确认]
**创建日期**：2026-12-30
**关联文档**：[progress.md](./progress.md) · [project-dev-workflow.md](./project-dev-workflow.md) · [../v0.1/cowagent-migration.md](../v0.1/cowagent-migration.md)

> 本文只记录"项目跑起来之后 Agent 怎么工作"的事实与关键代码位置，供后续迁移/扩展参考。  
> 运行/构建/打包/更新、运行时目录与配置位置见 [project-dev-workflow.md](./project-dev-workflow.md)。  
> **运行时数据位置速查**：数据目录 `~/.n3-agent/`，Agent 工作区 `~/n3-agent/`，记忆索引 `~/n3-agent/memory/long-term/index.db`。

---

## 一、单条消息处理主链路

```
渠道消息 → Channel → Context
   └─ AgentBridge.agent_reply()
        ├─ 解析 agent_id / 多 Agent 路由 / 群聊多发言者（agent/routing.py、agent/team*.py）
        ├─ AgentInitializer.initialize_agent()   # 按会话准备或复用运行时
        │    ├─ 系统提示词构建： agent/prompt/builder.py（AGENT.md + USER.md + MEMORY.md + RULE.md + skills）
        │    ├─ 模型解析：主模型 + fallback 链（config / 会话级 pin / 控制台模型目录）
        │    ├─ 记忆系统： MemoryManager（工作区文件 + index.db）+ memory_search / memory_get 工具
        │    ├─ 工具集： agent/tools/*（read/write/edit/bash/ls/send/web_fetch/web_search/browser/vision/scheduler/mcp/...）
        │    ├─ 会话历史恢复： ConversationStore（SQLite，按 session_id 恢复消息）
        │    └─ 后台同步记忆索引（增量 chunk + embedding）
        └─ Agent.run_stream()  →  AgentStreamExecutor.run_stream()
             ├─ 多轮循环：LLM 调用 → tool_use → 执行工具 → tool_result 回填 → 再调 LLM
             ├─ 流式事件 on_event（message_update / tool_execution_end / message_end ...）
             ├─ 上下文超限/轮数超限 → 裁剪旧消息，并异步把被裁剪内容总结写入每日记忆
             └─ 结果回写 agent.messages + 持久化会话
```

**关键点**：
- 一个 `session_id` 对应一个 `Agent` 运行时实例（含 `messages` 历史）；桥接层负责按 `agent_id` 作用域隔离。
- 工具调用循环由 `AgentStreamExecutor`（`agent/protocol/agent_stream.py`）驱动，最大步数 `agent_max_steps`（配置项）。
- 系统提示词不是硬编码：`agent/prompt/` 负责拼接工作区文件（人格 `AGENT.md`、用户 `USER.md`、规则 `RULE.md`、长期记忆 `MEMORY.md`）与 skills 清单。
- 支持会话中 steer（追加指导）与 cancel（`agent/protocol/cancel.py`、`steer.py`）。

---

## 二、记忆系统（三层 + 索引）

存储全部是**工作区文件**，索引可重建：

| 层 | 存储 | 写入时机 |
|---|---|---|
| 短期 | 会话 `messages`（`index.db` 的 sessions 表） | 每轮对话 |
| 中期 | `~/n3-agent/memory/YYYY-MM-DD.md` | 上下文裁剪时总结、每日 23:55 定时总结、API 溢出兜底 |
| 长期 | `~/n3-agent/MEMORY.md` | Deep Dream 夜间蒸馏 / Agent 主动编辑 |
| 梦境日志 | `~/n3-agent/memory/dreams/YYYY-MM-DD.md` | Deep Dream 过程记录（不参与检索索引） |

**索引与检索**：
- `MemoryManager`（`agent/memory/manager.py`）→ `sync_files()` 扫描 `MEMORY.md`、`memory/**/*.md`、`knowledge/**/*.md`（排除 `index.md`/`log.md`），按内容 hash 增量切块写入 `index.db`（FTS5 关键词 + 向量列）。
- 检索 = BM25 关键词 + 向量相似度加权 RRF 融合（默认 0.5/0.5），每日记忆带 30 天半衰期时间衰减；可选 reranker。
- 无 embedding provider 时自动降级为纯关键词检索（Index 仍可用）。
- Agent 通过 `memory_search` / `memory_get` 工具按需检索，不是每轮全量注入。

**知识库**（`~/n3-agent/knowledge/`）：
- 按主题组织的 Markdown 页面（`concepts/`、`entities/`、`sources/` 等自由目录），双链 `[[页面名]]` 构成图谱；`index.md` 为总索引，`log.md` 为写入日志。
- 写入由 Agent 自主完成（`agent/knowledge/service.py`），检索走同一 `MemoryManager` 索引 + `index.md`/`memory_get`。
- 说明：`knowledge/` 是共享资产（`common/state_dir.py` 的 `shared_root`），单 Agent 时即工作区根。

**Deep Dream**：每日总结后自动运行，把每日记忆蒸馏进 `MEMORY.md` 并写梦境日志（`docs/memory/deep-dream.mdx`）。

---

## 三、自进化（Self-Evolution）

- `agent/evolution/trigger.py`：后台线程每 60s 扫描活跃会话，满足「空闲 ≥ idle_minutes 且（用户轮次 ≥ min_turns 或上下文 > 预算 80%）」时触发一次 `run_evolution_for_session()`。
- 进化产物：修正/补充记忆、沉淀技能、推进未完成任务；默认保守（多数会话不产生变更）。
- 开关：`self_evolution_enabled`；产物带版本化备份（`memory/.evolution_backups/`）。

---

## 四、任务 / 调度 / 多 Agent

- **后台任务与审批**：`agent/task/`（后台任务、审批点、通知），执行记录落 `~/n3-agent/runs/`。
- **调度器**：`~/n3-agent/scheduler/tasks.json`（全局共享，任务自带 `agent_id`/`instance_id`）；`common/state_dir.py:scheduler_file_global` 为单一事实来源；支持定时与主动推送。
- **多 Agent**：`~/n3-agent/agents/team.json` 定义 Agent 花名册与渠道实例绑定，`agent/registry.py` 提供 `get_agent_registry()`；状态目录按 `state_root / shared_root / user_root` 三分（`common/state_dir.py`）。
- **扩展点**：`skills/`（技能清单+脚本，`agent/skills/`）、`plugins/`（插件，`agent/plugin/`）、MCP（`mcp.json`，`agent/tools/mcp/`）。

---

## 五、与 N3（旧项目）的对应关系

| N3 概念 | N3Agent 落点 | 迁移动作 |
|---|---|---|
| `memory_nodes`（identity/preference/fact） | `MEMORY.md`（长期核心记忆） | 写入 `MEMORY.md` 分区 |
| `memory_nodes`（entity_*） | `knowledge/entities/*.md` | 每个实体一页 |
| `memory_relations` | 知识页内 `[[双链]]` | 双向链接写入实体页/相关页 |
| `conversation_journals` | `memory/YYYY-MM-DD.md` | 按日期归并叙事日志 |
| `markdown_files`（memory 类） | `knowledge/`（作为导入源） | 复制为知识页，保留原文 |
| `events` / `conversations` / `messages` | 不导入，导出归档 | 仅保留在迁移导出目录 |
| `memory_conflicts` | 不导入 | 保留在导出目录作质量自查 |

> 迁移脚本：`scripts/migration/n3_export.ts`（只读导出）→ `scripts/migration/n3_import.py`（幂等导入 ~/n3-agent），执行参数与验证记录见 [ai-coding-journal.md](./ai-coding-journal.md)。
