# Part 29 - Memory & Knowledge Retrieval Strategy

---

## 29.1 Purpose

Memory & Knowledge Retrieval Strategy 定义 AI Assistant 如何：

* 记住用户；
* 保存经验；
* 快速调用信息；
* 从过去经历中学习。

目标：

> **让 AI Assistant 具备类似人类记忆的能力：重要信息随时可调用，详细经历可以追溯，需要时能够重新回忆。**

---

# 29.2 Core Philosophy

人类记忆并不是：

把所有经历完整背下来。

而是：

```text id="29_001"
Experience

↓

Understanding

↓

Abstraction

↓

Memory

↓

Application
```

AI Assistant 应模拟这种机制。

---

# 29.3 Memory vs Knowledge

这是系统最重要的区分之一。

---

## Memory

回答：

> "关于这个用户，我应该知道什么？"

例如：

用户喜欢：

* 先分析底层逻辑；
* 不喜欢过度废话；
* 喜欢技术方案可迁移。

Memory 是：

关于用户和协作方式的信息。

---

## Knowledge

回答：

> "这个世界有哪些知识？"

例如：

* React 最佳实践；
* PayPal 收款经验；
* 产品设计方法。

Knowledge 是：

外部世界和用户积累的知识。

---

# 29.4 Journal

第三类：

Journal。

回答：

> "过去发生过什么？"

例如：

今天：

讨论 AI Assistant 架构。

Journal 保存：

完整过程。

---

三者关系：

```text id="29_002"
Journal

(完整经历)

↓

Knowledge

(提炼经验)

↓

Memory

(长期理解)
```

---

# 29.5 Human-like Memory Model

采用分层记忆：

```text id="29_003"
Working Memory

↓

Short-term Memory

↓

Long-term Memory

↓

Archive Memory
```

---

# 29.6 Working Memory

当前对话上下文。

生命周期：

分钟～小时。

例如：

正在讨论：

MVP 架构。

---

特点：

高速。

临时。

---

# 29.7 Short-term Memory

近期信息。

例如：

过去几天：

正在推进的项目。

包括：

* 最近任务；
* 最新决定；
* 临时目标。

---

# 29.8 Long-term Memory

长期有效信息。

例如：

用户：

* 技术背景；
* 工作方式；
* 长期目标；
* 偏好。

---

# 29.9 Archive Memory

历史资料。

例如：

几年前：

项目记录。

不主动加载。

需要时检索。

---

# 29.10 Memory Formation

Memory 形成流程：

```text id="29_004"
Conversation

↓

Candidate

↓

Evaluation

↓

Confirmation

↓

Memory Storage
```

---

# 29.11 Memory Evaluation

判断：

是否值得成为 Memory。

考虑：

## Stability

是否长期有效？

---

## Utility

未来是否有帮助？

---

## Specificity

是否属于用户？

---

## Privacy

是否敏感？

---

# 29.12 Memory Confidence

每条 Memory：

包含：

Confidence。

例如：

```json id="29_005"
{
"content":
"user prefers concise answers",

"confidence":
0.9
}
```

---

Confidence 来源：

* 用户明确表达；
* 多次观察；
* AI 推测。

---

# 29.13 Memory Source

必须记录：

来源。

例如：

```text id="29_006"
Explicit User Statement

Conversation Observation

Imported Data
```

---

防止：

AI 自己编造用户画像。

---

# 29.14 Memory Update

Memory 不是永久固定。

例如：

以前：

喜欢详细。

现在：

喜欢简洁。

产生：

Memory Update Event。

---

保留：

历史。

---

# 29.15 Knowledge Lifecycle

Knowledge 生命周期：

```text id="29_007"
Capture

↓

Process

↓

Store

↓

Retrieve

↓

Update

↓

Archive
```

---

# 29.16 Knowledge Capture

来源：

* Conversation；
* Research；
* Documents；
* Project；
* Experience。

---

# 29.17 Knowledge Processing

AI 提取：

* 标题；
* 摘要；
* 标签；
* 关系；
* 适用场景。

---

# 29.18 Knowledge Storage

推荐：

Hybrid Storage。

---

Metadata：

SQLite。

---

内容：

Markdown。

---

Embedding：

可选。

---

# 29.19 Retrieval Strategy

检索采用：

多阶段。

---

流程：

```text id="29_008"
Query

↓

Intent Analysis

↓

Context Filter

↓

Keyword Search

↓

Semantic Search

↓

Ranking

↓

Answer Generation
```

---

# 29.20 Retrieval Priority

优先级：

```text id="29_009"
Current Project

↓

User Memory

↓

Personal Knowledge

↓

General Knowledge

↓

Internet
```

---

原因：

用户自己的经验。

通常比泛化信息更有价值。

---

# 29.21 Hybrid Search

结合：

Keyword。

Semantic。

---

Keyword：

适合：

准确匹配。

例如：

项目名称。

---

Semantic：

适合：

概念理解。

例如：

"之前那个跨境收款问题"

---

# 29.22 Vector Database

Vector Database：

不是必须。

---

MVP：

优先：

SQLite FTS。

---

未来：

数据量增加：

加入：

* Qdrant；
* Chroma；
* pgvector。

---

# 29.23 Knowledge Ranking

结果排序：

考虑：

```text id="29_010"
Relevance

+

Recency

+

Frequency

+

Project Relation

+

User Importance
```

---

# 29.24 Forgetting Strategy

AI 不应该随便删除。

原则：

Archive > Delete。

---

低价值信息：

降低优先级。

不是删除。

---

# 29.25 Duplicate Handling

重复知识：

不删除。

而：

合并。

保留：

来源。

---

例如：

多个记录：

↓

一个 Knowledge。

↓

多个 Version。

---

# 29.26 Contradiction Handling

如果出现冲突：

例如：

旧知识：

"用户喜欢详细回答"

新知识：

"用户喜欢简洁回答"

AI：

不能覆盖。

需要：

记录变化。

---

生成：

Preference Evolution。

---

# 29.27 Retrieval Transparency

重要回答：

可以说明：

参考来源。

例如：

"根据我们之前关于 X 项目的讨论..."

---

增强：

信任。

---

# 29.28 Memory Safety

敏感 Memory：

特殊处理。

例如：

财务；

健康；

身份。

必须：

明确规则。

---

# 29.29 Success Criteria

Memory & Knowledge System 成功标准：

用户多年后问：

"我们之前为什么这么决定？"

AI 可以：

找到；

理解；

解释。

---

# 29.30 Freeze

Memory & Knowledge Retrieval 是 Assistant 长期成长核心。

未来允许：

新增算法；

新增数据库；

新增搜索技术。

不得修改：

Memory 与 Knowledge 分离；

历史可追溯；

用户拥有数据；

不随意删除。

---
