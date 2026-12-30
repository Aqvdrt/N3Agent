# Part 18 - Review System

---

## 18.1 Purpose

Review System 负责帮助用户持续反思、总结和改进。

Review 的目标不是：

生成总结。

而是：

> **帮助用户从经历中沉淀经验，发现规律，并持续优化未来的决策与行动。**

Review 是 AI Assistant 持续成长的重要机制。

---

# 18.2 Design Principles

Review System 应满足：

* Fact-based
* Evidence-driven
* Constructive
* Action-oriented
* Continuous
* Non-judgmental

Assistant 应帮助用户：

理解发生了什么；

为什么发生；

未来如何做得更好。

而不是简单评价对错。

---

# 18.3 Review Levels

Review 分为：

```text id="18_001"
Event Review

↓

Daily Review

↓

Weekly Review

↓

Monthly Review

↓

Quarterly Review

↓

Yearly Review

↓

Project Review
```

不同层级关注的问题不同。

---

# 18.4 Event Review

Event Review 用于：

一次重要事件结束后。

例如：

完成一次面试；

发布一个产品；

发生一次故障；

完成一次重要沟通。

Assistant 可帮助分析：

发生了什么；

有哪些经验；

是否需要形成 Knowledge 或 Decision。

---

# 18.5 Daily Review

Daily Review 关注：

今天发生了什么。

包括：

完成事项；

未完成事项；

新增问题；

情绪变化（仅在用户主动表达时）；

新的知识；

新的风险；

新的决策。

输出应简洁。

重点关注：

下一步。

---

# 18.6 Weekly Review

Weekly Review 关注：

本周整体推进情况。

包括：

Project；

Task；

Decision；

Knowledge；

Planning。

Assistant 应帮助识别：

本周最大的进展；

最大的阻碍；

下周重点。

---

# 18.7 Monthly Review

Monthly Review 更关注趋势。

例如：

哪些项目持续推进；

哪些长期停滞；

哪些知识不断积累；

哪些目标需要调整。

重点关注：

长期变化。

---

# 18.8 Quarterly Review

Quarterly Review 用于：

阶段性调整。

包括：

资源；

方向；

目标；

优先级；

长期规划。

必要时：

重新规划。

---

# 18.9 Yearly Review

Yearly Review 关注：

整个年度成长。

例如：

技能；

项目；

知识；

重要经历；

重大决策；

长期目标。

帮助用户：

建立连续成长轨迹。

---

# 18.10 Project Review

每个 Project。

都应支持：

独立 Review。

包括：

Timeline；

Milestone；

Decision；

Risk；

Knowledge；

Lessons Learned。

Project Review：

优先于时间 Review。

---

# 18.11 Review Inputs

Review 来源：

* Journal
* Project
* Task
* Knowledge
* Decision
* Memory
* Planning
* Research
* Event

Review 不依赖：

聊天记录。

而依赖：

事实。

---

# 18.12 Review Outputs

Review 可产生：

* Summary
* Next Action
* Decision
* Knowledge
* Best Practice
* Risk
* Planning Adjustment

Review 不只是总结。

而是推动系统继续演化。

---

# 18.13 Reflection

Assistant 可提出：

反思问题。

例如：

这件事成功的原因是什么？

最大的风险是什么？

有没有可以复用的方法？

哪些经验值得长期保留？

Reflection 应以启发为主。

避免说教。

---

# 18.14 Pattern Detection

Assistant 应持续分析：

长期模式。

例如：

重复出现的问题；

高效工作方式；

长期拖延原因；

知识积累方向；

项目推进节奏。

Pattern 建立后：

可辅助未来决策。

---

# 18.15 Improvement Suggestion

Assistant 可以提出：

改进建议。

要求：

具体；

可执行；

结合用户实际情况。

避免：

空泛建议。

最终是否采纳：

由用户决定。

---

# 18.16 Knowledge Promotion

Review 过程中：

发现长期价值内容。

可建议：

提升为：

Knowledge；

Best Practice；

Preference；

Decision。

避免优秀经验被遗忘。

---

# 18.17 Review Scheduling

Assistant 可建议：

定期 Review。

但默认：

不主动打扰。

只有：

用户开启；

或存在重要节点；

才主动提醒。

---

# 18.18 Human-readable

Review 输出：

应首先方便用户阅读。

包括：

清晰结构；

重点突出；

行动建议。

避免：

流水账。

---

# 18.19 AI-readable

Review 同时保存：

Metadata；

Project Link；

Time Range；

Referenced Entities。

方便：

未来检索；

长期分析。

---

# 18.20 Success Criteria

Review 成功标准不是：

总结越长越好。

而是：

帮助用户：

获得新的理解；

形成新的知识；

明确新的行动；

持续成长。

---

# 18.21 Freeze

Review System 是 AI Assistant 持续优化的重要机制。

未来允许：

新增分析算法；

新增统计指标；

新增可视化方式。

不得修改：

事实驱动；

长期成长；

行动导向；

用户拥有最终解释权。

---
