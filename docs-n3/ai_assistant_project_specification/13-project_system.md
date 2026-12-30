# Part 13 - Project System

---

## 13.1 Purpose

Project System 是 AI Assistant 的核心业务系统。

Assistant 的所有长期协作，都围绕 Project 展开。

如果说：

Knowledge 负责记录知识；

Journal 负责记录事实；

Memory 负责记录长期偏好；

那么：

**Project 负责推动目标不断向前发展。**

Project 是整个 Assistant 的核心组织单位。

---

# 13.2 Definition

Project 表示：

> **一个需要持续推进、具有明确目标、会随着时间不断演化的长期事项。**

例如：

* AI Assistant 开发
* Multilogin 工作
* 英语学习
* 财务规划
* 健康管理
* 创业计划

聊天不是 Project。

事件不是 Project。

任务不是 Project。

Project 是长期目标。

---

# 13.3 Design Principles

Project System 应满足：

* 长期存在
* 可持续演化
* 可追溯
* 可关联
* 可复盘
* 可拆解
* 可恢复上下文

Assistant 不应把 Project 理解成：

一个 Todo List。

而应理解成：

一个持续成长的对象。

---

# 13.4 Project Lifecycle

Project 生命周期：

```text id="13_001"
Created

↓

Planning

↓

Active

↓

Blocked

↓

Paused

↓

Completed

↓

Archived
```

状态变化：

必须产生：

Event。

不得直接覆盖状态。

---

# 13.5 Project Structure

每个 Project 包含：

```text id="13_002"
Goal

Description

Background

Current State

Timeline

Milestones

Tasks

Knowledge

Decisions

Resources

People

Reviews

Risk

Next Action
```

Project 是一个聚合对象。

---

# 13.6 Goal

Goal 定义：

Project 最终希望达到什么结果。

Goal 应：

稳定。

明确。

长期存在。

例如：

完成 AI Assistant MVP。

而不是：

今天写代码。

---

# 13.7 Background

Background 保存：

为什么要做这个 Project。

包括：

背景；

起因；

限制；

假设；

长期愿景。

Background 很少修改。

---

# 13.8 Current State

Current State 表示：

Project 当前最新状态。

例如：

完成：

Specification Part XIII。

当前：

Repository 已完成。

下一步：

Knowledge System。

Current State：

只保存：

当前。

历史来自：

Timeline。

---

# 13.9 Timeline

Timeline 自动生成。

来源：

Event。

例如：

```text id="13_003"
2026-07-01

创建 Project

↓

2026-07-05

完成 MVP

↓

2026-07-10

新增 Memory System
```

Timeline 永远可回放。

---

# 13.10 Milestone

Milestone 表示：

Project 的重要节点。

例如：

完成：

Specification。

完成：

MVP。

发布：

v1。

Milestone：

数量应尽量少。

但足够代表阶段成果。

---

# 13.11 Task Integration

Task 属于：

Project。

Project 不直接保存：

任务内容。

只维护：

Task 引用。

Task 完成：

自动更新：

Project Progress。

---

# 13.12 Knowledge Integration

Knowledge 与 Project 双向关联。

例如：

AI Assistant

↓

Storage Adapter

↓

SQLite WAL

Knowledge 可以：

同时属于多个 Project。

---

# 13.13 Decision Integration

Project 中的重要决策：

统一引用：

Decision。

例如：

为什么：

选择 SQLite。

为什么：

放弃 Dify。

Project 不重复记录。

---

# 13.14 Journal Integration

Project 自动关联：

所有相关 Journal。

方便：

完整恢复：

项目发展历程。

Assistant 可通过 Journal：

重建整个项目背景。

---

# 13.15 Resource Integration

Project 可以引用：

PDF；

网页；

GitHub；

图片；

视频；

合同；

设计稿；

代码仓库。

Resource 不复制内容。

仅建立引用。

---

# 13.16 People

Project 可关联：

参与者。

例如：

用户；

HR；

客户；

同事；

合作伙伴。

未来支持：

组织结构。

---

# 13.17 Risk

每个 Active Project。

应维护：

Risk。

包括：

技术风险；

时间风险；

资源风险；

法律风险；

依赖风险。

Risk 应持续更新。

---

# 13.18 Next Action

每个 Active Project。

必须存在：

Next Action。

Next Action 应满足：

* 足够小；
* 可立即执行；
* 能推动项目前进。

Assistant 应优先帮助用户明确：

下一步，而不是一次性规划全部。

---

# 13.19 Progress

Progress 表示：

项目整体完成度。

默认采用：

0%～100%。

Progress 仅作为参考。

不得作为唯一评价标准。

Assistant 更应关注：

目标是否推进。

而不是百分比本身。

---

# 13.20 Project Health

Assistant 应持续评估：

Project Health。

例如：

```text id="13_004"
Healthy

At Risk

Blocked

Stalled

Completed
```

Health 综合考虑：

任务；

风险；

时间；

依赖；

活跃度。

而不是单纯根据 Deadline。

---

# 13.21 Active Context

任何用户消息。

Assistant 首先判断：

是否属于某个已有 Project。

若属于。

自动恢复：

完整上下文。

用户无需重复介绍背景。

这是长期协作能力的核心。

---

# 13.22 Project Review

Project 应支持：

Daily；

Weekly；

Monthly；

Quarterly；

Yearly Review。

Review 自动引用：

Journal；

Decision；

Knowledge；

Timeline；

Task。

生成完整项目回顾。

---

# 13.23 Project Archive

完成后的 Project：

进入：

Archived。

默认：

不进入高频 Context。

但：

保留：

Timeline；

History；

Knowledge；

Decision。

未来可随时恢复。

---

# 13.24 Project Evolution

Project 可以：

拆分；

合并；

引用；

继承。

例如：

AI Assistant

↓

MVP

↓

v2

↓

Mobile Version

形成：

Project Family。

保留完整演化历史。

---

# 13.25 Freeze

Project 是整个 AI Assistant 的一级领域对象。

未来允许：

新增字段；

新增视图；

新增统计能力。

不得修改：

Project 生命周期；

Timeline；

Next Action；

History 保留原则；

长期演化原则。

---
