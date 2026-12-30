# Part 8 - LAKM Data Model

---

## 8.1 Purpose

LAKM（Logical Assistant Knowledge Model）定义 AI Assistant 的统一领域数据模型。

LAKM 不是数据库设计。

不是 SQLite Schema。

不是 Markdown 格式。

不是 ORM。

它是整个 Assistant 的**领域模型（Domain Model）**。

任何存储方式都必须能够映射到 LAKM。

---

# 8.2 Design Principles

LAKM 遵循以下原则：

1. **Storage Independent**
   不依赖任何数据库。

2. **Human Readable**
   用户可以理解。

3. **AI Friendly**
   AI 可以快速解析。

4. **Versionable**
   每个对象都有历史。

5. **Composable**
   对象之间可建立关联。

6. **Traceable**
   任何状态都能追溯来源。

---

# 8.3 Core Entities

AI Assistant 的一级实体只有一个：

```text
Node
```

**所有认知对象都是 Node 的 type 特化**。

未经 RFC 不允许新增一级实体（事实上也不需要——所有新认知类型都通过 `Node.type` 枚举扩展表达）。

---

## 8.3.1 为什么只有一个一级实体

借鉴认知科学（Tulving 1972）+ AI 圈主流记忆系统（Letta/A-MEM/SYNAPSE）：

- 人脑**没有**"项目表""任务表""事件表"这种独立存储
- 所有信息在神经网络上都是统一的记忆单元 + 关联
- "项目""任务""事件""知识"是**应用层的认知框架**，是后天学习得到的组织方式
- 差异在 `Node.type` + `Node.properties` + 检索策略，不在存储结构

AI 圈子共识（2026）：**统一底层 + 差异化处理层**。Letta 的 core/archival、A-MEM 的 agentic self-organizing、SYNAPSE 的 episodic/semantic 协同，底层都是统一记忆。

---

## 8.3.2 Node Type 完整枚举

`Node.type` 封闭枚举（新增需 RFC），按认知科学三分类组织：

```text
# === Episodic（情景记忆）—— 具体经历 ===
event                 一次真实发生的事（收到 Offer / 提交代码 / 签合同）
journal_entry         Journal 单条记录（时间序列的事实日志）
conversation_summary  对话归档摘要

# === Semantic（语义记忆）—— 抽象知识 ===
# Memory 类（高优先级，主动注入 system prompt）
memory_identity       身份信息
memory_preference     长期偏好
memory_experience     经历经验
memory_relationship   长期关系
memory_habit          行为模式
memory_fact           长期事实

# Knowledge 类（按需加载，ThinkingPipeline 检索时注入）
knowledge             长期可复用知识

# 业务认知对象（原一级实体降级）
project               长期目标 + composedOf 组合相关 Nodes
task                   可执行动作
decision               一次重要决策
review                 阶段性总结

# === Entity（命名实体，由对话抽取） ===
entity_person          现实人物
entity_organization   组织机构
entity_place          地点
entity_event          抽象事件概念
entity_concept        领域概念
entity_other          其他命名实体

# === Resource（外部引用） ===
resource               PDF / 网页 / GitHub / 图片 / 代码 / 视频

# === Procedural（程序记忆，未来扩展） ===
procedural             技能 / 操作步骤 / 工作流
```

---

## 8.3.3 原一级实体降级映射

| 原一级实体（12类） | 降级后 | Node.type |
|------|------|------|
| Knowledge | ✅ Node 特化 | `knowledge` |
| Memory | ✅ Node 特化 | `memory_*`（6 类） |
| Person | ✅ Node 特化 | `entity_person` |
| Preference | ✅ 合并入 Memory | `memory_preference` |
| Relationship | ✅ 改为关系层 | `memory_relations` 表 + `Node.links` |
| Project | ✅ Node 特化 | `project` |
| Task | ✅ Node 特化 | `task` |
| Journal | ✅ Node 特化 | `journal_entry` |
| Event | ✅ Node 特化 | `event` |
| Decision | ✅ Node 特化 | `decision` |
| Resource | ✅ Node 特化 | `resource` |
| Review | ✅ Node 特化 | `review` |

