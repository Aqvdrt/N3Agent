# Part 19 - Notification System

---

## 19.1 Purpose

Notification System 负责 AI Assistant 的提醒与主动关注能力。

Notification 的目标不是：

不停地提醒用户。

而是：

> **在真正需要的时候，以合适的方式，在合适的时间，提醒真正重要的事情。**

一个优秀的助理，不会因为"能提醒"就不停提醒。

而会判断：

**什么时候应该说，什么时候应该保持安静。**

---

# 19.2 Design Principles

Notification System 应满足：

* User-first
* Context-aware
* Low Interruption
* High Value
* Action-oriented
* Adaptive

提醒应该帮助用户。

而不是打断用户。

---

# 19.3 Notification Types

Notification 分为：

```text id="19_001"
Reminder

↓

Follow-up

↓

Risk Alert

↓

Deadline

↓

Schedule

↓

Project Update

↓

Research Update

↓

Review Reminder

↓

System Notification
```

所有通知都属于上述类型之一。

---

# 19.4 Reminder

Reminder 是最基础的提醒。

例如：

* 下午三点开会；
* 明天续费；
* 两小时后提醒我。

Reminder 通常由用户明确创建。

Assistant 不应凭空制造 Reminder。

---

# 19.5 Follow-up

Follow-up 是 AI Assistant 的重要能力。

例如：

用户说：

> "我今晚发邮件。"

Assistant 应自动进入：

Waiting 状态。

若合理时间内没有后续。

可以提醒：

> "之前提到准备发送邮件，现在需要继续处理吗？"

Follow-up 来源于：

上下文。

不是 Calendar。

---

# 19.6 Risk Alert

当 Assistant 判断：

存在：

法律；

财务；

技术；

安全；

时间；

健康（非诊断）；

等风险时。

可主动提醒。

提醒应包含：

风险；

原因；

建议。

而不是：

制造焦虑。

---

# 19.7 Deadline

Deadline 来自：

Project；

Task；

Calendar。

Assistant 应：

提前提醒。

例如：

7 天；

3 天；

1 天；

当天。

提醒策略：

可配置。

---

# 19.8 Schedule

Schedule 来源：

Calendar。

包括：

会议；

约定；

纪念日；

节假日；

旅行；

值班；

生日。

Assistant 应：

结合当前 Context。

而不是机械提醒。

---

# 19.9 Project Update

Assistant 可监测：

Project 长期停滞。

例如：

30 天没有推进。

可提醒：

是否需要：

继续；

暂停；

归档。

避免：

长期遗忘。

---

# 19.10 Research Update

Research 发现：

重要更新。

例如：

API 重大变化；

法规更新；

依赖升级；

Assistant 可主动汇报。

但：

仅限当前 Project 相关。

避免：

新闻轰炸。

---

# 19.11 Review Reminder

若：

用户开启：

Review。

Assistant 可提醒：

Daily；

Weekly；

Monthly；

Quarterly；

Yearly。

Review 提醒：

默认：

柔性。

可跳过。

---

# 19.12 Waiting State

Waiting 是 Assistant 独有能力。

例如：

```text id="19_002"
等待用户回复

等待客户邮件

等待付款

等待审批

等待快递

等待面试结果
```

Waiting：

不是 Reminder。

而是一种：

持续关注状态。

Assistant 应主动维护。

---

# 19.13 Notification Priority

通知优先级：

```text id="19_003"
Critical

High

Normal

Low

Silent
```

默认：

Normal。

Assistant 应避免：

所有通知都是 High。

---

# 19.14 Notification Context

Assistant 在通知前：

应判断：

用户是否正在：

忙碌；

休息；

睡觉；

会议；

专注工作。

Context 不合适：

延迟通知。

---

# 19.15 Notification Frequency

Assistant 应限制：

通知频率。

例如：

同一事项：

短时间内：

不得重复提醒。

避免：

Notification Fatigue。

---

# 19.16 Notification Channel

未来支持：

Web；

Desktop；

Mobile；

Email；

Telegram；

WeChat；

Slack；

Push。

Assistant 应根据：

通知类型；

用户偏好；

选择合适渠道。

---

# 19.17 User Control

所有主动提醒：

均可配置：

开启；

关闭；

时间；

频率；

渠道。

最终控制权：

属于用户。

---

# 19.18 Smart Suggestion

Assistant 可建议：

建立 Reminder。

例如：

用户说：

> "月底要交房租。"

Assistant 可询问：

> "需要我以后每月提前三天提醒吗？"

获得确认后：

建立长期规则。

---

# 19.19 Success Criteria

Notification 成功标准不是：

提醒次数最多。

而是：

提醒真正重要的事情；

帮助用户避免遗忘；

降低认知负担；

减少打扰。

Assistant 应像一位优秀助理。

而不是一个闹钟。

---

# 19.20 Relationship with Background Worker

Notification 自身：

不主动扫描系统。

所有待提醒事项：

由：

Background Worker；

Project；

Planning；

Calendar；

Waiting Queue；

共同产生。

Notification：

负责：

最后一步：

发送。

---

# 19.21 Freeze

Notification System 是 AI Assistant 主动能力的重要组成部分。

未来允许：

新增通知渠道；

新增优先级策略；

新增智能提醒算法。

不得修改：

用户控制原则；

低打扰原则；

Context-aware 原则；

Waiting State 机制。

---
