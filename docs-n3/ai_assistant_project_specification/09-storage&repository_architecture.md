# Part 9 - Storage & Repository Architecture

---

## 9.1 Purpose

Storage & Repository Architecture 定义 AI Assistant 的数据存储架构。

本章回答三个核心问题：

1. 数据如何保存？
2. 数据如何读取？
3. 数据如何迁移？

本章不绑定任何数据库。

Storage 是实现。

Repository 是接口。

LAKM 是领域模型。

三者必须严格分离。

---

# 9.2 Architecture Overview

整个数据层采用四层架构。

```text
Assistant Core
        ↓
Repository Interface
        ↓
Storage Adapter
        ↓
Storage Implementation
```

每一层职责单一。

禁止跨层访问。

---

# 9.3 Layer Definition

## Assistant Core

Assistant Core 只知道：

"我要读取一个 Project。"

它不知道：

Project 存在：

SQLite；

Markdown；

PostgreSQL；

JSON。

Assistant Core 不允许：

SQL。

文件路径。

ORM。

---

## Repository

Repository 提供统一的数据访问接口。

例如：

```text
ProjectRepository

getById()

save()

search()

delete()

history()
```

Assistant Core 永远只调用 Repository。

---

## Storage Adapter

Storage Adapter 负责：

把 Repository 请求。

转换成：

SQLite；

Markdown；

JSON；

Graph。

Storage Adapter 属于：

实现层。

---

## Storage

真正的数据。

例如：

SQLite 文件。

Markdown 文件。

PostgreSQL。

对象存储。

Git Repository。

---

# 9.4 Why Repository

Repository 的存在：

不是为了封装数据库。

而是：

封装整个存储系统。

Repository 保证：

Assistant Core 永远稳定。

Storage 可以无限替换。

---

# 9.5 Storage Independence

整个系统遵循：

Storage Independence。

意味着：

任何 Storage。

都必须满足：

```text
Storage

↓

Adapter

↓

Repository

↓

Assistant Core
```

Assistant Core 不允许：

出现：

SQLite。

Markdown。

SQL。

文件路径。

---

# 9.6 Supported Storage

第一版支持：

Markdown。

SQLite。

其中：

Markdown 是：

Source of Truth。

SQLite 是：

查询索引。

后续支持：

PostgreSQL。

Notion。

Obsidian。

Git。

S3。

Graph Database。

Storage Adapter 应做到：

新增一种 Storage。

无需修改：

Assistant Core。

---

# 9.7 Storage Strategy

Storage 分为：

## Source of Truth

唯一事实来源。

第一版：

Markdown。

所有写入：

先落：

Markdown。

---

## Derived Index

由 Source of Truth 重建。

不是事实来源。

第一版：

SQLite。

索引：

可重建。

可删除。

可替换。

例如：

全文索引。

向量索引。

关系索引。

---

Markdown 是：

Source of Truth。

SQLite 是：

Query Index。

数据库：

只按 Markdown。

重建。

不得反向覆盖：

Markdown。

---

记忆数据：

只更新。

不物理删除。

废弃：

保留历史。

例如：

软删除标记。

历史版本。

而不是：

删除记录。

---

# 9.8 Why SQLite as Query Index

SQLite 作为：

查询索引。

满足：

* 零部署；
* 单文件；
* 高性能；
* ACID；
* WAL；
* 全文索引；
* 跨平台。

符合：

MVP。

SQLite 不是：

事实来源。

而是：

Markdown 的：

查询加速层。

SQLite 不是最终方案。

索引：

可随时重建。

也可随时替换。

---

# 9.9 Why Markdown Is the Source of Truth

Markdown 非常适合：

阅读；

Git；

迁移；

分享；

长期保存。

因此：

Markdown 作为：

Source of Truth。

事实：

只写入：

Markdown。

---

Markdown 作为事实来源：

* 可读；
* 可迁移；
* 可 Git 管理；
* 可人工校对。

其弱点：

* 查询慢；
* 更新成本高；
* 无事务；
* 无索引；
* 并发能力弱。

这些弱点：