**一级实体从 12 类 → 1 类（Node）**。所有认知对象共用同一套 Node 数据结构、版本机制、关联机制。

---

## 8.3.4 认知层与检索策略

Node 的 `properties.priority` 决定加载时机（借鉴 Letta 三层模型）：

| 认知层 | priority | 检索策略 | 包含的 type |
|--------|---------|---------|-----------|
| Working Memory | - | 当前对话上下文（不入 nodes 表） | conversation_messages |
| Core Memory | `high` | 主动注入 system prompt | `memory_*` |
| Archival Memory | `normal` | ThinkingPipeline 按需检索 | `knowledge` / `event` / `decision` / `project` / `task` / `review` / `entity_*` / `resource` |

**关键**：这三层**不是三张表**，是同一张 `nodes` 表上按 `properties.priority` + 检索策略区分。

priority 可动态调整：

- 高频使用的 Knowledge 可升级为 Memory（`priority: 'normal' → 'high'`）
- 长期未用的 Memory 可降级为 Knowledge（`priority: 'high' → 'normal'`）
- 转化仅修改 `properties.priority`，不涉及数据迁移

---

# 8.4 Universal Fields

所有 Entity 都必须包含统一字段。

```text
id
type
title
created_at
updated_at
version
status
tags
links
source
visibility
```

说明：

**id**

全局唯一。

永不修改。

---

**type**

实体类型。

例如：

Project

Knowledge

Memory

---

**title**

用户可读名称。

---

**created_at**

首次创建时间。

---

**updated_at**

最后更新时间。

---

**version**

当前版本号。

每次修改递增。

---

**status**

当前状态。

例如：

Active

Completed

Archived

Deleted（逻辑删除）

---

**tags**

标签。

用于快速分类。

---

**links**

关联对象。

例如：

Project

↓

Knowledge

↓

Decision

---

**source**

来源。

例如：

Conversation

Import

API

Manual

---

**visibility**

权限。

例如：

private

team

public

---

# 8.4B Node Meta Model

## 8.4B.1 Purpose

Node 是 AI Assistant 的元知识单位（Meta Knowledge Unit）。

Node 承载所有"可命名、可关联、可演化、可追溯"的认知资产。

原 Knowledge / Memory / Person / Entity 概念统一为 Node 的 type 特化。

不再独立存储。

---

## 8.4B.2 Design Principles

Node 遵循以下原则：

1. **Self-Similar** — Node 可由其他 Node 组合（composedOf），形成自相似层级。
2. **Versionable** — 每次 updateContent 生成新 version，历史不覆盖（Git-like）。
3. **Soft-Delete** — archive 不物理删除，保留可恢复历史。
4. **Linkable** — `[[NodeId]]` 语法建立双向关联。
5. **Relational** — `memory_relations` 表存储语义关系（part_of / caused_by / contradicts 等）。
6. **Traceable** — 任何状态可追溯来源 conversation / event / manual。
7. **Composable** — 业务属性统一收敛到 `properties.xxx`，不再散落于多张表。

---

## 8.4B.3 Node Structure

```text
Node
├── id              全局唯一，永不修改
├── type            封闭枚举（见 §8.4B.4）
├── content         核心内容（Subject / Fact / Summary / Body 统一映射到此）
├── properties      业务属性 JSON（confidence / evidence / category / priority 等）
├── links           [[NodeId]] 双向关联数组
├── composedOf      子 Node ID 数组（自相似组合）
├── source          来源（conversationId / manual / import）
├── version         Git-like 版本号（updateContent +1）
├── archived        软删除标记（boolean）
├── status          Active / Archived / Deleted
├── tags            标签数组
├── created_at      首次创建时间
└── updated_at      最后更新时间
```

---

## 8.4B.4 Node Type Enum

`Node.type` 为封闭枚举，新增需 RFC。完整枚举见 §8.3.2，按认知科学三分类组织：

- **Episodic（情景记忆）**：`event` / `journal_entry` / `conversation_summary`
- **Semantic（语义记忆）**：
  - Memory 类（priority='high'）：`memory_identity` / `memory_preference` / `memory_experience` / `memory_relationship` / `memory_habit` / `memory_fact`
  - Knowledge 类（priority='normal'）：`knowledge` / `project` / `task` / `decision` / `review`
