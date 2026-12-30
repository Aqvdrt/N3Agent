# Part 27 - Initial Data Model & Database Schema

---

## 27.1 Purpose

Data Model 定义 AI Assistant 如何表示：

* 用户；
* 知识；
* 记忆；
* 项目；
* 事件；
* 决策；
* 时间线；
* 行动。

目标：

> **建立一个可以长期演进、可迁移、可追溯的数据基础，而不是一个只服务当前版本的数据库。**

---

# 27.2 Core Data Philosophy

AI Assistant 不应该把数据理解为：

"一堆表里的记录"

而应该理解为：

> **用户人生、知识和项目发展的连续状态。**

因此：

数据库只是存储方式。

真正的数据模型是：

Entity + Event + Relationship。

---

# 27.3 Fundamental Model

系统采用：

## Entity + Event Sourcing + Projection

三层结构。

```text id="27_001"
Entity

(当前状态)

↓

Event

(历史变化)

↓

Projection

(用于快速查询)
```

---

# 27.4 Why Event Sourcing

传统数据库：

例如：

Project 表：

| id | name         | status     |
| -- | ------------ | ---------- |
| 1  | AI Assistant | developing |

问题：

三个月后：

status 改变。

之前状态消失。

无法知道：

* 为什么变化；
* 什么时候变化；
* 谁决定；
* 过程是什么。

---

Event Sourcing：

保存：

所有变化。

例如：

```text id="27_002"
Project Created

↓

Architecture Designed

↓

Database Changed

↓

MVP Started

↓

Specification Updated
```

因此：

历史永远存在。

---

# 27.5 Entity Model

核心 Entity：

```text id="27_003"
User

Assistant

Project

Task

Knowledge

Memory

Decision

Journal

Event

Resource

Conversation
```

---

# 27.6 User Entity

表示：

用户本身。

示例：

```json
{
"id": "user_001",
"name": "User",
"language": "zh-CN",
"created_at": "2026-07-15"
}
```

---

# 27.7 Assistant Entity

表示：

AI Assistant 当前状态。

包括：

人格；

规则；

能力；

版本。

例如：

```json
{
"name":"AI Assistant",
"version":"0.1"
}
```

---

# 27.8 Project Entity

Project 表示：

长期目标。

不是任务集合。

例如：

"搭建 AI Assistant"

---

Project Schema：

```text id="27_004"
projects

id

title

description

status

priority

created_at

updated_at
```

---

但是：

Project 表：

只保存：

当前状态。

历史：

不在这里。

---

# 27.9 Project Event

真正记录：

项目变化。

例如：

```text id="27_005"
project_events


id

project_id

event_type

content

created_at

metadata
```

---

Example：

```json
{
"event_type":
"architecture_changed",

"content":
"Switch from Obsidian storage to hybrid model"
}
```

---

这样：

Project Timeline：

自动生成。

---

# 27.10 Task Entity

Task 表示：

具体行动。

Schema：

```text id="27_006"
tasks

id

project_id

title

status

priority

due_date

created_at
```

---

Task 状态变化：

通过：

Task Event。

记录。

---

# 27.11 Knowledge Entity

Knowledge 表示：

长期知识。

不是聊天记录。

例如：

"PayPal跨境收款经验"

---

Schema：

```text id="27_007"
knowledge_items

id

title

summary

content

category

importance

created_at

updated_at
```

---

# 27.12 Knowledge Version

知识也需要历史。

例如：

今天：

观点 A。

半年后：

观点 B。

不能覆盖。

---

结构：

```text id="27_008"
knowledge_versions


id

knowledge_id

content

created_at

change_reason
```

---

# 27.13 Memory Entity

Memory 与 Knowledge 不同。

Memory：

代表：

AI 对用户的长期理解。

例如：

用户喜欢：

简洁回答。

---

Schema：

```text id="27_009"
memory_items


id

type

content

confidence

source

created_at

last_used
```

---

