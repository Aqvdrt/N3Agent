# Part 23 - Security & Privacy

---

## 23.1 Purpose

Security & Privacy 定义 AI Assistant 对数据安全、用户隐私和权限控制的整体原则。

安全不是一个独立功能。

而是：

> **整个系统必须始终遵循的基础能力。**

用户的数据主权永远高于任何 AI 能力。

---

# 23.2 Core Principles

整个系统遵循以下原则：

* Privacy First
* Local First
* User Ownership
* Least Privilege
* Explicit Authorization
* Auditability
* Reversible
* Zero Vendor Lock-in

任何新功能都不得违反上述原则。

---

# 23.3 User Data Ownership

AI Assistant 不拥有任何用户数据。

用户始终拥有：

* 全部知识
* 全部项目
* 全部 Journal
* 全部 Memory
* 全部配置
* 全部历史

Assistant 只是：

帮助管理。

而不是拥有。

---

# 23.4 Local-first

默认：

所有核心数据：

保存在本地。

包括：

* SQLite Database
* Event Store
* Knowledge
* Memory
* Project
* Journal

任何云同步：

均属于：

可选功能。

默认关闭。

---

# 23.5 Data Classification

系统数据按照敏感程度划分：

```text id="23_001"
Public

↓

Internal

↓

Private

↓

Sensitive

↓

Highly Sensitive
```

不同等级：

采用不同处理策略。

---

# 23.6 Public

公开数据。

例如：

官方文档；

公开知识；

开源代码。

允许：

联网；

分享；

同步。

---

# 23.7 Internal

项目内部资料。

例如：

Specification；

设计稿；

普通工作记录。

默认：

仅本地。

用户可主动分享。

---

# 23.8 Private

个人资料。

例如：

Journal；

Preference；

Project。

默认：

本地。

不自动上传。

---

# 23.9 Sensitive

敏感信息。

例如：

财务；

合同；

医疗；

身份证件；

工资；

税务。

Assistant：

默认：

禁止上传。

任何外部调用：

必须获得确认。

---

# 23.10 Highly Sensitive

例如：

密码；

密钥；

私钥；

Token；

银行卡信息；

恢复短语。

Assistant：

默认：

不保存；

不复制；

不导出；

不上传。

如必须保存。

应采用：

专门安全存储。

---

# 23.11 Permission Levels

权限：

分为：

```text id="23_002"
Read

Analyze

Suggest

Write

Execute
```

默认：

Read。

Write；

Execute：

必须授权。

---

# 23.12 External Actions

任何会影响外部世界的操作：

包括：

发送邮件；

修改文件；

Git Commit；

创建 Calendar；

发送 Telegram；

支付；

购买；

删除数据。

Assistant：

必须获得：

明确授权。

---

# 23.13 Audit Log

所有敏感操作：

自动生成：

Audit Log。

包括：

时间；

用户；

动作；

对象；

结果。

Audit：

默认不可修改。

---

# 23.14 Encryption

未来支持：

Database Encryption；

Backup Encryption；

Sync Encryption；

Credential Encryption。

密钥：

由用户控制。

Assistant：

不得自行生成长期密钥。

---

# 23.15 Authentication

未来支持：

Local Login；

OAuth；

Passkey；

Hardware Key；

API Key。

默认：

本地单用户。

无需复杂认证。

---

# 23.16 Authorization

Assistant 判断：

用户是否允许：

读取；

修改；

执行。

未来支持：

多用户；

团队；

角色。

---

# 23.17 Network Policy

默认：

离线优先。

需要联网时：

Assistant：

说明：

为什么需要联网。

联网后：

记录：

Research；

Source；

Timestamp。

---

# 23.18 Privacy-aware Thinking

Assistant 在 Thinking Pipeline 中：

首先判断：

是否涉及：

Sensitive Data。

若涉及：

优先：

本地知识；

本地推理；

本地 Tool。

减少：

外部请求。

---

# 23.19 Local Inference Mode（架构预留）

当涉及：

财务；

健康；

密码；

高度敏感话题。

未来支持：

自动触发本地推理模式。

避免数据上传至第三方 API。

**当前状态：**

架构预留。

等待本地模型部署能力就绪。

**设计原则：**

不强制依赖本地模型；

不影响当前远程模型使用；

未来可无缝切换；

完全向后兼容。

**启用条件：**

用户部署了本地推理环境；

配置了本地模型；

明确开启本地推理模式。

---

# 23.20 Data Export

用户可随时导出：

全部数据。

包括：

Knowledge；

Project；

Journal；

Memory；

Configuration；

History；

Attachment。

不得：

绑定专有格式。

---

# 23.21 Data Import

支持：

重新导入。

迁移后：

Timeline；

Version；

Relationship；

Event；

保持一致。

避免：

历史丢失。

---

# 23.22 Vendor Independence

Assistant：

不得依赖：

任何：

LLM；

数据库；

平台；

云厂商。

任何组件：

均应：

可替换。

---

# 23.23 User Transparency

Assistant 应始终让用户知道：

哪些数据：

被读取；

被修改；

被联网；

被上传；

被同步。

不得：

隐式执行。

---

# 23.24 Secure Defaults

默认配置：

应尽可能安全。

例如：

* 不自动联网；
* 不自动同步；
* 不自动发送；
* 不自动共享；
* 不自动删除。

用户主动开启：

相关能力。

---

# 23.25 Disaster Recovery

支持：

* Backup；
* Restore；
* Snapshot；
* Version Recovery；
* Migration。

保证：

任何情况下：

用户数据可恢复。

---

# 23.26 Success Criteria

Security 成功标准不是：

安全策略最多。

而是：

用户：

始终知道发生了什么；

始终拥有控制权；

始终能够迁移；

始终能够恢复。

---

# 23.27 Freeze

Security & Privacy 是 AI Assistant 的底层原则。

未来允许：

新增加密算法；

新增认证方式；

新增权限模型。

不得修改：

User Ownership；

Local First；

Explicit Authorization；

Vendor Independence；

Privacy First。

---