- **Entity（命名实体）**：`entity_person` / `entity_organization` / `entity_place` / `entity_event` / `entity_concept` / `entity_other`
- **Resource（外部引用）**：`resource`
- **Procedural（程序记忆，未来扩展）**：`procedural`

---

## 8.4B.5 Node Properties Convention

`Node.properties` 为 JSON 对象，按 type 约定必填/选填字段：

| type | 必填 properties | 选填 properties |
|------|----------------|----------------|
| knowledge | summary, category | references, confidence, body |
| memory_* | confidence, evidence | priority='high', subject, fact |
| event | timestamp, actor, action | target, result |
| journal_entry | time, summary | content, related_objects |
| conversation_summary | conversation_id | topic, key_points |
| project | goal, priority | description, owner, timeline, milestones, current_state, next_action |
| task | description, project_id | priority, deadline, estimate, parent_task_id |
| decision | decision, reason | alternatives, risks, result |
| review | period, summary | achievements, problems, lessons, next_focus |
| entity_person | name | aliases, role, organization |
| entity_organization | name | aliases, industry |
| entity_place | name | aliases, location_type |
| entity_event | name | timestamp, actors |
| entity_concept | name | aliases, domain |
| entity_other | name | aliases |
| resource | type, location | description, checksum |
| procedural | steps | skill_name, difficulty |

**关键约束**：

- `properties.priority` 取值 `'high' | 'normal' | 'low'`
- Memory 类默认 `priority='high'`（快速存取，注入 system prompt）
- 其他所有 type（knowledge / event / decision / project / task / review / entity_* / resource / procedural）默认 `priority='normal'`（按需加载，ThinkingPipeline 检索时才注入）
- `properties.confidence` 取值 `'high' | 'medium' | 'low'`
- Entity 类的 `name` 字段在 SQL 层用 `COLLATE NOCASE` 归一（保留 Mem0 实体聚合能力）
- `project` 类的 `composedOf` 字段用于组合相关 Nodes（自相似）

---

## 8.4B.6 Node Evolution

Node 演化遵循 Git-like 模型：

```text
v1 创建
  ↓
v2 updateContent（新证据）
  ↓
v3 updateContent（用户纠正）
  ↓
v4 archive（被新事实替代）
  ↓
v5 restore（用户恢复）
```

- `updateContent(newContent, reason)` 不覆盖旧值，生成新 version
- `archive(reason)` 软删除，保留可恢复
- `restore()` 从 archived 状态恢复
- 所有演化操作产生 Event（事件溯源），写入 `events` 表

---

## 8.4B.7 Node Relations

Node 间关系通过两种机制表达：

1. **`Node.links`** — `[[NodeId]]` 语法在 content 中显式引用，自动建立双向关联（轻量）
2. **`memory_relations` 表** — LLM 抽取的语义关系（重量），含 type/weight/source：

```text
Relation
├── source_node_id
├── target_node_id
├── type        part_of / caused_by / contradicts / supports / related_to / ...
├── weight      0.0 ~ 1.0
└── source      conversationId
```

---

## 8.4B.8 Storage Mapping

LAKM 不规定具体存储，但推荐映射：

- SQLite：统一 `nodes` 表（type 区分），废弃 `memory_items` / `knowledge_items` / `memory_entities` 三表分离
- Markdown：相同的Note.type存在一个type命名的文件夹， 文件夹内每个Node.type下相关的实例对应一个 `.md` 文件，frontmatter 存 properties
- 迁移期：保留 `memory_items` 表名兼容，逐步过渡到 `nodes`

---

## 8.4B.9 Backward Compatibility

本次修订（2026-08-01）确立 Node 统一方向：

- 原 Knowledge / Memory / Person / Entity 概念在 Spec 层面降级为 Node 特化
- 代码层面分阶段迁移：先消除重复 → Entity→Node → Memory/Knowledge→Node
- 旧表（memory_items / knowledge_items / memory_entities）在迁移完成后废弃
- 旧数据通过 SQL 迁移脚本转换为 Node

---

# 8.5 Project（Node 特化）