由：

Derived Index。

弥补。

索引：

只负责：

查询。

不负责：

事实。

---

# 9.10 Repository Rule

一个 Repository。

只管理：

一种 Aggregate。

例如：

ProjectRepository。

KnowledgeRepository。

MemoryRepository。

禁止：

一个 Repository。

管理多个领域。

---

# 9.11 Aggregate Root

每个领域。

必须拥有：

Aggregate Root。

例如：

Project。

Task 不允许：

独立修改。

必须通过：

Project。

完成修改。

保证一致性。

---

# 9.12 Repository Interface

Repository 不暴露：

SQL。

ORM。

文件。

Repository 只暴露：

领域对象。

例如：

```text
save(Project)

load(ProjectId)

search(ProjectQuery)

history(ProjectId)
```

---

# 9.13 Event Store

所有历史。

统一进入：

Event Store。

例如：

```text
Project Updated

↓

Event

↓

Event Store
```

Event 永远：

不可修改。

不可覆盖。

只能新增。

---

# 9.14 Snapshot

为了提高读取速度。

系统支持：

Snapshot。

例如：

```text
Event

↓

Replay

↓

Current State

↓

Snapshot
```

读取：

优先：

Snapshot。

修改：

永远：

新增 Event。

---

# 9.15 Timeline

Timeline 来源于：

Event。

例如：

```text
Event1

↓

Event2

↓

Event3

↓

Timeline
```

Timeline 不单独保存。

按需生成。

必要时缓存。

---

# 9.16 Version History

每次修改：

新增：

Version。

例如：

```text
v1

↓

v2

↓

v3
```

Version 保存：

Diff。

完整版本：

可恢复。

---

# 9.17 Markdown Layout

Markdown 是：

Source of Truth。

SQLite：

由它重建。

Markdown 采用：

一对象一文件。

例如：

```text
knowledge/

react-hook.md

project/

ai-assistant.md

decision/

use-sqlite.md
```

而不是：

所有对象：

写进一个文件。

原因：

方便：

Git；

Diff；

迁移；

检索；

AI 读取。

---

# 9.18 Frontmatter

Markdown 必须包含：

统一 Metadata。

例如：

```yaml
id:
type:
title:
created_at:
updated_at:
version:
tags:
links:
visibility:
```

正文：

保存：

人类阅读内容。

Metadata：

保存：

结构化信息。

---

# 9.19 Git Integration

Git 不作为：

事实来源。

Git 属于：

Storage History。

Event 属于：

Business History。

两者职责不同。

例如：

Git：

记录：

文件变化。

Event：

记录：

现实变化。

不得混用。

---

# 9.20 Sync Strategy

Storage Adapter 应支持：

索引重建。

例如：

```text
Markdown

↓

SQLite Index

↓

Git
```

同步过程中：

以：

Markdown。

为准。

索引：

可随时：

重建。

如冲突：

以 Markdown 为准。

生成：

Conflict。

等待：

用户处理。

---

# 9.21 Full-text Search

全文搜索。

优先：

SQLite FTS。

未来：

支持：

Meilisearch。

Elasticsearch。

向量索引。

Repository 不关心：

具体实现。

---

# 9.22 Vector Index

向量数据库：

不是事实来源。

属于：

索引层。

例如：

```text
Knowledge

↓

Embedding

↓

Vector DB
```

删除：

Vector DB。

不会丢失知识。

重新建立即可。

---

# 9.23 Backup

所有数据：

必须支持：

自动备份。

支持：

本地。

Git。

对象存储。

云同步。

恢复：

必须完整。

---

# 9.24 Migration

索引实现可替换。

Markdown：

不需迁移。

例如：

SQLite

↓

PostgreSQL

↓

Cloud

迁移：

由：

Markdown。

重建索引。

不修改：

Assistant Core。

---

# 9.25 Architecture Freeze

以下内容：

未经 RFC。

不得修改：

Repository Pattern。

Storage Adapter。

Event Store。

Snapshot。

Timeline。

Source of Truth。

Derived Index。

LAKM。

---
