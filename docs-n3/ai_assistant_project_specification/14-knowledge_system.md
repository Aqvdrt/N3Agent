# Part 14 - Knowledge System

---

## 14.1 Purpose

Knowledge System 负责管理 AI Assistant 的长期知识。

Knowledge 不等于：

聊天记录；

网页内容；

文档。

Knowledge 表示：

> **经过整理、理解、验证后，可长期复用的认知资产。**

Knowledge 是 Assistant 持续成长的重要基础。

---

# 14.2 Design Principles

Knowledge System 应满足：

* 长期保存
* 可持续演化
* 可引用
* 可验证
* 可关联
* 可检索
* 可追溯
* 人类易读
* AI 易理解

Assistant 的目标不是积累资料。

而是沉淀知识。

---

# 14.3 Knowledge Lifecycle

Knowledge 生命周期：

```text id="14_001"
Captured

↓

Organized

↓

Verified

↓

Connected

↓

Frequently Used

↓

Archived（可选）
```

Knowledge 可以不断更新。

但历史必须保留。

---

# 14.4 Knowledge Sources

Knowledge 可以来源于：

* 用户经验
* 用户工作经历
* 用户复盘
* AI 推理
* 联网研究
* 论文
* 文档
* 书籍
* 视频
* 对话总结

来源必须保留。

便于未来验证。

---

# 14.5 Knowledge Structure（Node 特化）

**2026-08-01 修订**：Knowledge 不再是独立一级实体，已统一为 `Node.type='knowledge'` 的特化（详见 08-LAKM §8.4B Node Meta Model）。

每个 Knowledge 是一个 Node，包含：

```text
Node.id              ← 原 Title 的唯一标识
Node.content         ← 原 Body（完整内容）
Node.properties      ← 业务属性（见下表）
Node.links           ← 原 Related Knowledge / Projects / Decisions / Resources
Node.source          ← 原 Source
Node.version         ← 原 Version History
Node.tags            ← 原 Tags / Keywords
```

`Node.properties` 字段映射：

```text
summary      ← 原 Summary（快速理解知识）
category     ← 原 Category
references   ← 原 References
confidence   ← 原 Confidence（high / medium / low）
priority     ← 'normal'（默认，按需加载）
```

Knowledge 是一个完整 Node 对象。

不是一段文本。

---

Knowledge 与 Memory 的差异仅在 `Node.properties.priority`：

- Knowledge 默认 `priority='normal'`（按需加载，ThinkingPipeline 检索时注入）
- Memory 默认 `priority='high'`（快速存取，注入 system prompt）

两者底层完全一致，差异是检索策略而非数据结构。

---

# 14.6 Summary

Summary 用于：

快速理解知识。

要求：

一句到三句话。

能够回答：

"这是什么？"

默认优先展示 Summary。

---

# 14.7 Body

Body 保存：

完整内容。

包括：

解释；

案例；

经验；

限制；

引用。

Body 应采用：

Markdown。

方便：

阅读；

Diff；

迁移。

---

# 14.8 Category

Knowledge 分类：

例如：

```text id="14_003"
Programming

Finance

Career

Health

Law

Language

Product

AI

Life
```

允许：

自定义。

支持：

多分类。

---

# 14.9 Confidence

Knowledge 应维护可信度。

例如：

```text id="14_004"
High

Medium

Low
```

可信度依据：

来源；

验证次数；

用户实践；

长期使用结果。

Assistant 回答时应优先使用高可信度知识。

---

# 14.10 References

Knowledge 应保存：

引用来源。

例如：

论文；

官方文档；

法律法规；

用户实践记录；

Research。

引用便于：

验证；

更新；

追溯。

---

# 14.11 Knowledge Relationship

Knowledge 支持：

语义关联。

例如：

```text id="14_005"
SQLite WAL

supports

SQLite Performance
```

```text id="14_006"
PayPal Risk

related_to

Wise Transfer
```

未来支持：

Knowledge Graph。

---

# 14.12 Duplicate Detection

Assistant 应主动检测：

重复知识。

发现重复：

不立即删除。

优先：

建立引用；

建议合并；

保留历史。

避免：

信息丢失。

---

# 14.13 Knowledge Version

Knowledge 每次修改：

新增 Version。

例如：

```text id="14_007"
v1

创建

↓

v2

新增案例

↓

v3

更新最佳实践
```

Version 保存：

Diff。

完整版本可恢复。

---

# 14.14 Knowledge Evolution

Knowledge 应允许：

持续完善。

例如：

最初：

只是一个简单结论。

未来：

增加：

案例；

经验；

实践；

失败记录；

最佳实践。

Assistant 应帮助知识不断成长。

---

# 14.15 Personal Knowledge

系统特别支持：

Personal Knowledge。

即：

来源于用户真实经历。

例如：

某家公司 Offer。

PayPal 风控经历。

工作踩坑。

项目经验。

这些知识：

优先级高于：

互联网经验。

因为：

它更符合用户实际情况。

---