**2026-08-01 修订**：Project 不再是独立一级实体，已统一为 `Node.type='project'` 的特化（详见 §8.4B Node Meta Model）。

Project 是 Assistant 最重要的数据对象。

Project 表示：

一个长期目标。

例如：

AI Assistant

Multilogin 工作

英语学习

个人财务

健康管理

---

Project 字段映射（原字段 → Node 字段）：

```text
Goal / Description / Current State / Next Action
    → Node.content + Node.properties.goal/description/current_state/next_action
Priority / Owner / Status / Timeline
    → Node.properties.priority/owner/status/timeline
Milestones
    → Node.properties.milestones（JSON 数组）
Related Knowledge / Decisions / Journal / Resources
    → Node.composedOf（子 Node 组合）+ Node.links + memory_relations
```

---

Project 永远不保存完整历史。

历史保存在：

Timeline（Node 演化版本链）。

---

# 8.6 Task（Node 特化）

**2026-08-01 修订**：Task 不再是独立一级实体，已统一为 `Node.type='task'` 的特化。

Task 属于：

Project（通过 `Node.properties.project_id` 关联）。

Task 表示：

一个可执行动作。

Task 应尽可能：

最小化。

例如：

完成 Specification Part VIII

而不是：

开发 AI Assistant。

---

Task 字段映射：

```text
Description   → Node.content
Priority      → Node.properties.priority（覆盖默认值，表示任务紧急度）
Deadline      → Node.properties.deadline
Estimate      → Node.properties.estimate
Status        → Node.status
Parent Task   → Node.properties.parent_task_id
Children Task → 通过 memory_relations（type='part_of'）反查
Project       → Node.properties.project_id
```

---

# 8.7 Journal（Node 特化）

**2026-08-01 修订**：Journal 不再是独立一级实体，已统一为 `Node.type='journal_entry'` 的特化。

Journal 是整个系统的事实日志。

任何重要事情：

首先进入 Journal。

Journal 按时间排序。

支持：

Day

Week

Month

Year

聚合。

Journal 不负责分类知识。

只负责记录事实。

---

Journal 字段映射：

```text
Time            → Node.created_at
Summary         → Node.properties.summary
Content         → Node.content
Related Objects → Node.links + memory_relations
Source          → Node.source
```

---

# 8.8 Event（Node 特化）

**2026-08-01 修订**：Event 不再是独立一级实体，已统一为 `Node.type='event'` 的特化。

Event 表示：

某件真实发生的事情。

例如：

收到 Offer。

签订合同。

完成开发。

提交代码。

Project 更新。

Event 是：

History。

State 来源于 Event。

---

Event 字段映射：

```text
Timestamp → Node.properties.timestamp（或 Node.created_at）
Actor     → Node.properties.actor
Action    → Node.properties.action
Target    → Node.properties.target
Result    → Node.content
```

---

# 8.9 Knowledge（Node 特化）

**2026-08-01 修订**：Knowledge 不再是独立一级实体，已统一为 `Node.type='knowledge'` 的特化（详见 §8.4B Node Meta Model）。

Knowledge 表示：

长期可复用知识。

例如：

React Hook 原理。

SQLite WAL。

PayPal 风控。

Assistant 应避免：

重复 Knowledge。

Knowledge 支持：

版本（Node.version）。

引用（Node.links + memory_relations）。

来源（Node.source）。

废弃（Node.archived）。

---

字段映射（原 Knowledge 字段 → Node 字段）：

```text
Summary    → Node.properties.summary
Body       → Node.content（或 properties.body 扩展）
Category   → Node.properties.category
References → Node.properties.references
Confidence → Node.properties.confidence
```

Knowledge 默认 `Node.properties.priority='normal'`（按需加载，ThinkingPipeline 检索时才注入）。

---

# 8.10 Memory（Node 特化）

**2026-08-01 修订**：Memory 不再是独立一级实体，已统一为 `Node.type='memory_*'` 的特化（详见 §8.4B Node Meta Model）。

Memory 表示：

长期影响 Assistant 行为的信息。

例如：

用户喜欢默认简洁回答。

用户喜欢先做 MVP。

Memory 不等于聊天记录。

Memory 应尽可能稳定。

---

