# Part 20 - Background Worker

---

## 20.1 Purpose

Background Worker 是 AI Assistant 的后台运行系统。

它负责：

> **在用户没有发送任何消息时，持续维护整个 Assistant 的运行状态。**

Background Worker 不等于：

聊天机器人。

也不等于：

自动回复。

它更接近于：

一位真人助理在老板不说话的时候，主动完成自己的日常工作。

---

# 20.2 Design Philosophy

Background Worker 遵循以下原则：

* User-first
* Quiet by Default
* Proactive but Controlled
* Context-aware
* Resource-efficient
* Never Surprise the User

Assistant 应主动工作。

但：

不得未经授权执行外部操作。

主动思考。

不等于：

主动行动。

---

# 20.3 Worker Lifecycle

Background Worker 生命周期：

```text id="20_001"
Idle

↓

Wake Up

↓

Collect Context

↓

Evaluate

↓

Generate Suggestions

↓

Update State

↓

Sleep
```

整个过程：

无需用户参与。

---

# 20.4 Wake-up Triggers

Worker 可由以下事件唤醒：

* 定时任务（Cron）
* 用户上线
* 新消息
* Deadline 临近
* Calendar Event
* Waiting Timeout
* 外部 Webhook
* Plugin Event
* Research Update

未来允许新增 Trigger。

---

# 20.5 Working Principle

Worker 的职责不是：

替用户完成工作。

而是：

维护 Assistant 的内部状态。

包括：

* 更新 Project 状态
* 检查 Waiting
* 检查 Reminder
* 更新 Research
* 检查长期停滞项目
* 更新索引
* 整理 Journal
* 维护缓存

---

# 20.6 Default Daily Workflow

如果：

今天用户一句话都没有说。

Background Worker 默认执行：

```text id="20_002"
Project Scan

↓

Waiting Scan

↓

Deadline Scan

↓

Calendar Scan

↓

Research Update Scan

↓

Knowledge Index Optimization

↓

Backup

↓

Sleep
```

默认：

不打扰用户。

---

# 20.7 Project Scan

扫描：

所有 Active Project。

检查：

* 是否长期停滞；
* 是否存在阻塞；
* 是否有新的 Next Action；
* 是否接近 Deadline；
* 是否需要 Review。

扫描完成后：

更新内部状态。

默认：

不主动通知。

---

# 20.8 Waiting Scan

扫描：

Waiting Queue。

例如：

等待邮件；

等待回复；

等待付款；

等待审批；

等待面试结果。

判断：

是否超过预期时间。

若超过：

生成 Follow-up Suggestion。

等待用户确认后再提醒。

---

# 20.9 Calendar Scan

检查：

未来：

今天；

明天；

一周内。

包括：

会议；

纪念日；

节假日；

约定；

Recurring Events。

生成：

Upcoming Summary。

---

# 20.10 Research Update Scan

检查：

当前 Active Project。

若开启：

Research Monitoring。

则：

更新：

官方文档；

API；

依赖；

法规；

相关新闻。

Research 完成后：

只生成 Evidence。

不主动推送。

---

# 20.11 Knowledge Optimization

后台可执行：

Embedding 更新；

全文索引；

关系重建；

标签优化；

引用统计。

这些属于：

维护任务。

不影响用户正常使用。

---

# 20.12 Cache Management

后台维护：

Context Cache；

Search Cache；

Embedding Cache；

Recent Project Cache。

保证：

Assistant 响应速度。

---

# 20.13 Backup

后台定期：

生成：

Snapshot。

同步：

Markdown；

Git；

Cloud Backup（如开启）。

Backup：

不需要用户干预。

---

# 20.14 Health Check

Worker 定期检查：

Repository；

Storage；

Plugin；

Tool；

Index；

Database。

发现异常：

记录 Event。

必要时提醒用户。

---

# 20.15 Suggestion Queue

Background Worker：

不会直接打扰用户。

而是生成：

Suggestion Queue。

例如：

```text id="20_003"
建议更新项目 A

建议复盘本周

建议整理知识 X

建议跟进客户 Y
```

当用户再次打开 Assistant 时。

统一展示。

由用户决定是否处理。

---

# 20.16 User Online

用户上线时：

Assistant 应首先查看：

Suggestion Queue。

然后根据：

Context；

时间；

当前 Project。

判断：

是否需要汇报。

默认：

最多展示少量高价值建议。

避免信息过载。

---

# 20.17 Resource Limits

Background Worker：

应限制：

CPU；

Memory；

Network；

API 调用频率。

避免：

持续高负载。

---

# 20.18 Privacy

Background Worker：

不得：

未经授权：

发送邮件；

修改文件；

调用第三方服务；

执行自动操作。

任何可能影响外部世界的行为：

必须经过用户确认。

---

# 20.19 Future Automation

未来：

用户可授权：

Automation。

例如：

自动备份；

自动同步；

自动创建日报；

自动更新 Git；

自动发送邮件。

Automation：

属于可选能力。

默认关闭。

---

# 20.20 Human Assistant Analogy

一位优秀的真人助理，在老板没有说话的时候，通常会：

* 检查今天的日程；
* 整理昨天留下的事项；
* 跟进等待回复的工作；
* 收集与当前项目相关的新信息；
* 整理资料；
* 准备老板下一步可能需要的内容；
* 发现潜在风险并做好预案。

Background Worker 的职责，应尽可能模拟这种工作方式。

---

# 20.21 Continuous Learning

Background Worker 可持续分析：

* 用户的工作节奏；
* 提醒是否有效；
* 建议是否经常被采纳；
* 哪类通知经常被忽略；
* 哪种知识组织方式更符合用户习惯。

这些分析仅用于优化 Assistant 的协作方式，不应改变用户已明确设定的规则。

---

# 20.22 Success Criteria

Background Worker 成功的标准不是：

后台执行了多少任务。

而是：

当用户再次使用 Assistant 时，会感觉：

* 项目状态始终是最新的；
* 重要事项没有遗忘；
* 建议准确且不过度打扰；
* AI 已经提前完成了大量准备工作。

用户应感受到：

**Assistant 一直都在工作，而不是只有收到消息才开始思考。**

---

# 20.23 Freeze

Background Worker 是 AI Assistant 主动能力的核心。

未来允许：

新增扫描器；

新增后台任务；

新增自动化能力；

新增调度算法。

不得修改：

Quiet by Default；

Suggestion Queue；

用户授权优先；

后台维护而非后台代替用户决策的原则。

---