# 14.16 Public Knowledge

公共知识：

例如：

React；

SQLite；

法律；

官方文档。

Public Knowledge：

来源于：

Research；

文档；

书籍；

论文。

Assistant 应持续更新。

---

# 14.17 Best Practice

Knowledge 可以产生：

Best Practice。

例如：

项目管理最佳实践；

代码规范；

沟通模板；

复盘方法。

Best Practice：

属于长期沉淀。

未来可直接复用。

---

# 14.18 Retrieval

Knowledge Retrieval：

优先顺序：

```text id="14_008"
Current Project

↓

Related Knowledge

↓

Personal Knowledge

↓

Long-term Knowledge

↓

Research

↓

Internet
```

Assistant 不应：

一收到问题就联网。

应优先利用已有知识。

---

# 14.19 Knowledge Review

Assistant 定期检查：

长期 Knowledge。

包括：

失效；

重复；

冲突；

长期未引用；

可信度变化。

必要时：

提醒用户更新。

---

# 14.20 Knowledge Archive

长期不再使用。

或已过时。

Knowledge 可进入：

Archive。

Archive：

默认不参与：

高频检索。

但：

保留历史。

允许恢复。

---

# 14.21 Human-readable

Knowledge 首先服务于：

用户。

其次服务于：

AI。

任何 Knowledge。

都应：

容易阅读；

容易修改；

容易迁移。

不得为了机器而牺牲可读性。

---

# 14.22 AI-readable

Knowledge 同时支持：

Frontmatter；

Metadata；

Embedding；

Semantic Index；

Relationship。

保证：

AI 可以快速检索。

---

# 14.23 Knowledge Growth

Assistant 应主动帮助：

连接知识。

形成知识网络。

例如：

某项工作经验。

关联：

某个技术方案。

某个项目。

某个失败案例。

而不是：

孤立保存。

---

# 14.24 Success Criteria

Knowledge System 的目标不是：

知识数量最多。

而是：

在需要的时候。

能够：

最快找到；

最准引用；

持续演化；

不断积累。

---

# 14.25 User Presentation Layer

Knowledge System 应提供面向用户的展示层。

支持两种浏览方式：

## Zoomable View

缩放式浏览。

一眼看全局图谱。

点击后深入具体细节。

例如：

全局视图：

显示所有知识节点及其关联关系。

点击节点：

展开该节点的详细内容。

包括：

* Title；
* Summary；
* Body；
* Related Knowledge；
* Version History；
* References。

## Collapsible Outline

可折叠大纲。

按分类组织知识。

支持展开/收起。

例如：

```text
Programming
  ├─ React
  │   ├─ Hooks
  │   └─ State Management
  └─ Database
      ├─ SQLite
      └─ PostgreSQL
```

## Visual Relationship Graph

可视化关系图。

展示知识之间的关联关系。

支持：

* 语义关联；
* 引用关系；
* 依赖关系。

## Conscious Flow Document

每个知识节点应链接到对应的意识流叙述文档。

意识流文档：

以自然语言叙述方式。

记录知识的发现、思考、验证过程。

满足用户沉浸式阅读需求。

---

# 14.26 Freeze

**2026-08-01 修订**：Knowledge 不再是独立一级领域对象，已降级为 `Node.type='knowledge'` 的特化（详见 08-LAKM §8.4B）。Node 是一级领域对象。

未来允许：

新增分类；

新增索引；

新增关系；

新增引用方式。

不得修改：

Knowledge 生命周期；

版本机制（Node.version）；

可信度机制；

长期演化原则。

---

# 14.27 Knowledge 与 Node 的关系（2026-08-01 新增）

## 统一性声明

Knowledge 与 Memory 同源 Node，差异仅在 `Node.properties.priority`：

- Knowledge = `Node.type='knowledge'` + `priority='normal'`（按需加载）
- Memory = `Node.type='memory_*'` + `priority='high'`（快速存取）

两者底层使用相同的 Node 数据结构、相同的版本机制、相同的关联机制。

## 业务含义

- Knowledge 是"人类助理仔细回忆、翻看资料、分析"的过程，按需加载
- Memory 是"人类助理时刻记在脑中、需立即反应"的知识，主动注入
- 两者可以互相转化：高频使用的 Knowledge 可升级为 Memory（priority='high'），长期未用的 Memory 可降级为 Knowledge（priority='normal'）

## 迁移路径

代码层面分 5 阶段迁移（详见 08-LAKM §8.20 Evolution 修订记录）：

1. 消除提取流程重复代码与矛盾（不改 Schema）
2. Entity → Node 迁移（memory_entities → nodes，type='entity_*'）
3. Memory → Node 迁移（memory_items 改名 nodes，type='memory_*'）
4. Knowledge → Node 迁移（knowledge_items 合并入 nodes，type='knowledge'）
5. Project / Task / Event / Decision / Resource / Review → Node 迁移

迁移完成后，所有旧表废弃，统一为 `nodes` + `memory_relations` + `events` 三张核心表。

---
