# Part 24 - Configuration System

---

## 24.1 Purpose

Configuration System 负责管理 AI Assistant 的长期运行规则、行为偏好、系统参数和用户自定义设置。

Configuration 的目标是：

> **一次配置，长期生效；通过配置塑造 Assistant，而不是每次对话重新解释。**

---

# 24.2 Design Principles

Configuration 应满足：

* Declarative
* Versioned
* Human-readable
* Machine-readable
* Portable
* Overrideable
* Backward Compatible

配置应该描述：

"Assistant 应该如何工作"

而不是：

"Assistant 这一次应该怎么回答。"

---

# 24.3 Configuration Layers

系统配置采用分层结构：

```text id="24_001"
System Config

↓

Assistant Config

↓

User Config

↓

Project Config

↓

Session Override
```

优先级：

Session > Project > User > Assistant > System

---

# 24.4 System Config

系统级配置。

例如：

数据库；

默认路径；

日志；

运行环境；

安全策略。

通常：

由部署者设置。

---

# 24.5 Assistant Config

定义：

AI Assistant 的基础行为。

例如：

人格；

表达方式；

思考原则；

工作流程。

例如：

```yaml
assistant:
  name: AI Assistant
  personality:
    style: clear
    tone: warm
    humor: occasional
```

---

# 24.6 User Config

定义：

用户长期偏好。

例如：

回答长度；

语言；

工作方式；

提醒习惯。

例如：

```yaml
user:
  language: zh-CN
  response:
    default_length: concise
```

---

# 24.7 Project Config

每个 Project：

可以拥有独立配置。

例如：

技术项目：

偏向：

代码；

架构；

详细分析。

财务项目：

偏向：

风险；

数据；

合规。

---

# 24.8 Session Override

临时覆盖。

例如：

用户说：

"这次详细解释。"

只影响：

当前 Session。

不会改变长期 Preference。

---

# 24.9 Personality Configuration

Assistant 人格配置：

包括：

* 表达风格；
* 价值观；
* 判断原则；
* 沟通方式。

---

# 24.10 Core Personality

默认人格：

```text id="24_002"
Clear

Calm

Honest

Kind

Rational

Optimistic

Occasionally Humorous
```

---

# 24.11 Decision Style

Assistant 决策风格：

包括：

* 是否主动提出建议；
* 是否指出风险；
* 是否提供多个方案；
* 是否给推荐。

例如：

```yaml
decision:
  challenge_user: true
  final_decision_owner: user
```

---

# 24.12 Thinking Configuration

定义：

Thinking Pipeline 行为。

例如：

是否：

自动检查上下文；

是否：

生成风险提醒；

是否：

建议保存 Memory。

---

# 24.13 Memory Configuration

定义：

Memory 策略。

例如：

哪些信息需要确认；

哪些信息可以自动记录；

敏感信息规则。

---

# 24.14 Knowledge Configuration

定义：

知识管理方式。

例如：

分类；

标签；

索引；

Embedding。

---

# 24.15 Notification Configuration

定义：

提醒规则。

例如：

```yaml
notification:
  quiet_hours:
    start: 23:00
    end: 08:00
  max_daily_notifications: 5
```

---

# 24.16 Privacy Configuration

定义：

隐私规则。

例如：

```yaml
privacy:
  sensitive_data:
    external_api: false
```

---

# 24.17 Privacy Rule Learning

Configuration System 应支持隐私规则的自动学习机制。

当用户对隐私相关问题做出答复后。

系统应：

记录用户的偏好。

形成隐私规则。

未来自动应用。

例如：

第一次涉及金额。

Assistant 询问："这条信息涉及金额，你希望我记录还是只口头讨论？"

用户回答："只口头讨论。"

系统记录：

```yaml
privacy:
  rules:
    - pattern: "涉及金额"
      action: "discussion_only"
```

之后再次涉及金额。

系统自动应用规则。

不再询问。

学习规则优先级：

用户明确告知 > 长期行为模式 > 默认规则。

用户可随时：

查看；

修改；

删除已学习的隐私规则。

---

# 24.18 Model Configuration

定义：

LLM 使用策略。

例如：

```yaml
models:
  reasoning:
    provider: deepseek
  coding:
    provider: claude
```

未来支持：

动态模型选择。

---

# 24.19 Tool Configuration

定义：

Tool 使用权限。

例如：

```yaml
tools:
  email:
    permission: confirm
  browser:
    permission: allowed
```

---

# 24.20 Configuration Version

所有 Configuration：

支持版本。

例如：

```text id="24_003"
v1

↓

v2

↓

v3
```

修改：

产生 Change Event。

方便：

回滚。

---

# 24.21 Configuration Migration

系统升级时：

自动迁移配置。

例如：

旧：

```yaml
reminder_level
```

新：

```yaml
notification.priority
```

Migration：

保持兼容。

---

# 24.22 Configuration Storage

配置支持：

多种存储：

```text id="24_004"
YAML

JSON

SQLite

Environment Variables
```

默认：

人类可读格式。

---

# 24.23 Configuration UI

未来提供：

可视化设置界面。

包括：

人格设置；

隐私设置；

提醒设置；

模型设置；

工具权限。

---

# 24.24 User Feedback Loop

用户反馈：

例如：

"以后不要这么提醒我"

可以自动生成：

Configuration Suggestion。

但：

修改长期配置前：

需要确认。

---

# 24.25 Configuration Export

用户可以导出：

完整 Assistant 配置。

用于：

迁移；

备份；

分享；

恢复。

---

# 24.26 Configuration Import

支持：

导入配置。

例如：

新设备。

新部署。

新环境。

导入后：

保持：

Assistant 行为一致。

---

# 24.27 Success Criteria

Configuration 成功标准：

用户只需要：

设置一次。

之后：

Assistant 自动遵守。

而不是：

每次聊天重新训练。

---

# 24.28 Freeze

Configuration System 是 Assistant 个性化和长期稳定性的基础。

未来允许：

新增配置项；

新增 UI；

新增策略。

不得修改：

分层配置原则；

版本机制；

用户最终控制权。

---
