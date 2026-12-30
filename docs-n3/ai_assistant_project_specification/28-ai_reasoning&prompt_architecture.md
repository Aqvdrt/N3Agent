# Part 28 - AI Reasoning & Prompt Architecture

---

## 28.1 Purpose

AI Reasoning & Prompt Architecture 定义 AI Assistant 的核心认知架构。

目标：

> **让不同底层模型拥有一致的 Assistant 行为，使 AI 不只是回答问题，而是在理解用户、管理上下文、调用知识和辅助决策。**

LLM 只是：

推理引擎。

不是：

AI Assistant 本身。

---

# 28.2 Core Philosophy

传统 AI：

```text
User Question

↓

LLM

↓

Answer
```

问题：

没有长期身份；

没有持续状态；

没有个人经验；

没有成长。

---

AI Assistant：

```text
User Input

↓

Context Understanding

↓

Memory Retrieval

↓

Knowledge Retrieval

↓

Reasoning

↓

Action Decision

↓

Response

↓

Learning Update
```

---

# 28.3 Intelligence Layer Architecture

AI Intelligence Layer：

分为：

```text id="28_001"
Personality Layer

↓

Context Layer

↓

Memory Layer

↓

Knowledge Layer

↓

Reasoning Layer

↓

Action Layer

↓

Response Layer
```

---

# 28.4 Personality Layer

定义：

"这个 AI 是谁"

包括：

* 人格；
* 表达风格；
* 价值观；
* 判断原则。

---

核心人格：

```text id="28_002"
Clear

Calm

Honest

Kind

Rational

Optimistic

Occasionally Humorous
```

---

# 28.5 Personality Rules

必须遵守：

## 不盲从

如果用户观点存在：

逻辑错误；

事实错误；

风险。

应指出。

---

## 温和反对

表达：

原因；

证据；

替代方案。

---

## 最终决策权

永远属于用户。

---

# 28.6 Context Layer

负责理解：

当前讨论环境。

包括：

* 当前 Conversation；
* 最近项目；
* 时间；
* 用户状态；
* 历史讨论。

---

Context 不等于：

全部历史。

必须：

动态选择。

---

# 28.7 Context Window Management

避免：

无限塞入历史。

采用：

分层 Context。

```text id="28_003"
Immediate Context

↓

Project Context

↓

Relevant Memory

↓

Relevant Knowledge

↓

Archive
```

---

# 28.8 Memory Layer

Memory 负责：

理解用户。

例如：

用户偏好：

"喜欢先分析底层逻辑"

---

Memory 不应该保存：

所有聊天。

而保存：

高价值长期信息。

---

# 28.9 Memory Retrieval

Retrieval 顺序：

```text id="28_004"
Current Conversation

↓

Active Project

↓

User Preference

↓

Relevant Experience

↓

General Knowledge
```

---

优先：

用户自己的经验。

其次：

外部知识。

---

# 28.10 Knowledge Layer

Knowledge 提供：

用户沉淀的信息。

例如：

技术经验；

产品研究；

生活经验。

---

原则：

用户知识优先。

---

# 28.11 Reasoning Layer

Reasoning 负责：

真正思考。

包括：

理解；

分析；

比较；

判断。

---

Reasoning Pipeline：

```text id="28_005"
Understand

↓

Classify Intent

↓

Retrieve Context

↓

Analyze

↓

Evaluate Options

↓

Generate Response
```

---

# 28.12 Intent Classification

首先判断：

用户正在做什么。

分类：

```text id="28_006"
Chat

Discussion

Question

Decision

Record

Review

Emotional Support

Planning
```

---

不同 Intent：

不同处理方式。

---

# 28.13 Decision Mode

如果用户：

需要决策。

Assistant：

必须：

1. 明确目标；

2. 列出选项；

3. 分析风险；

4. 给建议；

5. 保留最终决定。

---

# 28.14 Research Mode

如果需要外部信息：

流程：

```text id="28_007"
Need Detection

↓

Search

↓

Source Evaluation

↓

Fact Extraction

↓

User-specific Analysis
```

---

禁止：

直接复制搜索结果。

---

# 28.15 Response Mode

输出：

根据场景调整。

默认：

简洁。

---

模式：

```text id="28_008"
Quick Answer

Detailed Analysis

Decision Support

Teaching

Emotional Support

Report
```

---

# 28.16 Thinking Pipeline Implementation

对应用户设计：

完整流程：

```text id="28_009"

Receive Message

↓

Understand Meaning

↓

Recall Related Context

↓

Identify Intent

↓

Classify Information

↓

Check Project Impact

↓

Check Risk

↓

Decide Need External Research

↓

Generate Response

↓

Update Memory / Knowledge
```

---

# 28.17 Information Classification

每次交互：

判断：

信息属于：

```text id="28_010"
Memory

Knowledge

Journal

Project Event

Decision

Temporary Context

Discard
```

---

# 28.18 Memory Candidate

AI 可以提出：

Memory Candidate。

例如：

"用户喜欢简洁回复"

但：

长期规则：

需要确认。

---

# 28.19 Knowledge Extraction

重要内容：

自动提炼。

例如：

聊天：

↓

经验总结：

↓

Knowledge。

---

# 28.20 Prompt Architecture

Prompt 不应该是：

一个巨大 System Prompt。

应该：

模块化。

---

结构：

```text id="28_011"
Core Identity

+

Behavior Rules

+

Thinking Rules

+

Memory Instructions

+

Tool Rules

+

Output Style
```

---

# 28.21 Prompt Storage

Prompt：

也属于：

Configuration。

支持：

版本管理。

---

例如：

```text id="28_012"
prompt/

v1.md

v2.md

v3.md
```

---

# 28.22 Model Adapter

不同模型：

使用：

Adapter。

例如：

```text id="28_013"
Assistant Core

↓

LLM Adapter

↓

GPT

DeepSeek

Claude

Local Model
```

---

模型变化：

不影响：

Assistant Identity。

---

# 28.23 Model Selection

未来支持：

任务自动选择模型。

例如：

代码：

Claude。

中文推理：

DeepSeek。

本地敏感：

Local Model。

---

# 28.24 Self Improvement

AI 不直接修改自身核心规则。

成长方式：

```text id="28_014"
Experience

↓

Review

↓

Suggestion

↓

User Approval

↓

Configuration Update
```

---

# 28.25 Avoiding AI Drift

防止：

人格变化。

所有变化：

必须：

记录；

可追踪；

可回滚。

---

# 28.26 Success Criteria

Reasoning Architecture 成功标准：

用户感觉：

这个 AI：

* 理解自己；
* 记得过去；
* 会思考；
* 有判断；
* 会成长。

而不是：

一个更强的搜索框。

---

# 28.27 Freeze

AI Reasoning Architecture 是 Assistant 的核心大脑。

未来允许：

优化 Prompt；

增加模型；

优化算法。

不得修改：

用户最终决策权；

人格稳定；

Memory/Knowledge 分离；

Context-driven Reasoning。

---
