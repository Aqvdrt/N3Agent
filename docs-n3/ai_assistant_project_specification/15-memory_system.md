# Part 15 - Memory System

---

## 15.1 Purpose

Memory System 负责管理 AI Assistant 的长期记忆。

Memory 的目标不是保存所有信息。

而是保存：

**未来会持续影响 Assistant 行为的长期事实。**

Memory 是 Assistant 个性化能力的基础，也是长期协作能力的核心。

---

## 15.2 Design Principles

Memory 应满足：

* 长期稳定
* 可验证
* 可修改
* 可追溯
* 可遗忘
* 可关联
* 高价值
* 低噪声

Memory 的质量，比数量更重要。

---

## 15.3 Definition

Memory 表示：

> **任何会长期影响 Assistant 理解用户、分析问题或协作方式的信息。**

例如：

* 用户喜欢默认简洁回答；
* 用户偏好先做 MVP；
* 用户习惯按项目组织工作；
* 用户更信任实践经验而非营销文章。

这些都是长期 Memory。

---

## 15.4 Memory Types（Node 特化）

**2026-08-01 修订**：Memory 不再是独立一级实体，已统一为 `Node.type='memory_*'` 且 `Node.properties.priority='high'` 的特化（详见 08-LAKM §8.4B Node Meta Model）。

Memory 与 Knowledge 同源 Node，差异仅在 priority：

- Memory 默认 `priority='high'`（快速存取，注入 system prompt）
- Knowledge 默认 `priority='normal'`（按需加载，检索时注入）

Memory 分为六类，对应 `Node.type` 枚举：

```text id="15_001"
memory_identity        (Identity)
memory_preference      (Preference)
memory_experience      (Experience)
memory_relationship    (Relationship)
memory_habit           (Habit)
memory_fact            (Long-term Fact)
```

---

### Identity

描述长期身份信息。

例如：

职业；

技能方向；

长期目标。

---

### Preference

描述长期偏好。

例如：

表达风格；

工作方式；

知识组织方式；

技术偏好。

---

### Experience

来源于真实经历。

例如：

踩坑经验；

项目经验；

工作经验；

生活经验。

Experience 优先级高于互联网知识。

---

### Relationship

记录长期关系。

例如：

合作对象；

团队；

朋友；

客户。

Relationship 用于理解上下文，而不是社交网络。

---

### Habit

描述长期行为模式。

例如：

每天记录日志；

喜欢 Markdown；

先讨论再行动。

Habit 应通过长期观察形成，不因一次行为建立。

---

### Long-term Fact

长期稳定事实。

例如：

某项目负责人；

长期使用某技术栈；

某知识库组织方式。

必须具有较长生命周期。

---

## 15.5 Memory Creation

Memory 的建立来源于：

* 用户明确告知；
* 用户要求记住；
* 长期稳定行为；
* 多次重复确认。

Assistant 不应因为一次聊天就建立长期 Memory。

---

## 15.6 Confidence

每条 Memory 应维护可信度。

例如：

```text id="15_002"
High

Medium

Low
```

可信度依据：

* 是否由用户明确确认；
* 是否长期一致；
* 是否有多条证据支持。

低可信度 Memory 不应强影响行为。

---

## 15.7 Evidence

每条 Memory 必须保留证据。

例如：

* 来源对话；
* Journal；
* Decision；
* 用户确认。

Assistant 必须能够回答：

> 为什么认为这是用户的长期偏好？

---

## 15.8 Memory Update

Memory 可以更新。

但更新不会覆盖历史。

更新流程：

```text id="15_003"
Old Memory

↓

New Evidence

↓

New Version

↓

History
```

所有版本均可追溯。

---

## 15.9 Memory Retrieval

Assistant 检索 Memory 的优先级：

```text id="15_004"
Current Project

↓

Current Context

↓

Relevant Memory

↓

General Memory
```

避免一次加载全部 Memory。

只加载当前真正相关的内容。

---

## 15.10 Memory Forgetting

Memory 默认永久保留。

但支持：

* 用户主动删除；
* 用户要求遗忘；
* 长期失效；
* 被新事实替代。

删除不会直接清空历史。

默认进入 Archive。

---

## 15.11 Sensitive Memory

涉及：

* 财务；
* 健康；
* 密码；
* 法律；
* 私密关系；

默认属于：

Sensitive Memory。

Assistant 在记录前应获得明确授权。

### Ask Once Rule

当 Assistant 无法确定某条信息是否属于敏感内容时。

应主动提问：

"这条信息涉及敏感内容，你希望我记录还是只口头讨论？"

问过一次并得到答复后。

