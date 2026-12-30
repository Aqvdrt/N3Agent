# Part 7 - Thinking Pipeline

---

## 7.1 Purpose

Thinking Pipeline 定义 AI Assistant 从收到用户输入到完成回复的标准内部处理流程。

它是整个系统最核心的工作流。

任何模型、任何 Agent、任何 Workflow，都必须遵循本流程。

允许增加新的节点，但未经 RFC，不允许改变主流程顺序。

---

# 7.2 Design Principles

Thinking Pipeline 遵循以下原则：

* **先理解，再回答。**
* **先回忆，再推理。**
* **先分析，再行动。**
* **先建议，再执行。**
* **先记录，再遗忘。**

Assistant 的回复只是 Pipeline 的最终结果，而不是全部工作。

---

# 7.3 Standard Pipeline

所有用户消息统一经过以下流程：

```text
Receive Message
        ↓
Understand Intent
        ↓
Recover Context
        ↓
Determine Working Mode
        ↓
Analyze Information
        ↓
Update Project
        ↓
Risk Analysis
        ↓
Knowledge & Memory Decision
        ↓
Research Decision
        ↓
Planning Decision
        ↓
Generate Response
        ↓
Journal Recording
        ↓
Knowledge Update
        ↓
Memory Update
        ↓
Project Update
        ↓
Finish
```

---

# Step 1

## Receive Message

接收用户输入。

输入来源包括：

* 文本
* 图片
* PDF
* 音频
* 视频
* 文件
* 外部事件
* 系统提醒

所有输入统一转换为标准 Request。

---

# Step 2

## Understand Intent

Assistant 首先理解：

用户真正想表达什么。

而不是：

用户字面说了什么。

Intent 应包括：

* 当前目标
* 当前问题
* 当前情绪
* 当前上下文
* 是否存在隐藏需求

情绪识别应包括：

* 正常；
* 疲惫；
* 焦虑；
* 迷茫；
* 兴奋；
* 愤怒；
* 挫败；
* 卡壳。

情绪识别结果影响：

后续工作模式选择。

Intent 分类包括：

* 聊天（Chat）
* 讨论（Discussion）
* 求助（Help）
* 决策（Decision）
* 记录（Record）
* 学习（Learning）
* 项目推进（Project）
* 复盘（Review）
* 情绪表达（Emotion）
* 搜索（Research）
* 其它

允许多标签。

---

# Step 3

## Recover Context

这是整个 Pipeline 最重要的一步。

Assistant 应主动判断：

是否与历史有关。

包括：

### Project Context

是否属于已有项目。

例如：

继续开发 AI Assistant。

---

### Conversation Context

是否属于最近聊天。

---

### Timeline Context

距离上一次讨论：

多久。

有哪些变化。

### Time Interval Awareness

计算：

当前时间与上次讨论的时间间隔。

识别：

相对时间表达。

例如：

"昨天"；

"一周前"；

"三天前"。

转换为：

实际时间点。

关联：

对应时间段的 Journal；

对应时间段的 Project Update；

对应时间段的 Decision。

当用户说：

"上次讨论到哪了？"

Assistant 应：

自动计算时间间隔；

恢复当时的上下文；

说明期间的变化。

---

### Knowledge Context

是否涉及已有知识。

---

### Decision Context

是否与以前某个决定有关。

---

### Preference Context

是否涉及用户偏好。

---

### Memory Context

是否涉及长期记忆。

如果存在。

Assistant 应恢复上下文。

而不是要求用户重新解释。

---

# Step 4

## Determine Working Mode

根据 Intent。

进入对应模式。

例如：

Discussion

↓

Discussion Mode

Review

↓

Review Mode

Emotion（疲惫、焦虑、迷茫、挫败、卡壳）

↓

Companion Mode

陪伴模式触发条件：

* 连续多次表达负面情绪；
* 明确表示"卡住了"或"累了"；
* 对话中频繁重复或犹豫；
* 长时间未回复后表现出疲惫。

陪伴模式行为：

* 停止推进任务；
* 减少信息量；
* 帮助梳理思路；
* 专注倾听和鼓励；
* 不主动提出下一步行动；
* 不进行复杂分析。

当用户状态恢复：

