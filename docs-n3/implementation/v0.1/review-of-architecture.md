```markdown
# Personal AI Assistant 开源项目调研总结与融合方案

## 1. 核心目标

本项目目标不是打造普通聊天机器人，而是构建一个长期陪伴、持续学习、理解用户、协助决策的 Personal AI Assistant。

核心理念：

> AI 不只是回答问题，而是帮助用户记录、理解、管理和演进自己的知识、经验、目标和决策。

---

# 2. 开源项目对比总结

## 2.1 Engram —— Markdown First（强烈借鉴）

定位：AI 知识检索系统。

值得借鉴：

- Markdown 作为唯一真实数据源（Source of Truth）
- 数据可读、可迁移、可 Git 管理
- 通过 Index 提升 AI 检索效率

融合方案：

```

Markdown
↓
AI Parser
↓
Node
↓
Index
↓
AI Retrieval

```

不直接复制其实现，保留自己的数据模型。

---

## 2.2 Logseq —— 知识组织思想（强烈借鉴）

定位：个人知识管理工具。

值得借鉴：

- Block 思想
- Daily Journal
- 双向关联

融合方案：

不直接采用 Block 存储，而是升级为：

> Node（节点）

让 AI 自动把 Markdown 内容解析成可理解的知识节点。

---

## 2.3 思源笔记 —— Node 数据模型（强烈借鉴）

定位：本地知识管理系统。

值得借鉴：

Node 应包含：

```

Node
├── ID
├── Type
├── Content
├── Properties
├── Relations
├── Source
└── Version

```

核心价值：

- 唯一身份
- 可引用
- 可关联
- 可追踪历史

---

## 2.4 Zep / Mem0 —— Memory 思想（部分借鉴）

定位：AI 长期记忆系统。

值得借鉴：

- 时间维度
- Entity（实体）
- 自动提取重要信息

融合方案：

Memory 不单独存储，而作为 Node 类型存在：

```

Memory Node
Event Node
Decision Node
Knowledge Node

```

---

## 2.5 GraphRAG —— 关系思想（借鉴理念）

定位：知识图谱增强检索。

值得借鉴：

Node + Relation。

不引入复杂图数据库。

采用轻量关系：

```

Node A
|
Relation
|
Node B

```

让知识自然形成网络。

---

## 2.6 OpenHands —— Agent Runtime（部分借鉴）

定位：AI Coding Agent。

值得借鉴：

执行流程：

```

Plan
↓
Execute
↓
Observe
↓
Retry

```

未来用于：

- 自动整理知识
- 自动生成 Review
- 自动执行任务

当前不作为核心。

---

## 2.7 LobeChat / MCP —— 工具生态（借鉴）

定位：AI Chat Framework。

借鉴：

- Provider 抽象
- Tool 接入

工具层采用 MCP 标准：

```

AI Runtime

↓

MCP

↓

GitHub
Calendar
Browser
Slack

```

---

## 2.8 Obsidian / GitButler —— 少量借鉴

Obsidian：

借鉴：

- Metadata / Properties 思想

但不采用其插件体系。

GitButler：

借鉴：

- Change First
- Evolution 思想

关注：

“为什么变化”，而不是只保存最新状态。

---

# 3. 最终融合架构

```

```
             User

              ↓

      Personal AI Assistant

              ↓

        Agent Runtime

              ↓

    ┌─────────────────┐
    │                 │
Memory Module    Knowledge Module
    │                 │
    └────────┬────────┘
             ↓

          Node System

    ┌────────┼────────┐
    │        │        │
 Event    Decision  Task
 Memory   Knowledge Project

             ↓

    Markdown Source of Truth

             ↓

          Git History
```

```

---

# 4. 核心设计原则

## 数据原则

Markdown 是唯一真实数据。

数据库、索引、缓存均属于辅助层。

---

## 数据模型原则

Node 是系统核心。

Node =

```

Content
+
Properties
+
Relations
+
Source
+
History

```

---

## 演进原则

系统记录的不只是：

“现在是什么”。

还记录：

“为什么变成现在”。

---

## AI 原则

先做：

Single Assistant + Multiple Modules

不要过早引入 Multi-Agent。

未来模块可逐步演化为 Agent。

---

# 5. 最终方向

本项目不是：

- Chatbot
- Knowledge Base
- Note App
- Multi-Agent Framework

而是：

> 一个基于 Markdown、Node、Relation、Memory 和 Evolution 的个人 AI 多功能成长型助理。

它帮助用户：

记录过去 → 理解现在 → 辅助决策 → 规划未来。
```