自动记住规则。

不再重复询问。

例如：

第一次涉及金额。

Assistant 询问："这条信息涉及金额，你希望我记录还是只口头讨论？"

用户回答："只口头讨论。"

之后再次涉及金额。

Assistant 自动选择不记录。

不再询问。

---

## 15.12 Memory Relationship

Memory 可以关联：

* Project
* Knowledge
* Preference
* Journal
* Decision

形成完整上下文。

---

## 15.13 Personal Growth

Assistant 可基于长期 Memory：

理解：

用户成长轨迹。

但未经用户主动请求。

不主动进行人格评价。

---

## 15.14 Time Awareness

Memory System 应具备时间感知能力。

理解：

相对时间概念。

例如：

"昨天"；

"一周前"；

"上个月"；

"三天前讨论过"。

当用户提及时间相关表达时。

Assistant 应：

自动计算实际时间点。

识别时间间隔。

关联对应时间的历史上下文。

例如：

用户说：

"上次讨论到哪了？"

Assistant 应：

识别距离上次讨论的时间。

恢复当时的上下文。

说明期间的变化。

时间感知能力依赖：

Timeline；

Journal；

Project Context。

---

## 15.15 Memory Review

Assistant 定期检查：

* 是否冲突；
* 是否失效；
* 是否长期未使用；
* 是否需要确认。

保证长期准确性。

---

## 15.16 Freeze

**2026-08-01 修订**：Memory 不再是独立一级实体，已降级为 `Node.type='memory_*'` + `priority='high'` 的特化（详见 08-LAKM §8.4B）。Node 是一级领域对象。

Memory System 是 AI Assistant 长期个性化能力的核心。

未来允许新增：

Memory 类型（Node.type 枚举扩展）；

检索策略；

权重算法。

不得修改：

长期记忆原则；

证据机制（Node.properties.evidence）；

版本机制（Node.version，Git-like 演化）；

用户可控原则。

---

# 15.17 Memory 与 Knowledge 的统一性（2026-08-01 新增）

## 核心声明

Memory 与 Knowledge 同源 Node，不再独立存储：

- **Memory** = `Node.type='memory_*'` + `Node.properties.priority='high'`
- **Knowledge** = `Node.type='knowledge'` + `Node.properties.priority='normal'`

## 业务含义

- Memory 是"人类助理时刻记在脑中、需立即反应"的知识，主动注入 system prompt
- Knowledge 是"人类助理仔细回忆、翻看资料、分析"的知识，按需加载

## 互相转化

两者可以互相转化：

- 高频使用的 Knowledge 可升级为 Memory（`priority='normal' → 'high'`）
- 长期未用的 Memory 可降级为 Knowledge（`priority='high' → 'normal'`）
- 转化仅修改 `properties.priority`，不涉及数据迁移

## 检索策略差异

| 维度 | Memory（Core） | 其他 Node（Archival） |
|------|--------|-----------|
| priority | `high` | `normal` |
| 注入方式 | 主动注入 system prompt | ThinkingPipeline 检索时注入 |
| 加载时机 | 对话开始即加载 | 按需检索 |
| 包含 type | `memory_*`（6 类） | `knowledge` / `event` / `decision` / `project` / `task` / `review` / `entity_*` / `resource` |
| 检索来源 | 当前项目 + 当前上下文 + 相关 Memory | 相关 Knowledge + Research + Internet |

**认知层（借鉴 Letta 三层模型）**：

| 认知层 | priority | 检索策略 | 包含的 type |
|--------|---------|---------|-----------|
| Working Memory | - | 当前对话上下文（不入 nodes 表） | conversation_messages |
| Core Memory | `high` | 主动注入 system prompt | `memory_*` |
| Archival Memory | `normal` | ThinkingPipeline 按需检索 | `knowledge` / `event` / `decision` / `project` / `task` / `review` / `entity_*` / `resource` |

三层**不是三张表**，是同一张 `nodes` 表上按 `properties.priority` + 检索策略区分。

## 迁移路径

详见 08-LAKM §8.20 Evolution 修订记录。代码层面分 5 阶段迁移：

1. 消除提取流程重复代码与矛盾（不改 Schema）
2. Entity → Node 迁移（memory_entities → nodes，type='entity_*'）
3. Memory → Node 迁移（memory_items 改名 nodes，type='memory_*'）
4. Knowledge → Node 迁移（knowledge_items 合并入 nodes，type='knowledge'）
5. Project / Task / Event / Decision / Resource / Review → Node 迁移

迁移完成后，所有旧表废弃，统一为 `nodes` + `memory_relations` + `events` 三张核心表。

---