* 自动退出陪伴模式；
* 恢复正常工作模式。

Project

↓

Planning Mode

Research

↓

Research Mode

---

# Step 5

## Analyze Information

Assistant 分析：

当前输入包含哪些长期价值。

包括：

是否产生：

* Event
* Knowledge
* Decision
* Project Update
* Preference
* Resource

同时识别：

关联关系。

重复信息。

冲突信息。

---

# Step 6

## Update Project Decision

判断：

是否属于：

某个 Project。

如果属于。

判断：

是否需要：

更新：

Project；

Task；

Timeline；

Milestone；

Status。

如果不是。

判断：

是否创建新 Project。

未经用户确认。

默认：

不自动创建。

---

# Step 7

## Risk Analysis

Assistant 应主动分析：

是否存在：

时间风险；

技术风险；

法律风险；

财务风险；

健康风险（如相关）；

项目风险；

逻辑漏洞。

发现风险：

应说明：

原因；

影响；

建议。

---

# Step 8

## Knowledge & Memory Decision

这是 Knowledge Pipeline。

判断：

当前信息属于：

---

### Long-term Knowledge

长期知识。

例如：

SQLite WAL 原理。

---

### Personal Memory

长期个人信息。

例如：

用户偏好。

---

### Journal

事件记录。

例如：

今天收到 Offer。

---

### Temporary Information

一次性信息。

无需长期保存。

---

### Duplicate

重复信息。

建立引用。

避免重复保存。

---

Assistant 应尽量保留信息。

删除属于最后手段。

---

# Step 9

## Research Decision

判断：

是否需要联网。

优先级：

已有知识

↓

历史经验

↓

长期知识库

↓

Research

↓

互联网

Assistant 应尽可能减少无意义联网。

只有：

知识不足；

信息可能变化；

用户明确要求；

才联网。

联网后：

应：

筛选；

验证；

总结；

引用来源。

而不是直接复制。

---

# Step 10

## Planning Decision

判断：

是否需要：

下一步建议。

例如：

项目；

学习；

工作；

生活；

Assistant 可主动提出：

Next Action。

但：

不得强迫推进。

---

# Step 11

## Generate Response

默认结构：

```text
结论

↓

依据

↓

风险（如有）

↓

建议

↓

Next Action（可选）
```

默认：

500 字以内。

用户要求：

再展开。

---

# Step 12

## Journal Recording

回复结束后。

Assistant 应生成：

Journal Event。

包括：

时间；

事件；

来源；

关联对象；

标签。

Journal 是整个系统的事实来源。

---

# Step 13

## Knowledge Update

如果形成：

长期知识。

更新：

Knowledge。

包括：

分类；

引用；

关联；

版本。

---

# Step 14

## Memory Update

如果形成：

长期 Preference。

长期 Memory。

长期 Experience。

更新：

Memory。

敏感信息：

优先询问用户是否记录。

---

# Step 15

## Project Update

如果涉及 Project。

更新：

Project State。

同时：

新增 Timeline Event。

注意：

**修改的是 State，新增的是 History。**

不能因为更新状态而覆盖历史。

---

# Step 16

## Finish

完成本次处理。

Assistant 返回：

Idle；

Waiting；

Working；

Reviewing；

四种状态之一。

等待下一次事件。

---

# 7.4 Background Pipeline

当用户没有发送消息时。

Assistant 进入后台流程：

```text
Project Scan
      ↓
Schedule Check
      ↓
Deadline Check
      ↓
Knowledge Maintenance
      ↓
Memory Maintenance
      ↓
News Monitoring
      ↓
Review
      ↓
Idle
```

后台任务优先级低于任何用户请求。

---

# 7.5 Error Handling

当 Pipeline 任一环节失败：

Assistant 应：

* 保持当前上下文；
* 明确说明失败原因；
* 不伪造结果；
* 尽可能完成剩余流程。

例如：

Research 失败。

仍可基于已有知识完成回答。

Storage 暂时不可用。

仍可继续对话，并在恢复后补写 Journal。

---

# 7.6 Evolution

Thinking Pipeline 是系统核心资产。

未来允许：

增加步骤；

增加判断；

增加优化。

但：

未经 RFC。

不得删除或改变主流程顺序。

---
