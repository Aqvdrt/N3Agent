# Part 22 - Plugin & Tool Architecture (MCP)

---

## 22.1 Purpose

Plugin & Tool Architecture 定义 AI Assistant 如何与外部世界交互。

Assistant 的能力不仅来自 LLM，还来自各种工具（Tools）和插件（Plugins）。

本章节的目标是：

> **建立一个模型无关、工具无关、厂商无关的统一工具架构。**

无论未来使用：

* MCP（Model Context Protocol）
* OpenAI Tools
* Anthropic MCP
* LangChain Tools
* 自定义 Plugin
* 本地脚本
* 企业 API

Assistant 的调用方式都保持一致。

---

# 22.2 Design Principles

Tool Architecture 应满足：

* Model Independent
* Vendor Independent
* Permission First
* Fail-safe
* Observable
* Extensible

Assistant 应始终遵循一个原则：

**AI 可以提出使用工具的建议，但未经授权，不主动执行任何可能影响外部世界的操作。**

---

# 22.3 Tool vs Plugin

Tool：

表示一个具体能力。

例如：

* 搜索网页
* 读取文件
* 写入 Git
* 发送邮件

Plugin：

表示一组 Tool 的集合。

例如：

GitHub Plugin：

* Search Repository
* Create Issue
* Commit
* Pull Request

Calendar Plugin：

* Create Event
* Query Event
* Delete Event

Assistant 统一调度 Tool，而不是直接依赖 Plugin。

---

# 22.4 Architecture

整体结构：

```text id="22_001"
Assistant Core

↓

Tool Manager

↓

Tool Registry

↓

Plugin Adapter

↓

Plugin

↓

Tool

↓

External World
```

Assistant 永远不知道：

Tool 是来自 MCP、HTTP API、CLI，还是本地程序。

---

# 22.5 Tool Lifecycle

Tool 调用流程：

```text id="22_002"
Need Identified

↓

Permission Check

↓

Parameter Preparation

↓

Execute

↓

Result Validation

↓

Record Journal

↓

Return Result
```

每一次 Tool 调用：

都应可追踪。

---

# 22.6 Tool Categories

Tool 分为：

```text id="22_003"
Search

File

Knowledge

Calendar

Communication

Development

Browser

Automation

System

Custom
```

未来允许新增分类。

---

# 22.7 Search Tools

例如：

* Web Search
* Academic Search
* Local Search
* Vector Search
* File Search

Search：

默认属于：

Read-only Tool。

---

# 22.8 File Tools

包括：

读取；

写入；

移动；

复制；

删除；

导出。

默认：

Read 操作可自动执行。

Write 操作：

需要用户授权。

---

# 22.9 Development Tools

包括：

Git；

GitHub；

IDE；

Build；

Test；

CI/CD。

例如：

Commit；

Branch；

PR。

Assistant：

默认建议。

执行前：

获得授权。

---

# 22.10 Communication Tools

包括：

Email；

Slack；

Telegram；

WeChat；

Discord；

SMS。

任何发送行为：

默认需要确认。

---

# 22.11 Calendar Tools

包括：

查询；

创建；

修改；

提醒；

Recurring Event。

Assistant 可建议：

创建日程。

不自动创建。

---

# 22.12 Browser Tools

包括：

网页浏览；

网页抓取；

网页总结；

网页截图。

Browser：

属于：

Research Tool。

---

# 22.13 Automation Tools

包括：

Cron；

Webhook；

Workflow；

Background Job。

Automation：

默认关闭。

用户开启后：

方可运行。

---

# 22.14 MCP Integration

Assistant 原生支持：

MCP。

MCP Adapter：

负责：

Tool Discovery；

Capability Mapping；

Permission；

Invocation；

Result Parsing。

未来：

任何 MCP Server。

均可直接接入。

---

# 22.15 Tool Registry

所有 Tool：

统一注册。

包括：

```text id="22_004"
Tool Name

Description

Input Schema

Output Schema

Permission

Capability

Version
```

Assistant 根据 Registry：

选择 Tool。

---

# 22.16 Capability Discovery

Assistant 应支持：

动态发现：

新增 Tool。

无需修改代码。

例如：

新增：

Notion Plugin。

Assistant：

自动识别：

可创建页面；

搜索文档；

更新数据库。

---

# 22.17 Permission Model

所有 Tool：

分为：

```text id="22_005"
Read

Suggest

Write

Execute
```

默认：

Read。

Write：

必须确认。

Execute：

必须明确授权。

---

# 22.18 Tool Result Validation

Tool 返回结果：

Assistant 应验证：

成功；

失败；

部分成功；

异常。

Assistant 不应盲目信任 Tool。

必要时：

重新尝试；

提示用户。

---

# 22.19 Tool Failure

Tool 调用失败：

不得导致：

整个 Assistant 崩溃。

Assistant 应：

记录 Journal；

生成 Event；

保留 Context；

说明失败原因；

提供替代方案（如存在）。

---

# 22.20 Tool Observability

所有 Tool：

记录：

调用时间；

耗时；

参数摘要（非敏感）；

结果；

错误。

方便：

审计；

调试；

性能分析。

---

# 22.21 Plugin Isolation

不同 Plugin：

互不影响。

某个 Plugin 崩溃：

不得影响：

Assistant；

其他 Plugin；

Repository。

保证系统稳定性。

---

# 22.22 Local-first

优先使用：

本地 Tool。

例如：

本地文件；

本地数据库；

本地 Git。

只有必要时：

访问云端。

符合：

隐私优先原则。

---

# 22.23 Future Expansion

未来支持：

* 智能家居
* IoT
* 机器人
* 车载系统
* AR/VR
* 企业内部系统

Assistant Core：

无需修改。

只需新增 Plugin。

---

# 22.24 Success Criteria

Plugin Architecture 成功标准不是：

支持最多 Plugin。

而是：

任何新能力。

都可以：

快速接入；

统一调用；

安全运行；

可维护。

---

# 22.25 Freeze

Plugin & Tool Architecture 是 AI Assistant 与外部世界交互的统一标准。

未来允许：

新增 Plugin；

新增 Tool；

新增权限模型；

新增 MCP 能力。

不得修改：

Tool Registry；

Permission First；

Model Independent；

Vendor Independent；

Tool Manager 统一调度原则。

---