# 27.14 Memory Types

第一版：

```text id="27_010"
Preference

Fact

Rule

Habit

Experience
```

---

# 27.15 Journal Entity

Journal：

记录：

每天发生的事情。

类似：

个人日志。

---

Schema：

```text id="27_011"
journal_entries


id

date

content

created_at
```

---

Journal 特点：

追加。

不修改。

---

# 27.16 Conversation Entity

保存：

聊天历史。

---

Schema：

```text id="27_012"
conversations


id

title

created_at


messages


id

conversation_id

role

content

timestamp
```

---

Conversation：

不是长期知识。

需要经过提炼。

---

# 27.17 Decision Entity

Decision：

记录：

重要选择。

例如：

"采用 SQLite + Markdown 架构"

---

Schema：

```text id="27_013"
decisions


id

topic

context

options

choice

reason

created_at
```

---

# 27.18 Event Entity

所有变化：

最终统一：

Event。

---

Schema：

```text id="27_014"
events


id

entity_type

entity_id

event_type

payload

timestamp
```

---

例如：

```json
{
"entity_type":"project",
"event_type":"updated"
}
```

---

# 27.19 Relationship Model

知识之间：

需要关联。

例如：

Project：

关联：

Knowledge。

Decision。

Task。

---

第一版：

使用：

relation table。

---

Schema：

```text id="27_015"
relationships


source_id

source_type

target_id

target_type

relation
```

---

Example：

```text
Project

↓

uses

↓

Knowledge
```

---

# 27.20 Metadata

所有核心对象：

支持 Metadata。

例如：

```json
{
"tags":[
"AI",
"architecture"
],

"visibility":
"private"
}
```

---

Metadata 用于：

搜索；

过滤；

扩展。

---

# 27.21 Markdown Storage Mapping

未来支持：

Markdown。

不是：

一个表一个文件。

而是：

Entity Instance 一个文件。

例如：

```text id="27_016"
knowledge/

 ├── paypal-cross-border.md

 ├── ai-memory-design.md


projects/

 ├── ai-assistant.md
```

---

每个文件：

对应一个实体。

---

# 27.22 Frontmatter

例如：

```markdown
---
type: project
id: project_ai_assistant
status: active
created: 2026-07-15
tags:
 - ai
 - assistant
---

# AI Assistant

内容
```

---

# 27.23 SQLite + Markdown Hybrid

MVP 推荐：

混合模式。

SQLite：

负责：

快速查询。

Markdown：

负责：

人类阅读；

版本管理；

迁移。

---

结构：

```text id="27_017"
SQLite

(metadata + index)

        +

Markdown

(full content)
```

---

# 27.24 Git Integration

Git 不负责：

业务数据。

Git 负责：

版本历史。

例如：

每天：

snapshot。

---

Git 记录：

```text id="27_018"
Before

↓

Change

↓

After
```

---

# 27.25 Data Flow Example

用户说：

"以后回答问题不要太长"

流程：

```text id="27_019"
Conversation

↓

Thinking Pipeline

↓

Memory Candidate

↓

User Confirm

↓

Memory Entity

↓

Event Created

↓

SQLite Update

↓

Markdown Export
```

---

# 27.26 Data Evolution Example

Project：

AI Assistant。

一年后：

查看：

```text id="27_020"
Current Project

+

Timeline

+

Decisions

+

Knowledge

+

Changes

```

可以完整回答：

"当初为什么这么设计？"

---

# 27.27 First Database Tables

MVP 最少：

```text id="27_021"
users

assistant_config

projects

project_events

tasks

knowledge_items

knowledge_versions

memory_items

journal_entries

conversations

messages

decisions

events

relationships
```

---

# 27.28 Freeze

Data Model 是整个系统最重要的基础。

未来可以：

更换：

SQLite；

PostgreSQL；

Graph Database；

Markdown；

Vector Database。

但是：

不能破坏：

Entity；

Event；

Relationship；

History。

---
