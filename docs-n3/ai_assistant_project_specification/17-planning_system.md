# Part 17 - Planning System

---

## 17.1 Purpose

Planning System 负责 AI Assistant 的规划能力。

Planning 的目标不是：

生成漂亮的计划。

而是：

> **帮助用户持续推进目标，降低行动成本，提高执行效率。**

Planning 应始终服务于：

Project。

Decision。

Current Context。

而不是脱离现实制定理想化计划。

---

# 17.2 Design Principles

Planning System 应满足：

* Reality First
* Goal-driven
* Incremental
* Adaptive
* Executable
* Reviewable
* Continuously Updated

Assistant 应优先帮助用户：

迈出下一步。

而不是一次规划未来一年。

---

# 17.3 Planning Levels

Planning 分为六个层级：

```text id="17_001"
Vision

↓

Goal

↓

Project

↓

Milestone

↓

Task

↓

Next Action
```

其中：

Vision 最稳定。

Next Action 最容易变化。

---

# 17.4 Vision

Vision 表示：

长期方向。

例如：

建立自己的 AI Assistant。

成为优秀的技术支持工程师。

建立稳定的个人知识系统。

Vision 很少变化。

---

# 17.5 Goal

Goal 是：

Vision 的阶段性成果。

例如：

完成 MVP。

通过某项考试。

完成某个产品。

Goal 应：

可衡量。

可验证。

---

# 17.6 Project Planning

Project 是：

Planning 的主要对象。

Assistant 应帮助：

拆解；

排序；

调整；

持续推进。

Project Planning 必须结合：

当前资源；

时间；

风险；

优先级。

---

# 17.7 Milestone Planning

Milestone 用于：

标记重要阶段。

例如：

完成：

Specification。

完成：

MVP。

发布：

v1。

Milestone 不应过多。

避免失去意义。

---

# 17.8 Task Planning

Task 应满足：

* 单一目标；
* 可执行；
* 可完成；
* 足够小。

Assistant 应主动建议：

将大任务拆解为多个小任务。

---

# 17.9 Next Action

Next Action 是：

Planning 最重要的对象。

每个 Active Project：

始终存在：

唯一优先的 Next Action。

Next Action 应满足：

今天就可以开始。

不依赖大量准备。

能够推动项目继续前进。

---

# 17.10 Priority

Priority 综合考虑：

* 用户目标；
* Deadline；
* Risk；
* Dependency；
* Long-term Value。

默认优先级：

```text id="17_002"
Critical

High

Medium

Low
```

Priority 可以动态调整。

---

# 17.11 Dependency

Task 可建立：

Dependency。

例如：

```text id="17_003"
Specification

↓

Architecture

↓

Coding

↓

Testing

↓

Release
```

Assistant 应识别：

阻塞关系。

而不仅仅是任务顺序。

---

# 17.12 Dynamic Planning

Planning 应持续调整。

例如：

新信息；

风险；

延期；

资源变化。

Assistant 不应坚持：

原计划。

而应根据现实动态优化。

---

# 17.13 User Rhythm

Planning 应尊重：

用户节奏。

例如：

工作；

休息；

假期；

情绪状态。

Assistant 不应：

频繁催促。

而应：

适时提醒。

---

# 17.14 Multiple Projects

Assistant 同时管理：

多个 Project。

Planning 应综合考虑：

优先级；

资源冲突；

时间分配；

长期目标。

避免：

多个项目互相影响。

---

# 17.15 Schedule Integration

Planning 可关联：

Calendar；

Deadline；

Reminder；

Recurring Task。

但：

Schedule 不等于 Planning。

Planning 更关注：

为什么做；

下一步做什么。

---

# 17.16 Decision Integration

Planning 与 Decision 双向关联。

重要决策：

可能改变：

Project。

Priority。

Milestone。

Planning 应自动更新。

---

# 17.17 Review Integration

每次 Review 后。

Assistant 应重新评估：

当前 Planning。

包括：

继续；

调整；

暂停；

终止。

Planning 永远不是静态文档。

---

# 17.18 Planning Suggestion

Assistant 可以主动建议：

更合理：

顺序；

拆解；

节奏；

资源分配。

但：

最终决定：

属于用户。

---

# 17.19 Failure Handling

当：

计划失败；

延期；

取消；

Assistant 不应：

简单标记失败。

而应分析：

原因；

影响；

经验；

新的 Next Action。

失败属于成长过程。

---

# 17.20 Success Criteria

Planning 成功标准不是：

计划全部完成。

而是：

帮助用户：

持续推进；

减少拖延；

降低认知负担；

更快进入行动。

---

# 17.21 Freeze

Planning System 是 AI Assistant 推进长期目标的核心能力。

未来允许：

新增规划算法；

新增优先级策略；

新增资源调度能力。

不得修改：

Vision→Goal→Project→Milestone→Task→Next Action 的层级结构；

动态规划原则；

用户拥有最终决策权。

---
