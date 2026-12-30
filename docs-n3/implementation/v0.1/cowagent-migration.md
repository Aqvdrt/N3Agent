# CowAgent 底座迁移：决策记录与能力缺口清单

**状态**：[待确认]
**创建日期**：2026-12-30
**关联文档**：[progress.md](./progress.md) · [ai-coding-journal.md](./ai-coding-journal.md)

---

## 一、决策

经过对 CowAgent、Hermes Agent、OpenClaw、Rowboat 的实际试用与对比，确定调整底层开发策略：

| 决策项 | 结论 |
|---|---|
| 是否继续自研 Agent 底座 | **否**。通用 Agent 能力（多模型、多渠道、工具、调度）不再自建 |
| 新底座 | **Fork [CowAgent](https://github.com/zhayujie/CowAgent)（MIT）作为主干仓库** |
| 当前 N3 项目的定位 | 降级为 **规格说明 + 数据源 + 参考实现**，不再作为主干继续演进 |
| 核心差异能力（Event / Journal / Decision） | **暂不改造 CowAgent 架构**，先完成数据迁移与真实使用验证 |
| 存量数据 | **全量迁移** |

**试用结论依据**：CowAgent 简洁易用、贴合个人使用习惯；Hermes Agent 能力更强但复杂度与使用门槛明显偏高，不符合"像真人助手一样自然陪伴"的诉求。

---

## 二、技术事实（决定了只能"移植"，不能"合并"）

| 维度 | 当前 N3 项目 | CowAgent |
|---|---|---|
| 语言 | Node + TypeScript | **Python**（`pyproject.toml`、`app.py`、`agent/`） |
| 数据库 | SQLite / sql.js，30 张表 | 记忆与知识以 Markdown 文件为主 + 本地状态 |
| 扩展点 | 自建 Repository / Pipeline | `plugins/`、`skills/`、`channel/`、Web 控制台、OpenAI 兼容 Chat API |
| 许可 | MIT | MIT |

**结论**：跨语言无法合并代码。迁移的本质是 **概念移植 + 数据迁移**，而非仓库合并。

---

## 三、能力对照

### 3.1 CowAgent 已具备（无需再自研）

- 多模型接入与切换（Claude / GPT / Gemini / DeepSeek / Qwen / GLM / Kimi / MiniMax / Doubao 等）
- 多渠道（微信、飞书、钉钉、企微、QQ、Web、桌面端、移动端）
- 三层长期记忆（上下文 → 每日 → 长期）+ 夜间 Deep Dream 蒸馏
- Markdown 知识库 + 知识图谱 + 可视化浏览
- Self-Evolution 自进化（复盘对话、跟进未完成任务、沉淀技能）
- 任务规划、后台执行、定时任务、审批点
- Skills 生态与 MCP 集成
- 版本化 diff / undo + 跨设备同步（`Sync`）
- Web 控制台、可开启的 OpenAI 兼容 Chat API

### 3.2 N3 已有、CowAgent 无直接对应（真正的移植价值）

| N3 能力 | 代码位置 | 迁移优先级 |
|---|---|---|
| Event Sourcing（576 条事件，可回放） | [event/](../../../backend/src/event/) | P1（先存档，不急于重建机制） |
| Node 统一模型（Content + Type + Properties + Relations + History） | `memory_nodes` / `memory_relations` | **P0（数据直接迁移）** |
| Journal 作为事实来源 | `conversation_journals`、[JournalService.ts](../../../backend/src/services/JournalService.ts) | **P0（数据直接迁移）** |
| 项目 / 任务 / 决策三侧时间线 | [ProjectProjection 等](../../../backend/src/event/projection/) | P2（当前数据为 0，无迁移压力） |
| 证据策略（反幻觉、回答须有依据） | [AnswerEvidencePolicy.ts](../../../backend/src/services/AnswerEvidencePolicy.ts) | P1（可转为 Skill / Prompt 规则） |
| 记忆冲突暂存与裁决（47 条历史冲突） | [ConflictQueue.ts](../../../backend/src/services/ConflictQueue.ts) | P1 |
| 记忆去重与健康检查 | `MemoryDeduplicationService` / `MemoryHealthChecker` | P2 |
| 多租户隔离 + 审计日志 | `AuditService` / `users` 表 | P2（单人使用可暂缓） |

### 3.3 两边都还没有、属于未来自研的缺口

1. **共同历史的结构化档案**：CowAgent 有记忆与日志，但没有"项目/决策/事件"三者互链的可回放档案。
2. **可解释的独立判断**：没有机制保证助手在与你意见相左时给出依据、区分目标与情绪、并保留旧判断。
3. **人格连续性**：CowAgent 无 `SOUL.md` 级别的显式身份文件（Hermes 有），人格散落在 prompt 与记忆里。
4. **判断质量的评测手段**：如何证明"越来越懂你"，目前没有可量化指标。
5. **反思需人工确认**：涉及对用户长期判断的修正，应可见、可撤回。

> 以上 5 项是迁移完成后真正值得投入自研的方向，也是本项目相对开源生态的差异化所在。

---

## 四、存量数据现状（已核验）

| 表 | 行数 | 迁移处理 |
|---|---:|---|
| `events` | 576 | 导出为归档文件（JSON/Markdown），暂不重建机制 |
| `memory_nodes` | 165 | **迁移**：identity 61、entity_* 69、fact 7 |
| `memory_relations` | 252 | **迁移**：转为知识库 `[[双链]]` |
| `conversations` / `messages` | 92 / 1152 | 归档，不逐条导入 |
| `conversation_journals` | 53 | **迁移**：转为每日记忆 / 叙事日志 |
| `markdown_files` | 78 | **迁移**：作为知识库导入源 |
| `memory_conflicts` | 47 | 不导入，作为记忆质量自查清单 |
| `projects` / `tasks` / `decisions` | 0 / 0 / 0 | 跳过（尚未实际使用） |
| `knowledge_items` / `knowledge_versions` | 0 / 0 | 跳过 |
| `llm_providers` / `llm_models` | 5 / 9 | 不迁移，CowAgent 侧重新配置 |

**关键发现**：项目 / 任务 / 决策三张核心表均为 0 行，说明 N3 的事件溯源与项目系统尚未被真实使用。这大幅降低了迁移风险，也说明"该不该保留这套重架构"应以真实使用为准，而非以代码量为准。

---

## 五、执行步骤

### 阶段 0：缺口清单（本文档）✅
产出即本文。

### 阶段 1：建立底座
```bash
# 1) 在 GitHub 网页 Fork zhayujie/CowAgent 到自己的账号
# 2) 克隆并绑定上游
git clone git@github.com:<你的账号>/<新仓库名>.git
cd <新仓库名>
git remote add upstream https://github.com/zhayujie/CowAgent.git

# 3) 按官方文档部署，接入一个模型，验证记忆与知识库行为
```

### 阶段 2：全量数据迁移
1. 在 N3 仓库编写**只读导出脚本**（TypeScript），输出中间格式：`memory.json` / `relations.json` / `journal.json` / `events.json` / `markdown/`
2. 在 CowAgent 侧编写**导入适配**（Python），转换为长期记忆、知识库 Markdown 与双链
3. 校验：条数一致、抽样人工核对、导入后检索可命中

### 阶段 3：真实使用观察（不改架构）
重点观测：
- 记忆召回是否准确、是否重复
- 主动提醒是否有价值（而非噪声）
- 知识库检索能否找到历史决策
- 数据可导出、可读、可迁移

### 阶段 4：按缺口清单逐项开发
待验证后再决定"旁路服务"还是"改源码"。

---

## 六、风险与应对

| 风险 | 影响 | 应对 |
|---|---|---|
| 主力语言转为 Python | 现有 TS 能力无法直接复用 | 迁移期 TS 仅做导出工具；后续优先用 Skill/API 方式扩展 |
| 深度改造后难跟随上游 | merge 冲突长期存在 | 阶段 3 前不碰核心；优先 plugins/skills/API |
| 记忆语义不一致 | 历史数据导入后行为变形 | 先小批量导入验证，再全量 |
| 事件溯源无处安放 | 可回放能力暂时缺失 | 先归档 `events`，能力延后评估 |

---

## 七、待确认事项

- [ ] 新仓库命名与归属账号
- [ ] 是否保留 N3 仓库为只读归档，还是继续接受 bugfix
- [ ] 迁移后是否仍需多用户/租户隔离（影响是否保留 `users` 相关逻辑）
