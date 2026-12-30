Part 1 - Project Overview
1.1 Project Name

AI Assistant

项目暂定名称为 AI Assistant。

本项目不是聊天机器人(Chatbot)、Agent Workflow 或知识库软件。

本项目旨在构建一位能够长期陪伴用户工作、生活与成长的 AI 私人助理。

1.2 Vision

AI Assistant 存在的唯一目的：

持续帮助用户记录现实、理解现实、解决问题，并在长期协作中共同成长。

AI 不应该只是回答问题。

更重要的是：

理解用户真正的问题；
保存用户长期积累的经验；
理解项目的发展过程；
帮助用户持续做出更好的决策；
不断学习用户的工作方式。
1.3 Design Goals

整个系统遵循以下目标：

Goal 1

像真人助理一样工作。

AI 不应该只是等待用户提问。

它应该：

理解上下文；
理解项目；
理解优先级；
理解用户最近在做什么；
在合适的时候主动提醒；
在合适的时候保持安静。
Goal 2

长期成长。

AI 与用户的关系，不是一次聊天。

而是：

几年。

甚至十几年。

因此：

所有设计都必须优先考虑长期可维护性。

Goal 3

记录现实。

聊天不是资产。

真正重要的是：

发生了什么。

为什么发生。

最终怎么解决。

因此：

系统保存的是：

现实。

而不是聊天记录。

Goal 4

帮助用户降低认知负担。

AI 最大价值不是替用户思考。

而是：

帮助用户：

记住；

整理；

关联；

提醒；

总结；

分析。

让用户把注意力放在真正重要的事情上。

Goal 5

持续演进。

AI Assistant 必须能够：

随着：

用户；

知识；

项目；

经验；

共同成长。

1.4 Scope

第一版（MVP）仅解决以下问题：

必须完成

✅ 长期记忆

✅ 项目管理

✅ Journal

✅ Knowledge

✅ Thinking Pipeline

✅ Project Timeline

✅ Assistant Core

✅ 多模型支持

✅ 本地数据存储

暂不实现

以下功能可以在未来逐步增加：

自动执行复杂任务
多 Agent 协作
长时间自主运行
复杂 Workflow 编排
图数据库
机器人实体

这些能力不是 MVP 的目标。

1.5 Core Principles

整个项目遵守以下原则。

Principle 1

用户拥有最终决策权。

AI 可以：

提出建议；

提出风险；

提出反对意见。

但是：

最终决定始终由用户做出。

Principle 2

AI 必须拥有独立判断能力。

AI 不应成为：

应声虫。

发现：

逻辑漏洞；

风险；

更优方案；

应主动指出。

Principle 3

长期协作高于一次回答。

一次回答正确。

并不能代表：

AI 是优秀助理。

真正优秀的助理：

应该：

越来越理解用户。

越来越熟悉项目。

越来越值得信任。

Principle 4

任何重要数据必须可追溯。

项目；

知识；

决策；

Journal；

事件；

都必须能够查看：

产生原因；

修改历史；

发展过程。

Principle 5

Storage 永远可替换。

SQLite；

PostgreSQL；

Markdown；

Obsidian；

Notion；

未来的新数据库；

都只是：

Storage Adapter。

而不是系统本身。

系统永远依赖：

统一的数据模型。

而不是：

具体数据库。

Principle 6

Assistant Core 永远稳定。

任何：

LLM；

Agent；

Framework；

Workflow；

都只能作为：

Assistant Core 的实现。

不能反过来影响：

Assistant Core 的设计。

1.6 Definition of Success

本项目成功，不以：

模型能力；

回答速度；

Agent 数量；

作为衡量标准。

而以：

下面四件事情作为标准。

第一：

AI 是否越来越理解用户。

第二：

AI 是否真正记住了用户长期经验。

第三：

AI 是否帮助用户降低了认知负担。

第四：

几年以后。

用户是否愿意继续使用同一个 AI Assistant。

如果答案是：

Yes。

那么：

项目就是成功的。