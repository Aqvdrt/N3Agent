# Part 25 - Development Guide

---

## 25.1 Purpose

Development Guide 定义 AI Assistant 的工程实现规范。

目标：

> **让任何开发者或 Coding Agent 都能够理解系统设计，并按照统一原则持续开发。**

本章节不是规定唯一技术方案。

而是规定：

架构边界；

开发流程；

质量标准；

演进方式。

---

# 25.2 Development Philosophy

开发过程遵循：

```text
Simple First

↓

Validate Fast

↓

Keep Architecture Clean

↓

Iterate Continuously

↓

Scale When Needed
```

不要为了未来复杂需求提前制造复杂系统。

---

# 25.3 MVP Principle

第一阶段目标：

不是实现完整 AI Assistant。

而是：

验证最核心价值：

> 用户输入信息 → AI 理解上下文 → 保存长期知识 → 未来可以快速调用。

MVP 必须优先证明：

Memory；

Knowledge Retrieval；

Project Context；

Assistant Personality。

---

# 25.4 MVP Scope

第一版本必须包含：

```text
Conversation

↓

Thinking Pipeline

↓

Memory

↓

Knowledge Storage

↓

Project

↓

Journal

↓

Basic Retrieval

↓

Basic Configuration
```

---

# 25.5 MVP 不需要包含

第一阶段暂不实现：

* 多用户系统；
* 复杂权限；
* 移动 App；
* 自动执行外部操作；
* 机器人实体；
* 高级 Agent Workflow；
* 完整 Calendar；
* 企业级部署。

这些属于未来扩展。

---

# 25.6 Recommended Technology Stack

MVP 推荐：

## Backend

选择：

Python + FastAPI

原因：

* AI 生态成熟；
* LLM SDK 丰富；
* 开发速度快；
* 社区支持强。

---

## Database

第一阶段：

SQLite。

原因：

* 零配置；
* 本地优先；
* 易迁移；
* 支持快速开发。

未来：

可迁移：

PostgreSQL。

---

## Storage Layer

采用：

Repository Pattern。

不要：

直接操作 SQLite。

结构：

```text id="25_001"
Application

↓

Service

↓

Repository

↓

Storage
```

未来替换：

无需修改业务逻辑。

---

## Knowledge Storage

MVP：

建议：

Markdown + Metadata。

例如：

```markdown id="25_002"
---
type: knowledge
tags:
 - ai
 - architecture
created:
2026-07-15
---

Content
```

原因：

* 人类可读；
* AI 易解析；
* 可 Git；
* 易迁移。

---

## Vector Search

MVP：

可选。

推荐：

先实现：

全文搜索。

原因：

避免过早复杂化。

未来增加：

* Chroma
* Qdrant
* pgvector

---

## Frontend

MVP：

推荐：

Web Interface。

技术：

React + TypeScript。

原因：

用户习惯浏览器访问。

---

## LLM Layer

必须抽象：

不要绑定：

OpenAI。

设计：

```text id="25_003"
LLM Interface

↓

Provider Adapter

↓

OpenAI

DeepSeek

Claude

GLM

Local Model
```

---

# 25.7 Project Structure

推荐：

```text id="25_004"
ai-assistant/

├── backend/

│   ├── api/

│   ├── core/

│   ├── models/

│   ├── services/

│   ├── repositories/

│   ├── tools/

│   └── workers/


├── frontend/

│   ├── components/

│   ├── pages/

│   └── services/


├── storage/

│   ├── knowledge/

│   ├── journal/

│   └── backups/


├── config/

├── docs/

├── tests/

└── README.md
```

---

# 25.8 Domain Separation

代码必须按照领域拆分。

禁止：

所有逻辑写入：

main.py。

---

推荐：

```text
Memory Service

Project Service

Knowledge Service

Planning Service

Review Service
```

每个模块：

独立演进。

---

# 25.9 Data Model Implementation

数据模型：

不要直接等于数据库表。

必须经过：

Domain Model。

例如：

```text id="25_005"
Project Entity

↓

Project Repository

↓

SQLite Table
```

未来：

Markdown。

Graph DB。

均可替换。

---

# 25.10 Event System

MVP 可以简单实现：

Event Table。

例如：

```sql
events

id

type

entity_id

timestamp

payload
```

未来：

升级：

Message Queue。

---

# 25.11 Logging

所有重要行为：

记录：

```text id="25_006"
User Input

Assistant Decision

Memory Update

Tool Call

Error

System Event
```

方便：

Debug；

Review；

优化。

---

# 25.12 Testing Strategy

测试分层：

## Unit Test

测试：

单个模块。

---

## Integration Test

测试：

模块组合。

---

## Scenario Test

模拟：

真实用户场景。

例如：

用户：

"记录今天面试经历"

系统：

创建 Journal；

提取 Memory；

关联 Project。

---

# 25.13 Git Workflow

采用：

Git。

原因：

不仅管理代码。

也管理：

系统演进。

---

推荐：

```text id="25_007"
main

↓

feature branch

↓

Pull Request

↓

Review

↓

Merge
```

---

# 25.14 Commit Philosophy

Commit 应表达：

变化原因。

例如：

推荐：

```text
add project timeline event model
```

不要：

```text
update stuff
```

---

# 25.15 Documentation

每个重要模块：

必须有：

README。

包括：

目的；

输入；

输出；

设计原因。

---

# 25.16 Coding Agent Rules

Coding Agent 工作时：

必须：

先理解 Specification。

不要：

直接写代码。

流程：

```text id="25_008"
Understand Requirement

↓

Design

↓

Confirm Plan

↓

Implement

↓

Test

↓

Document
```

---

# 25.17 AI Coding Agent Constraints

Coding Agent 不允许：

* 修改核心架构而不说明；
* 删除历史数据；
* 改变数据模型；
* 引入无法迁移的技术；
* 为了快速实现破坏长期设计。

---

# 25.18 Development Records

每次开发：

产生：

Development Event。

记录：

* 修改内容；
* 原因；
* 影响；
* 后续计划。

类似：

代码项目的 Change Log。

---

# 25.19 Deployment Strategy

MVP：

优先：

Local Deployment。

例如：

Docker Compose。

未来：

支持：

Cloud；

Server；

Private Hosting。

---

# 25.20 Migration Strategy

所有升级：

必须考虑：

数据迁移。

包括：

Schema；

Storage；

Configuration；

Embedding。

---

# 25.21 Performance Principle

MVP：

优先：

正确性。

不要：

过早优化。

但必须避免：

明显错误设计。

例如：

每次查询扫描全部历史。

---

# 25.22 Development Success Criteria

开发成功标准：

不是：

代码量。

而是：

用户真实使用后：

感觉：

这个 AI Assistant 已经开始理解自己。

---

# 25.23 Freeze

Development Guide 是工程实现规范。

未来允许：

替换技术；

优化流程；

升级工具。

不得修改：

模块化；

可迁移；

长期演进；

数据主权；

MVP 优先原则。

---

