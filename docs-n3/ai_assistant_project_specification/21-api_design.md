# Part 21 - API Design

---

## 21.1 Purpose

API Design 定义 AI Assistant 内部模块与外部应用之间的统一通信规范。

API 的目标不是：

暴露数据库。

而是：

> **以稳定、一致、可扩展的接口，为不同客户端和工具提供统一能力。**

无论未来接入：

* Web
* Desktop
* Mobile
* WeChat
* Telegram
* CLI
* IDE
* MCP
* 第三方 Agent

都应通过统一 API。

---

# 21.2 Design Principles

API 应遵循：

* API First
* Resource-oriented
* Stable Contract
* Version Compatible
* Idempotent
* Stateless（默认）
* Extensible

客户端不应依赖数据库结构。

只能依赖 API Contract。

---

# 21.3 API Layers

整个 API 分为三层：

```text id="21_001"
Client

↓

Application API

↓

Domain Service

↓

Repository
```

Client 永远不会直接访问：

Repository。

---

# 21.4 API Categories

API 分为：

```text id="21_002"
Conversation API

Project API

Task API

Knowledge API

Memory API

Journal API

Decision API

Planning API

Review API

Research API

Notification API

System API

Tool API
```

每个领域拥有独立接口。

---

# 21.5 Conversation API

负责：

用户与 Assistant 的交互。

包括：

发送消息；

获取回复；

恢复上下文；

切换会话。

Conversation API：

永远是用户入口。

---

# 21.6 Project API

支持：

创建；

更新；

查询；

归档；

恢复；

搜索；

获取 Timeline；

获取 Health；

获取 Next Action。

---

# 21.7 Knowledge API

支持：

创建；

搜索；

更新；

引用；

建立关联；

查看 History；

查看 Related Knowledge。

---

# 21.8 Memory API

支持：

读取；

确认；

修改；

删除；

查询来源；

查看 Evidence。

敏感 Memory：

需要权限确认。

---

# 21.9 Journal API

支持：

记录；

查询；

按时间浏览；

按 Project 浏览；

按标签浏览；

导出。

Journal 默认只追加。

---

# 21.10 Research API

支持：

发起研究；

查看 Evidence；

查看 Source；

保存 Research Record；

提升为 Knowledge。

Research API 不直接生成 Assistant 回复。

---

# 21.11 Review API

支持：

Daily；

Weekly；

Monthly；

Project Review；

获取历史 Review；

生成新的 Review。

---

# 21.12 Planning API

支持：

读取：

Vision；

Goal；

Project；

Milestone；

Task；

Next Action。

支持：

动态调整 Planning。

---

# 21.13 Notification API

支持：

创建；

取消；

暂停；

恢复；

修改；

查看 Waiting；

查看 Suggestion Queue。

---

# 21.14 System API

提供：

系统状态；

版本；

配置；

健康检查；

索引状态；

后台 Worker 状态。

仅管理员可访问部分接口。

---

# 21.15 Tool API

所有工具：

统一通过：

Tool API。

例如：

Browser；

Search；

Calendar；

Git；

Email；

MCP。

Assistant Core 不直接依赖具体工具实现。

---

# 21.16 Event-driven API

API 调用：

可产生 Event。

例如：

```text id="21_003"
Update Project

↓

Project Updated Event

↓

Timeline

↓

Review

↓

Notification
```

事件用于：

解耦系统。

---

# 21.17 Versioning

API 应支持：

版本管理。

例如：

```text id="21_004"
/api/v1/

/api/v2/
```

新版本：

不得破坏旧接口。

保证长期兼容。

---

# 21.18 Authentication

未来支持：

API Key；

OAuth；

Local Token；

MCP Authentication。

默认：

本地部署无需复杂认证。

公网部署：

必须启用认证。

---

# 21.19 Error Handling

所有 API：

统一错误结构。

包括：

错误码；

错误类型；

原因；

建议；

Trace ID。

方便：

调试；

日志；

排查。

---

# 21.20 Rate Limit

未来支持：

Rate Limit。

避免：

无限循环；

误调用；

恶意请求；

资源耗尽。

---

# 21.21 Streaming

Conversation API：

支持：

Streaming Response。

Assistant 可边思考边输出。

同时支持：

普通 Response。

---

# 21.22 Batch API

支持：

批量：

查询；

更新；

导入；

导出。

提高：

同步效率。

---

# 21.23 API Documentation

所有 API：

必须自动生成：

Documentation。

包括：

Request；

Response；

Example；

Error；

Version。

保证：

开发体验。

---

# 21.24 Success Criteria

API 成功标准不是：

接口数量最多。

而是：

长期稳定；

一致；

易扩展；

任何 Client 都可方便接入。

---

# 21.25 Freeze

API Design 是 AI Assistant 对外能力的统一标准。

未来允许：

新增接口；

新增参数；

新增版本。

不得修改：

统一 Contract；

事件驱动；

版本兼容；

Client 与 Domain 解耦原则。

---
