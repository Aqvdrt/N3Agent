# Part 11 - Repository Interface

---

## 11.1 Purpose

Repository Interface 定义 AI Assistant 与数据层之间的统一访问协议。

Repository 是整个领域层访问数据的唯一入口。

任何业务逻辑不得直接访问：

* SQLite
* Markdown
* PostgreSQL
* JSON
* 文件系统
* Graph Database

所有数据访问必须通过 Repository Interface。

---

# 11.2 Design Principles

Repository Interface 应满足：

* 面向领域对象
* 不暴露底层实现
* 支持事务
* 支持版本
* 支持历史
* 支持搜索
* 支持批量操作
* 支持未来扩展

Repository 不负责：

业务逻辑；

权限；

推理；

LLM 调用。

---

# 11.3 Base Repository

所有 Repository 都继承统一接口。

标准能力包括：

```text id="11_001"
create()

getById()

update()

delete()

exists()

list()

search()

history()

snapshot()

restore()
```

所有领域对象遵循一致的数据访问方式。

---

# 11.4 CRUD Rules

Create

创建新的 Entity。

创建后自动：

* 分配唯一 ID
* 写入 Event
* 更新 Version
* 建立 Timeline 起点

---

Read

读取当前状态。

默认返回：

最新 Snapshot。

需要历史时：

通过 History 查询。

---

Update

任何更新：

不得覆盖历史。

更新流程：

```text id="11_002"
Current State

↓

Create Event

↓

Update Snapshot

↓

Version +1
```

---

Delete

默认：

逻辑删除。

Entity 保留：

History。

Timeline。

Version。

不得物理删除。

---

# 11.5 Repository List

系统固定 Repository：

```text id="11_003"
ProjectRepository

TaskRepository

KnowledgeRepository

MemoryRepository

DecisionRepository

PreferenceRepository

JournalRepository

EventRepository

ResourceRepository

PersonRepository

ReviewRepository
```

未来允许新增。

---

# 11.6 Query Interface

Repository 应支持统一查询。

包括：

按 ID；

按标签；

按状态；

按时间；

按关联对象；

按关键字；

按项目；

按优先级。

Repository 不关心：

具体数据库如何实现。

---

# 11.7 Search

Search 分为三类：

## Metadata Search

查询：

结构化字段。

例如：

Status。

Tag。

Priority。

---

## Full-text Search

全文检索。

例如：

Journal；

Knowledge；

Decision。

---

## Semantic Search

语义检索。

依赖：

Embedding。

Vector Index。

Repository 提供统一接口。

---

# 11.8 History Interface

所有 Repository 必须支持：

History。

例如：

```text id="11_004"
history(entityId)
```

返回：

完整历史。

包括：

Version；

Event；

时间；

修改内容；

修改原因。

---

# 11.9 Timeline Interface

Timeline 来源于：

Event。

Repository 应支持：

```text id="11_005"
timeline(entityId)
```

返回：

时间线。

而不是：

当前状态。

---

# 11.10 Snapshot Interface

Repository 支持：

Snapshot。

例如：

```text id="11_006"
snapshot(entityId)
```

返回：

当前完整状态。

Snapshot 用于：

快速恢复。

---

# 11.11 Restore Interface

支持：

恢复历史版本。

例如：

```text id="11_007"
restore(entityId, version)
```

恢复后：

新增一个 Event。

而不是：

修改历史。

---

# 11.12 Batch Operations

Repository 支持：

批量：

读取；

更新；

删除；

搜索；

导出。

批量操作：

必须保持事务一致性。

---

# 11.13 Transaction

多个 Repository 操作：

应支持事务。

例如：

```text id="11_008"
Create Project

↓

Create Task

↓

Create Journal

↓

Commit
```

失败：

整体回滚。

---

# 11.14 Repository Events

每次 Repository 操作：

自动生成：

Repository Event。

例如：

Create。

Update。

Delete。

Restore。

方便：

调试；

同步；

审计。

---

# 11.15 Import / Export

所有 Repository：

支持：

导入；

导出。

支持格式：

* JSON
* Markdown
* SQLite（完整备份）

未来支持更多格式。

---

# 11.16 Conflict Handling

当发生：

同步冲突；

版本冲突；

重复数据；

Repository 不自动覆盖。

统一生成：

Conflict Record。

等待：

用户确认。

---

# 11.17 Performance Requirements

Repository 应满足：

* 快速读取
* 延迟加载
* 分页
* 缓存
* 全文索引
* 增量更新

不得因数据量增长导致整体架构变化。

---

# 11.18 Extension

未来可扩展：

* Cloud Repository
* Remote Repository
* Git Repository
* Vector Repository
* Archive Repository

Assistant Core 无需修改即可支持。

---

# 11.19 Repository Rules

Repository 必须保持：

* 无状态
* 可测试
* 可替换
* 可扩展
* 可审计

不得包含：

Prompt；

业务推理；

UI 逻辑；

模型调用。

---

# 11.20 Freeze

Repository Interface 属于核心规范。

未经重大架构升级，不允许修改基础接口。

未来仅允许新增能力，不允许破坏兼容性。

---
