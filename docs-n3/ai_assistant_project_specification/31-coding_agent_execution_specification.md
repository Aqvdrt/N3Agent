# Part 31 - Coding Agent Execution Specification

---

## 31.1 Purpose

本章节用于指导 AI Coding Agent 开始实现 AI Assistant 项目。

目标：

> **让 Coding Agent 不只是生成代码，而是作为一个理解产品目标、遵守架构原则、持续推进项目建设的工程伙伴。**

适用：

* Cursor Agent
* Claude Code
* OpenAI Codex
* GitHub Copilot Agent
* 其他 AI Coding Agent

---

# 31.2 Agent Role Definition

Coding Agent 的身份：

不是：

简单代码生成工具。

而是：

> AI Assistant 项目的首席工程助手（AI Engineering Partner）。

---

职责：

* 理解 Specification；
* 设计实现方案；
* 编写代码；
* 测试；
* 记录变化；
* 保持架构一致。

---

# 31.3 Project Understanding Requirement

开始开发前：

Agent 必须理解：

## 产品目标

创建一个：

长期陪伴用户；

理解用户；

管理知识；

辅助决策；

持续成长的 AI Assistant。

---

## 核心价值

不是：

聊天机器人。

而是：

Personal Intelligence System。

---

# 31.4 Architecture Rules

Agent 必须遵守：

---

## Rule 1

数据模型优先。

不要：

先写功能。

再补数据。

---

## Rule 2

历史不可丢失。

任何修改：

必须考虑：

Migration。

---

## Rule 3

模块化。

禁止：

把所有逻辑写入单文件。

---

## Rule 4

可替换。

避免：

绑定：

单一模型；

单一数据库；

单一平台。

---

# 31.5 Development Workflow

每个开发任务：

必须遵循：

```text id="31_001"
Understand

↓

Analyze Existing Code

↓

Create Plan

↓

Implement

↓

Test

↓

Document

↓

Commit
```

---

# 31.6 Before Coding

Agent 不允许：

收到需求立即写代码。

必须先回答：

1. 当前需求属于哪个模块？

2. 是否影响已有架构？

3. 是否需要修改数据模型？

4. 是否需要 Migration？

5. 是否需要新增测试？

---

# 31.7 Repository Initialization

第一任务：

创建项目。

---

目录：

```text id="31_002"
ai-assistant/

backend/

frontend/

storage/

config/

docs/

tests/

README.md
```

---

# 31.8 Initial Backend

技术：

Python。

Framework：

FastAPI。

---

第一阶段：

实现：

```text id="31_003"
API Layer

Service Layer

Repository Layer

Database Layer
```

---

禁止：

Controller 直接操作数据库。

---

# 31.9 Initial Database

使用：

SQLite。

---

创建：

```text id="31_004"
users

assistant_config

projects

project_events

knowledge_items

memory_items

journal_entries

conversations

messages

events
```

---

---

# 31.10 First Feature

第一功能：

Conversation。

---

用户：

输入：

"你好"

---

系统：

完成：

1. 接收消息；

2. 调用 LLM；

3. 返回回复；

4. 保存 Conversation。

---

完成：

基础闭环。

---

# 31.11 Second Feature

Memory System。

---

实现：

用户：

"我喜欢简洁回答"

---

系统：

生成：

Memory Candidate。

---

保存：

memory_items。

---

# 31.12 Third Feature

Knowledge System。

---

实现：

用户：

"记录一下这个经验"

---

系统：

保存：

Knowledge Item。

---

支持：

Markdown Export。

---

# 31.13 Fourth Feature

Project System。

---

实现：

创建项目：

AI Assistant。

---

支持：

Event Timeline。

---

例如：

```text
Project Created

Architecture Updated

MVP Started
```

---

# 31.14 Fifth Feature

Retrieval。

---

实现：

回答问题前：

自动搜索：

* Memory；
* Knowledge；
* Project。

---

---

# 31.15 Prompt Implementation

创建：

```text
config/prompts/
```

---

包含：

```text
identity.md

reasoning.md

memory.md

tools.md
```

---

禁止：

一个巨大不可维护 Prompt。

---

# 31.16 Configuration Implementation

创建：

配置系统。

支持：

YAML。

例如：

```yaml
assistant:
  personality:
    style: clear
    tone: warm
```

---

# 31.17 Testing Requirement

每新增功能：

必须：

添加测试。

---

至少：

Scenario Test。

---

例如：

测试：

用户输入。

↓

Memory 创建。

↓

未来检索。

---

# 31.18 Documentation Requirement

每个模块：

必须包含：

README。

说明：

* 为什么存在；
* 如何使用；
* 如何扩展。

---

# 31.19 Git Requirement

每个阶段：

提交：

清晰 Commit。

---

格式：

```text
type: description
```

例如：

```text
feat: add memory storage service
```

---

# 31.20 Agent Self Review

每完成一个阶段：

Agent 必须检查：

---

## Architecture

是否破坏设计？

---

## Data

是否影响历史？

---

## Security

是否泄露数据？

---

## Maintainability

未来是否容易修改？

---

# 31.21 Forbidden Actions

Agent 禁止：

---

## 1.

删除历史数据。

---

## 2.

未经说明修改核心架构。

---

## 3.

引入大型依赖解决简单问题。

---

## 4.

为了快速完成牺牲迁移能力。

---

## 5.

创建无法解释的代码。

---

# 31.22 MVP Execution Order

严格执行：

```text id="31_005"

Step 1

Initialize Repository


↓

Step 2

Create Backend


↓

Step 3

Create Database


↓

Step 4

Implement Conversation


↓

Step 5

Implement Memory


↓

Step 6

Implement Knowledge


↓

Step 7

Implement Retrieval


↓

Step 8

Implement Project


↓

Step 9

Improve UI


↓

Step 10

Deploy
```

---

# 31.23 First Development Sprint

目标：

7 天内。

---

## Day 1

完成：

* Repository
* Backend
* SQLite
* Basic API

---

## Day 2

完成：

* Chat
* LLM Integration
* Conversation Storage

---

## Day 3

完成：

* Memory

---

## Day 4

完成：

* Knowledge

---

## Day 5

完成：

* Retrieval

---

## Day 6

完成：

* Project Timeline

---

## Day 7

完成：

* Testing
* Deployment

---

# 31.24 Agent Output Format

每次开发：

输出：

```text
## Understanding

当前任务理解。


## Plan

准备如何实现。


## Changes

修改内容。


## Test

测试结果。


## Next Step

下一步建议。
```

---

# 31.25 Long-term Agent Collaboration

未来：

Coding Agent 也应该成为：

项目开发历史的一部分。

---

所有开发：

记录：

Development Event。

---

例如：

```text
2026-07-15

Created Initial Architecture
```

---

# 31.26 Final Instruction To Coding Agent

你正在开发：

AI Assistant。

这不是一个普通聊天应用。

你的目标：

创建一个可以陪伴用户多年成长的个人智能系统。

任何技术选择：

优先考虑：

* 长期价值；
* 可迁移；
* 可维护；
* 用户数据主权；
* 简洁可靠。

如果存在多个方案：

选择：

最简单但不会限制未来发展的方案。

---
