# Part 12 - Storage Adapter

---

## 12.1 Purpose

Storage Adapter 定义 LAKM 与具体存储介质之间的转换层。

Storage Adapter 是整个系统唯一允许了解底层存储实现的模块。

Assistant Core、Repository、Domain Model 均不得直接访问具体存储。

Storage Adapter 的职责是：

> **将统一的领域对象映射到不同的存储实现，并保证行为一致。**

---

# 12.2 Design Principles

Storage Adapter 应遵循以下原则：

* Storage Independent
* Reversible（可逆转换）
* Idempotent（幂等）
* Version Compatible（版本兼容）
* Extensible（可扩展）
* Lossless（无信息丢失）

任何 Adapter 都不得改变领域对象的语义。

---

# 12.3 Adapter Architecture

整个 Adapter 层结构如下：

```text id="12_001"
Repository
      │
      ▼
Storage Adapter
      │
 ┌────┼────┬────┬────┐
 ▼    ▼    ▼    ▼
SQLite Markdown PostgreSQL JSON
```

未来允许新增任意 Adapter。

---

# 12.4 Responsibilities

Storage Adapter 负责：

* 对象序列化
* 对象反序列化
* 字段映射
* Schema 迁移
* 数据校验
* 版本兼容
* 存储异常转换
* 同步协调

Storage Adapter 不负责：

业务逻辑；

权限判断；

Prompt；

推理。

---

# 12.5 SQLite Adapter

第一阶段默认 Adapter。

负责：

* Entity → Table
* Field → Column
* Link → Relation
* Event → Event Table

SQLite 是：

Primary Storage。

---

SQLite Adapter 应支持：

* Transaction
* WAL
* Full-text Search
* Index
* Migration
* Backup

---

# 12.6 Markdown Adapter

Markdown Adapter 用于：

Projection。

不是：

Primary Storage。

每个 Entity 对应一个 Markdown 文件。

目录示例：

```text id="12_002"
knowledge/

sqlite-wal.md

projects/

ai-assistant.md

journal/

2026/

07/

2026-07-15.md
```

---

Markdown 文件包含：

Frontmatter：

保存 Metadata。

正文：

保存用户可阅读内容。

---

# 12.7 JSON Adapter

JSON Adapter 用于：

导出；

导入；

API；

测试；

调试。

JSON 不作为长期存储。

---

# 12.8 PostgreSQL Adapter

未来支持：

大型部署。

多用户。

云同步。

SQLite 与 PostgreSQL：

行为保持一致。

Assistant Core 无需修改。

---

# 12.9 Graph Adapter

未来支持：

Graph Database。

例如：

Neo4j。

Graph Adapter：

负责：

Relationship。

Knowledge Graph。

复杂关联查询。

LAKM 不需要修改。

---

# 12.10 Vector Adapter

Embedding：

属于索引。

不是事实来源。

Vector Adapter：

负责：

Embedding。

Similarity Search。

Rebuild。

删除向量：

不会影响原始知识。

---

# 12.11 Git Adapter

Git Adapter：

负责：

Markdown Repository。

包括：

Commit；

Branch；

Diff；

History；

Merge。

Git History：

记录文件变化。

Business History：

仍由 Event Store 保存。

两者不得混淆。

---

# 12.12 Sync Adapter

多个 Storage 同时存在时。

由 Sync Adapter 负责：

同步。

例如：

```text id="12_003"
SQLite

↓

Markdown

↓

Git

↓

Cloud Backup
```

同步：

不得覆盖事实来源。

发生冲突：

生成：

Conflict。

等待处理。

---

# 12.13 Migration

Storage Migration：

例如：

SQLite

↓

PostgreSQL

↓

SQLite

迁移完成后：

数据；

版本；

History；

Timeline；

Event；

均应保持一致。

---

# 12.14 Version Compatibility

Storage Schema 升级：

必须支持：

自动 Migration。

不得：

破坏旧数据。

升级失败：

可回滚。

---

# 12.15 Validation

写入前：

Storage Adapter 应验证：

* Entity Type
* Required Field
* Version
* Link
* Timestamp
* Data Integrity

验证失败：

拒绝写入。

---

# 12.16 Serialization Rules

所有 Adapter：

必须遵循统一序列化规则。

例如：

* 时间统一 ISO8601
* ID 使用 UUID
* Links 保存 Entity ID
* Boolean 保持一致
* UTF-8 编码

避免：

不同 Adapter 数据格式不一致。

---

# 12.17 Backup Strategy

Primary Storage：

定期快照。

Secondary Storage：

同步导出。

Backup：

支持：

本地；

云端；

Git。

恢复时：

优先恢复 Primary。

再恢复 Projection。

---

# 12.18 Performance

Storage Adapter 应支持：

* Lazy Loading
* Incremental Sync
* Batch Write
* Batch Read
* Cache
* Streaming（未来）

Adapter 不应成为性能瓶颈。

---

# 12.19 Extension

新增 Storage：

例如：

* Notion
* Obsidian Vault
* Google Drive
* OneDrive
* S3
* IPFS

只需新增 Adapter。

无需修改：

LAKM；

Repository；

Assistant Core。

---

# 12.20 Freeze

Storage Adapter 是系统底层标准。

未来允许：

新增 Adapter；

新增映射规则；

新增同步方式。

不得修改：

Storage Independence；

Primary Storage；

Projection；

统一序列化原则。

---