Memory 与 Knowledge 的统一性：

- 两者同为 Node，差异仅在 `properties.priority`
- Memory 默认 `priority='high'`（快速存取，注入 system prompt）
- Knowledge 默认 `priority='normal'`（按需加载，检索时才注入）
- Memory 是"时刻记在脑中需立即反应的知识"，Knowledge 是"需仔细回忆、翻看资料的知识"

---

字段映射（原 Memory 字段 → Node 字段）：

```text
Subject    → Node.properties.subject
Fact       → Node.content
Confidence → Node.properties.confidence
Evidence   → Node.properties.evidence
priority   → Node.properties.priority='high'（默认）
```

Memory 6 类对应 `Node.type` 枚举：

```text
memory_identity       身份信息
memory_preference     长期偏好
memory_experience     经历经验
memory_relationship   长期关系
memory_habit          行为模式
memory_fact           长期事实
```

---

# 8.11 Decision（Node 特化）

**2026-08-01 修订**：Decision 不再是独立一级实体，已统一为 `Node.type='decision'` 的特化。

Decision 表示：

一次重要决策。

例如：

决定不用 Dify。

决定 Storage Adapter。

决定采用 SQLite。

Decision 应记录：

为什么。

谁决定。

有哪些备选方案。

---

Decision 字段映射：

```text
Decision    → Node.content
Reason      → Node.properties.reason
Alternatives → Node.properties.alternatives（JSON 数组）
Risks       → Node.properties.risks
Result      → Node.properties.result
```

---

# 8.12 Preference（已合并入 Memory）

**2026-08-01 修订**：Preference 不再作为独立一级实体，已合并入 Memory 的 Preference 类型（`Node.type='memory_preference'`）。

原 §8.12 Preference 与 §15.4 Memory Types 中的 Preference 类存在重复定义，现统一为 Memory 的一种 type 特化。

Preference 表示：

用户长期偏好。

例如：

喜欢 Markdown。

喜欢 MVP。

喜欢默认简洁回答。

Preference 不应根据一次聊天建立。

必须：

经过：

确认。

或长期行为。

---

字段映射（原 Preference 字段 → Node 字段）：

```text
Preference → Node.content
Category   → Node.properties.category
Evidence   → Node.properties.evidence
Confidence → Node.properties.confidence
type       → Node.type='memory_preference'
priority   → Node.properties.priority='high'（默认）
```

---

# 8.13 Resource（Node 特化）

**2026-08-01 修订**：Resource 不再是独立一级实体，已统一为 `Node.type='resource'` 的特化。

Resource 表示：

任何可引用资源。

例如：

PDF。

网页。

GitHub。

图片。

代码。

视频。

Resource 永远保存：

引用。

而不是：

复制。

---

Resource 字段映射：

```text
Type        → Node.properties.type（PDF / 网页 / GitHub / 图片 / 代码 / 视频）
Location    → Node.properties.location
Description → Node.content
Checksum    → Node.properties.checksum（可选）
```

---

# 8.14 Person（Node 特化）

**2026-08-01 修订**：Person 不再是独立一级实体，已统一为 `Node.type='entity_person'` 的特化（详见 §8.4B Node Meta Model）。

Person 表示：

现实人物。

例如：

用户。

同事。

HR。

客户。

朋友。

Person 可以关联：

Project。

Decision。

Journal。

Event。

通过 `Node.links` 和 `memory_relations` 表建立关联。

---

字段映射（原 Person 字段 → Node 字段）：

```text
Name         → Node.properties.name（SQL 层 COLLATE NOCASE 归一）
Role         → Node.properties.role
Organization → Node.properties.organization
Relationship → 通过 memory_relations 表表达
type         → Node.type='entity_person'
```

Person 的实体级聚合能力（如"查询所有提到妈妈的记忆"）通过 `Node.properties.name` + `memory_relations` 表实现，无需独立表。

---

# 8.15 Relationship（关系层，不再是独立实体）

**2026-08-01 修订**：Relationship 不再作为独立一级实体，改为关系层，通过两种机制表达（详见 §8.4B.7 Node Relations）：

