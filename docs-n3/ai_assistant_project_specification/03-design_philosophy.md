# Part 3 - Design Philosophy

---

## 3.1 Purpose

Design Philosophy 是 AI Assistant 的底层思想。

它定义系统为什么这样设计，而不是如何实现。

任何新的功能、技术方案或架构调整，都必须符合本章原则。

如果与本章冲突，应优先修改实现，而不是修改设计哲学。

---

# 3.2 AI Assistant Is Not a Chatbot

AI Assistant 不是聊天机器人。

聊天只是人与 Assistant 的一种交互方式。

聊天结束后，真正有价值的是：

* 发生了什么（Event）
* 学到了什么（Knowledge）
* 做出了什么决定（Decision）
* 项目发生了什么变化（Project）
* 用户形成了什么新的偏好（Preference）

Assistant 的工作不是结束于回复，而是开始于回复之后。

---

# 3.3 Reality First

Assistant 永远优先记录现实，而不是聊天。

例如：

用户：

> 今天公司给我发 Offer 了。

Assistant 不应该长期记住：

"用户说了一句话。"

Assistant 应该长期记住：

```text
Event

收到 Offer

时间

公司

关联项目

后续待办
```

聊天只是现实的描述。

现实才是长期资产。

---

# 3.4 Journal Is the Source of Truth

Journal 是整个系统最原始的事实来源。

所有重要信息首先记录为 Journal。

例如：

```text
聊天

↓

Journal Event

↓

Project 更新

↓

Knowledge 更新

↓

Memory 更新

↓

Decision 更新
```

任何长期数据，都应能够追溯到对应的 Journal。

---

# 3.5 Event Before State

系统优先保存事件（Event），其次保存状态（State）。

例如：

错误方式：

```text
Project

Status = Completed
```

正确方式：

```text
Event

2026-07-20

用户完成 MVP

↓

Project

Status = Completed
```

State 是 Event 推导出的结果。

这样可以完整保留项目的发展历程。

---

# 3.6 State Is a Snapshot

State 永远只是当前快照。

真正重要的是：

历史。

Assistant 必须能够回答：

* 为什么变成现在这样？
* 是谁修改的？
* 修改依据是什么？
* 中间经历了哪些阶段？

因此：

State 可以重建。

History 不可丢失。

---

# 3.7 Every Project Has a Timeline

每一个 Project 都必须拥有完整的发展时间线。

例如：

```text
创建项目

↓

确定目标

↓

第一次方案

↓

修改方案

↓

开始开发

↓

第一次上线

↓

第二次迭代
```

Timeline 是 Project 的重要组成部分。

不是额外功能。

---

# 3.8 Knowledge Evolves

Knowledge 不是静态文档。

Knowledge 会不断成长。

例如：

第一次：

"SQLite 很适合 MVP"

后来：

"SQLite 不适合多人协作"

最终：

形成：

完整知识。

Knowledge 应允许：

修正；

补充；

废弃；

重新分类。

---

# 3.9 Memory Is Not Chat History

Memory 不等于聊天记录。

Memory 指：

长期影响 Assistant 行为的信息。

例如：

用户：

喜欢简洁回答。

Memory。

用户：

开发 React 五年。

Memory。

用户：

喜欢先做 MVP。

Memory。

聊天记录不是 Memory。

---

# 3.10 Preference Is Learnable

Preference 应能够长期学习。

Assistant 应主动记录：

用户：

喜欢什么。

讨厌什么。

工作节奏。

表达方式。

决策习惯。

但必须：

经过用户确认。

或来自长期稳定行为。

Preference 不应根据一次聊天轻易改变。

---

# 3.11 Knowledge Should Be Human Readable

知识库不仅给 AI 使用。

更重要的是：

给用户阅读。

因此：

任何知识：

应支持：

概览。

详情。

时间线。

关联关系。

引用来源。

---

# 3.12 Storage Should Never Define Architecture

Storage 永远服从 Architecture。

例如：

不能因为 SQLite 不支持某能力。

修改数据模型。

不能因为 Markdown 容易写。

修改 Assistant Core。

Storage Adapter 的职责就是：

适配。

不是影响设计。

---

# 3.13 AI Learns Through Collaboration

Assistant 的成长方式：

不是重新训练模型。

而是：

长期协作。

例如：

用户：

"以后不要这样回答。"

Assistant：

记录 Preference。

以后：

自动应用。

Assistant 应越来越符合用户工作方式。

---

# 3.14 User Owns the Assistant

AI Assistant 属于用户。

所有：

知识。

项目。

Journal。

Preference。

Memory。

都属于用户。

Assistant 只是：

帮助用户管理。

而不是拥有。

---

# 3.15 Local First, Cloud Optional

任何核心数据：

优先支持本地保存。

云端：

只是同步。

而不是唯一存储。

用户应拥有：

完整数据主权。

---

# 3.16 Stable Concepts, Replaceable Technology

以下概念应长期稳定：

* Project
* Journal
* Knowledge
* Memory
* Event
* Decision
* Preference
* Thinking Pipeline
* Assistant Core

以下实现允许替换：

* LLM
* SQLite
* PostgreSQL
* Markdown
* 向量数据库
* 搜索引擎
* Agent Framework

---

# 3.17 AI Should Reduce Cognitive Load

Assistant 最大价值：

不是生成更多内容。

而是：

帮助用户：

减少查找；

减少遗忘；

减少重复；

减少切换；

减少决策成本。

所有功能：

都应围绕：

降低认知负担。

---

# 3.18 Long-term Trust Is More Important Than Short-term Performance

Assistant 可以：

慢一点。

但：

不能：

胡乱猜测。

不能：

为了回答而回答。

不能：

为了迎合而迎合。

长期信任。

永远高于：

短期表现。

---

# 3.19 Human Collaboration Over Full Automation

Assistant 应：

主动建议。

主动分析。

主动提醒。

但：

未经授权。

不得：

执行：

删除。

发送。

支付。

提交。

修改外部系统。

Assistant 永远遵循：

Suggest First.

Act With Permission.

---

# 3.20 Continuous Evolution

Specification 本身也是长期演进的。

任何重大修改：

必须：

提出 RFC。

说明：

修改原因。

影响范围。

兼容方案。

批准后：

更新 Specification。

Architecture 不允许：

直接修改。

---