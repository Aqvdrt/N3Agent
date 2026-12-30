Part 2 -Overall Architecture

2.1 Architecture Overview

AI Assistant 采用分层架构（Layered Architecture）。

整个系统分为七层。

┌──────────────────────────────────────┐
│            Client Layer              │
├──────────────────────────────────────┤
│         Conversation Layer           │
├──────────────────────────────────────┤
│         Assistant Core Layer         │
├──────────────────────────────────────┤
│      Knowledge & Memory Layer        │
├──────────────────────────────────────┤
│          Storage Adapter Layer       │
├──────────────────────────────────────┤
│          Storage Implementation      │
├──────────────────────────────────────┤
│        External Service Layer        │
└──────────────────────────────────────┘

任何模块只能调用下一层。

禁止跨层依赖。

2.2 Design Principles

整个架构遵循以下原则。

Principle 1

Core First

整个系统围绕 Assistant Core 建立。

任何数据库。

任何模型。

任何框架。

都不能反向影响 Core。

Principle 2

Storage Independent

所有数据必须经过统一 Repository。

Core 不允许直接访问 SQLite。

Core 不允许直接访问 PostgreSQL。

Core 不允许直接访问 Markdown。

Principle 3

LLM Independent

Assistant Core 永远不知道：

GPT

Claude

Gemini

DeepSeek

GLM

Llama

任何模型。

Assistant Core 只知道：

Reasoning Service。

模型属于 Adapter。

Principle 4

Everything Is Replaceable

除了：

Assistant Core

Thinking Pipeline

LAKM

Constitution

其它全部允许替换。

2.3 Layer Definition
Layer 1

Client Layer

负责所有用户入口。

包括：

Web

Desktop

Mobile

CLI

WeChat

Telegram

Slack

未来任何入口。

职责：

接收用户输入。

展示 Assistant 回复。

不负责业务逻辑。

Layer 2

Conversation Layer

负责：

聊天上下文。

Session。

Conversation History。

Prompt Assembly。

Conversation 不保存长期知识。

Conversation 只是：

当前对话。

Layer 3

Assistant Core

整个系统唯一的大脑。

所有业务逻辑。

全部发生在这里。

Assistant Core 包括：

Conversation domain

Memory domain

Project domain

Journal domain

Knowledge domain

Planning domain

Decision domain

Research domain

Preference domain

Notification domain

Review domain

Assistant Core 不依赖：

SQLite

Markdown

LLM

Framework

任何具体实现。

Layer 4

Knowledge & Memory

负责：

长期知识。

长期记忆。

Timeline。

Project。

Journal。

Knowledge。

Decision。

Preference。

Memory。

LAKM 全部属于这一层。

Layer 5

Storage Adapter

统一 Repository Interface。

例如：

ProjectRepository

JournalRepository

KnowledgeRepository

PreferenceRepository

MemoryRepository

Storage Adapter 负责：

把统一接口。

转换成：

SQLite。

Markdown。

PostgreSQL。

Notion。

Obsidian。

Git。

未来任何存储。

Layer 6

Storage Implementation

真正的数据。

例如：

SQLite。

Markdown。

JSON。

PostgreSQL。

DuckDB。

Graph。

Storage 永远只是实现。

Layer 7

External Service

包括：

LLM

Search

OCR

Speech

Calendar

Email

Git

GitHub

MCP

任何第三方。

全部属于：

External。

2.4 Assistant Core

Assistant Core 是整个项目最高优先级。

所有功能。

必须经过 Core。

禁止：

Client 直接调用 Storage。

禁止：

Storage 调用 LLM。

禁止：

LLM 修改数据库。

Assistant Core 包括：

Conversation domain

负责：

聊天状态。

上下文。

Prompt。

Journal domain

负责：

所有事件记录。

任何聊天。

首先转换成：

Journal Event。

Project domain

负责：

Project。

Task。

Milestone。

Timeline。

Priority。

Risk。

Knowledge domain

负责：

长期知识。

知识分类。

知识检索。

知识关联。

Memory domain

负责：

长期记忆。

Preference。

Experience。

User Facts。

Memory 永远不是聊天记录。

Decision domain

负责：

记录：

为什么。

什么时候。

如何。

做出的决策。

未来：

能够追溯。

Planning domain

负责：

长期规划。

周计划。

月计划。

项目推进。

下一步建议。

Research domain

负责：

联网。

搜索。

事实验证。

资料整理。

Research 不直接回答用户。

Research 输出：

Evidence。

Assistant 再组织回答。

Preference domain

负责：

用户习惯。

语言。

表达方式。

工作方式。

提醒方式。

不断学习。

Notification domain

负责：

提醒。

日程。

Deadline。

Follow-up。

纪念日。

Review domain

负责：

每日复盘。

每周复盘。

项目复盘。

成长总结。

Review 永远基于：

Journal。

而不是聊天。

2.5 Request Lifecycle

用户发送消息。

Assistant 内部：

统一经过：

User

↓

Conversation

↓

Thinking Pipeline

↓

Assistant Core

↓

Repository

↓

LLM（必要时）

↓

Response

↓

Journal

↓

Storage

任何消息。

都必须：

经过：

Thinking Pipeline。

2.6 Assistant State

Assistant 永远只有四种状态。

Idle

Working

Waiting

Reviewing

Idle

等待用户。

同时：

后台整理。

索引。

项目检查。

新闻关注。

Working

正在处理任务。

包括：

Research。

Planning。

Knowledge。

Project。

Waiting

等待：

用户回复。

等待：

外部结果。

等待：

未来事件。

Reviewing

每天。

每周。

每月。

自动：

总结。

学习。

整理。

优化。

2.7 Module Dependency
Conversation

↓

Thinking Pipeline

↓

Assistant Core

↓

Repository

↓

Storage

任何模块。

禁止：

反向调用。

禁止：

循环依赖。

2.8 Architecture Rule

以下规则属于：

Architecture Freeze。

未经 RFC。

不得修改。

Assistant Core。

Thinking Pipeline。

LAKM。

Storage Interface。

Repository Interface。

Constitution。

Vision。

Design Philosophy。