1. **`Node.links`** — `[[NodeId]]` 语法在 content 中显式引用，自动建立双向关联（轻量）
2. **`memory_relations` 表** — LLM 抽取的语义关系（重量），含 type/weight/source

Relationship 描述：

实体之间的关系。

例如：

```text
Node(knowledge)
   supports
Node(decision)
```

```text
Project
   contains
Task
```

```text
Node(entity_person)
   owns
Project
```

Relationship 不属于数据库外键。

而属于：

语义关系。

通过 `memory_relations` 表存储，支持：

知识图谱。

---

`memory_relations` 表结构：

```text
source_node_id    源 Node ID
target_node_id    目标 Node ID
type              part_of / caused_by / contradicts / supports / related_to / ...
weight            0.0 ~ 1.0（关系强度）
source            conversationId（抽取来源）
```

---

# 8.16 Review（Node 特化）

**2026-08-01 修订**：Review 不再是独立一级实体，已统一为 `Node.type='review'` 的特化。

Review 表示：

阶段性总结。

例如：

Daily Review。

Weekly Review。

Monthly Review。

Yearly Review。

Review 来源于：

Journal（`Node.type='journal_entry'`）。

不是聊天总结。

---

Review 字段映射：

```text
Period       → Node.properties.period
Summary      → Node.content
Achievements → Node.properties.achievements
Problems     → Node.properties.problems
Lessons      → Node.properties.lessons
Next Focus   → Node.properties.next_focus
```

---

# 8.17 Timeline

Timeline 不是独立实体。

它是：

Project。

Knowledge。

Decision。

Memory。

等对象的历史视图。

Timeline 来源于：

Event。

例如：

```text
Project

↓

Timeline

↓

Event

↓

Journal
```

Timeline 应支持：

完整回放。

---

# 8.18 Version History

每个 Entity 必须拥有：

Version History。

例如：

```text
v1

创建

↓

v2

修改目标

↓

v3

新增 Milestone

↓

v4

完成
```

Version 不保存完整数据。

Version 保存：

Diff。

完整版本可重建。

---

# 8.19 Storage Mapping

LAKM 不规定：

SQLite。

Markdown。

JSON。

Graph。

任何 Storage。

Storage Adapter 负责：

映射。

例如：

SQLite：

一张表。

Markdown：

一个文件。

Graph：

一个 Node。

LAKM 永远不关心。

---

# 8.20 Evolution

LAKM 是整个项目最稳定的数据模型。

未来：

允许：

新增字段。

新增索引。

新增 Adapter。

允许：

优化关系。

但是：

未经 RFC。

不得修改：

一级实体。

---

**2026-08-01 修订记录（Node 统一 — 全步方案）**：

本次修订将原 12 个一级实体（Project / Task / Journal / Event / Knowledge / Memory / Decision / Preference / Resource / Person / Relationship / Review）**全部统一为 Node 的 type 特化**，一级实体从 12 类 → **1 类（Node）**。

修订依据：

1. **认知科学**（Tulving 1972）：人脑没有"项目表""任务表"这种独立存储，所有信息在神经网络上都是统一的记忆单元 + 关联
2. **AI 圈共识**（2026）：Letta 的 core/archival、A-MEM 的 agentic self-organizing、SYNAPSE 的 episodic/semantic 协同，底层都是统一记忆
3. **用户洞察**：所有认知对象（知识/事件/项目/记忆）在真人脑子里都是记忆信息，差异仅在"何时加载"和"如何组织"，不在"如何存储"

修订遵循 RFC 纪律：先修订 Spec（本次），再分阶段迁移代码。

代码迁移顺序（5 阶段）：

1. 消除提取流程的重复代码与主题去重策略矛盾（不改 Schema）
2. Entity → Node 迁移（memory_entities 表数据迁入 nodes，type='entity_*'）
3. Memory → Node 迁移（memory_items 表改名为 nodes，type='memory_*'）
4. Knowledge → Node 迁移（knowledge_items 表合并入 nodes，type='knowledge'）
5. Project / Task / Event / Decision / Resource / Review → Node 迁移（各独立表合并入 nodes）

迁移完成后，所有旧表废弃，统一为 `nodes` + `memory_relations` + `events`（事件溯源）三张核心表。

---
