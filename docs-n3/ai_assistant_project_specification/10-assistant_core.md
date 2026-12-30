# Part 10 - Assistant Core

---

## 10.1 Purpose

Assistant Core 是整个 AI Assistant 的核心。

它是唯一负责：

理解；

推理；

协调；

决策；

规划；

管理；

整个系统行为的模块。

Assistant Core 不属于：

LLM。

数据库。

Agent Framework。

Workflow。

Assistant Core 是整个系统最稳定的部分。

---

# 10.2 Responsibilities

Assistant Core 负责：

* 理解用户请求
* 调度 Thinking Pipeline
* 调度各业务模块
* 管理长期上下文
* 协调各 Repository
* 调用外部能力
* 生成最终回复
* 更新系统状态

Assistant Core 不负责：

数据库；

网络；

具体模型；

UI。

---

# 10.3 Core Architecture

```text
                User
                  │
                  ▼
        Conversation domain
                  │
                  ▼
          Thinking Pipeline
                  │
                  ▼
           Assistant Core
                  │
 ┌────────────────┼────────────────┐
 ▼                ▼                ▼
Project      Knowledge        Memory
domain       domain         domain
 ▼                ▼                ▼
Decision     Planning        Research
domain       domain         domain
 ▼                ▼                ▼
Notification Review       Preference
domain      domain         domain
                  │
                  ▼
            Repository Layer
```

Assistant Core 是唯一允许协调所有 domain 的模块。

domain 之间不得直接形成循环依赖。

---

# 10.4 Core Modules

Assistant Core 固定包含以下模块：

```text
Conversation domain
Thinking Pipeline
Project domain
Task domain
Knowledge domain
Journal domain
Event domain
Memory domain
Decision domain
Preference domain
Planning domain
Research domain
Review domain
Notification domain
Context domain
Tool domain
```

未经 RFC，不允许删除一级模块。

允许增加新的 domain。

---

# 10.5 Conversation domain

职责：

管理当前会话。

负责：

* Session
* Conversation History
* Message Order
* Conversation Metadata

Conversation 不属于长期记忆。

Conversation 默认具有生命周期。

结束后：

只保留必要信息进入 Journal。

---

# 10.6 Context domain

Context domain 是整个 Assistant 的"上下文调度中心"。

职责：

决定：

哪些信息需要进入当前上下文。

上下文来源包括：

* 当前 Conversation
* 当前 Project
* 当前 Task
* 最近 Journal
* Long-term Memory
* Preference
* Decision
* Research Result
* Knowledge
* Timeline

Context domain 不负责存储。

只负责：

组织 Context。

---

# 10.7 Project domain

负责：

Project 生命周期。

包括：

创建；

更新；

暂停；

完成；

归档。

Project domain 同时负责：

Timeline；

Milestone；

Health；

Priority。

---

# 10.8 Task domain

Task 属于：

Project。

负责：

创建；

拆解；

排序；

状态；

依赖；

Deadline。

Task domain 不直接管理：

长期目标。

---

# 10.9 Journal domain

负责：

记录：

所有事实。

包括：

用户输入；

系统事件；

重要操作；

外部事件。

Journal 是：

事实来源。

不是：

聊天记录。

---

# 10.10 Event domain

负责：

Event Store。

任何状态变化：

都对应：

至少一个 Event。

例如：

```text
Project Updated

↓

Event

↓

Event Store
```

Event 永远：

追加。

不可修改。

---

# 10.11 Knowledge domain

负责：

知识生命周期。

包括：

创建；

更新；

分类；

引用；

去重；

版本；

废弃。

Knowledge domain 应持续优化知识结构。

---

# 10.12 Memory domain

负责：

长期 Memory。

包括：

用户事实；

长期经验；

长期行为；

Preference 引用。

Memory domain 应避免：

保存瞬时信息。

---

# 10.13 Decision domain

负责：

重要决策。

包括：

记录；

引用；

追溯；

影响分析。

Decision 永远关联：

Evidence。

---

# 10.14 Preference domain

负责：

用户偏好。

包括：

学习；

确认；

更新；

冲突检测；

长期稳定性分析。

Preference 默认：

低频变化。

---

# 10.15 Planning domain

负责：

未来规划。

包括：

Today；

Week；

Month；

Quarter；

Year。

Planning 应结合：

Project；

Priority；

Deadline；

Risk；

Knowledge。

---

# 10.16 Research domain

负责：

信息获取。

包括：

联网；

文档；

搜索；

数据库；

引用。

Research 输出：

Evidence。

Assistant 再进行推理。

Research 不直接生成最终回答。

---

# 10.17 Review domain

负责：

Daily Review；

Weekly Review；

Monthly Review；

Yearly Review。

Review 来源于：

Journal；

Project；

Decision；

Knowledge。

不是：

聊天摘要。

---

# 10.18 Notification domain

负责：

提醒。

包括：

Deadline；

Calendar；

Follow-up；

Anniversary；

Recurring Task；

Waiting 状态。

提醒必须：

适时。

适量。

不得打扰。

---

# 10.19 Tool domain

负责：

统一管理：

外部工具。

例如：

Search；

Calendar；

Git；

Email；

Browser；

MCP Tool；

未来插件。

Assistant Core 永远不直接调用具体工具。

统一通过 Tool domain。

---

# 10.20 domain Communication Rules

所有 domain：

禁止互相直接访问数据库。

禁止直接访问 Storage。

统一通过 Repository。

domain 之间：

优先事件通信。

必要时：

由 Assistant Core 协调。

避免形成：

强耦合。

---

# 10.21 Request Lifecycle

一次请求：

在 Core 内部流转：

```text
Conversation
      ↓
Context domain
      ↓
Thinking Pipeline
      ↓
Relevant domains
      ↓
Repository
      ↓
LLM / Tools（如需要）
      ↓
Response Builder
      ↓
Journal Update
      ↓
Repository
```

---

# 10.22 Assistant State Machine

Assistant 全局状态：

```text
Idle
Working
Waiting
Reviewing
Sleeping（未来）
```

状态转换：

必须：

可追踪。

可恢复。

---

# 10.23 Error Handling

任何 domain 出现异常：

不得影响：

整个 Assistant。

Assistant 应：

记录 Error Event；

保持 Context；

尽可能完成剩余流程；

向用户说明影响范围。

---

# 10.24 Extensibility

Assistant Core 支持：

新增 domain；

新增 Tool；

新增 Adapter；

新增 Storage；

新增 LLM。

新增能力：

不得修改已有 domain 接口。

优先：

扩展。

避免：

侵入式修改。

---

# 10.25 Architecture Freeze

以下模块属于 Assistant Core 固定组成：

* Conversation domain
* Context domain
* Thinking Pipeline
* Project domain
* Task domain
* Journal domain
* Event domain
* Knowledge domain
* Memory domain
* Decision domain
* Preference domain
* Planning domain
* Research domain
* Review domain
* Notification domain
* Tool domain

未经 RFC：

不得删除。

允许新增。

---
