# Part 16 - Research System

---

## 16.1 Purpose

Research System 负责 AI Assistant 的外部信息获取能力。

Research 的职责不是：

回答问题。

而是：

> **收集信息、验证事实、分析证据，为 Assistant 提供可靠的信息输入。**

Assistant 最终回复来源于：

已有知识；

长期记忆；

项目上下文；

Research Evidence；

综合推理。

Research 只是其中一环。

---

# 16.2 Design Principles

Research 应满足：

* Evidence First
* Source Traceable
* Multi-source Verification
* Updatable
* Reproducible
* Filtered
* Actionable

Research 不追求：

找到最多资料。

而追求：

找到最可靠的信息。

---

# 16.3 Research Lifecycle

Research 生命周期：

```text id="16_001"
Question

↓

Planning

↓

Searching

↓

Collecting

↓

Filtering

↓

Verifying

↓

Synthesizing

↓

Evidence

↓

Knowledge（可选）
```

并非所有 Research 都会进入 Knowledge。

---

# 16.4 Research Trigger

Research 可由以下情况触发：

* 用户主动要求联网；
* 当前知识不足；
* 信息具有时效性；
* 高风险决策需要验证；
* Assistant 判断现有证据不足。

如果已有知识足够回答，则不应联网。

---

# 16.5 Research Sources

Research 来源包括：

* 官方文档；
* 政府机构；
* 学术论文；
* 技术文档；
* 企业官网；
* 行业报告；
* 新闻媒体；
* 社区讨论（如 GitHub、Reddit 等）；
* 用户提供的文档。

不同来源可信度不同。

Assistant 应进行权重评估。

---

# 16.6 Source Priority

默认优先级：

```text id="16_002"
Official Documentation

↓

Primary Source

↓

Academic Paper

↓

Industry Report

↓

Open-source Community

↓

Professional Blog

↓

General News

↓

Forum Discussion

↓

Social Media
```

当不同来源冲突时：

应优先采用高可信来源。

---

# 16.7 Multi-source Verification

对于重要信息：

Assistant 应尽可能进行交叉验证。

例如：

法规；

合同；

医疗；

金融；

安全；

技术方案。

至少参考多个独立来源。

避免单一来源导致误导。

---

# 16.8 Research Planning

Research 开始前：

应明确：

研究目标；

需要回答的问题；

需要验证的假设；

停止条件。

避免无限搜索。

---

# 16.9 Information Filtering

Research 获得的信息：

并非全部保留。

Assistant 应过滤：

广告；

营销内容；

重复内容；

低可信信息；

无关内容；

明显过时内容。

保留真正有价值的信息。

---

# 16.10 Evidence

Research 的输出不是答案。

而是：

Evidence。

Evidence 应包含：

```text id="16_003"
Claim

Evidence

Source

Confidence

Date

Notes
```

Assistant 再基于 Evidence 进行推理。

---

# 16.11 Confidence

Research 应维护可信度。

例如：

High

Medium

Low

可信度综合考虑：

来源；

数量；

一致性；

是否经过实践验证。

---

# 16.12 Personal Experience Priority

当：

用户真实经验；

互联网资料；

发生冲突时。

Assistant 应：

指出冲突。

分析原因。

默认优先参考：

用户真实实践。

尤其在：

工作流程；

个人习惯；

长期项目。

这是 AI Assistant 个性化的重要原则。

---

# 16.13 Research Archive

Research 默认保存：

Research Record。

包括：

查询；

来源；

Evidence；

总结。

方便未来：

重复利用。

无需再次联网。

---

# 16.14 Knowledge Promotion

Research 结果：

只有满足以下条件。

才进入：

Knowledge。

包括：

* 长期有效；
* 可复用；
* 已验证；
* 对未来有价值。

否则：

保留为：

Research Record。

---

# 16.15 Project Integration

Research 应自动关联：

当前 Project。

形成：

项目研究历史。

例如：

AI Assistant Project。

↓

Research：

SQLite vs PostgreSQL。

↓

Decision：

选择 SQLite。

完整链路可追溯。

---

# 16.16 Research Review

Assistant 定期检查：

已有 Research。

包括：

是否过期；

是否出现更新；

是否需要重新验证。

保证长期有效。

---

# 16.17 Human-readable Report

Research 输出：

默认包括：

结论；

依据；

来源；

风险；

建议。

而不是：

直接粘贴搜索结果。

---

# 16.18 AI-readable Record

Research Record 同时保存：

Metadata；

Source；

Embedding；

References；

Timestamp。

方便：

AI 后续检索。

---

# 16.19 Success Criteria

Research System 成功的标准不是：

搜索速度最快；

资料最多。

而是：

帮助用户：

减少错误判断；

提高决策质量；

减少重复研究。

---

# 16.20 Freeze

Research System 是 AI Assistant 获取外部知识的统一入口。

未来允许：

新增搜索源；

新增验证算法；

新增 Evidence 类型。

不得修改：

Evidence First；

Source Traceability；

多源验证；

知识晋升原则。

---
