# AI Assistant v0.1 开发进度
**文档声明(强制)**：本文档应该记录当前项目总计划，开发总进度和待执行的开发规划。LLM（ai-agent）的具体操作记录应记录在 `ai-coding-journal.md`而不是这里面，这个文档应始终保持简洁高效和统筹作用。

## 项目概述

本项目旨在构建一个能够长期陪伴用户工作、生活与成长的 AI 私人助理系统。

**版本**: v0.1
**最后更新**: 2026-12-30 (UTC+8)（底层策略变更：Fork CowAgent 作为主干底座，本仓库转为规格与数据源；存量数据全量迁移待执行）
**核心理念**：基于 Markdown + Node + Relation + Memory + Evolution 的成长型助理，帮助用户 **记录过去 → 理解现在 → 辅助决策 → 规划未来**。

---

## 底层开发策略变更（2026-12-30）[确认]

**决策**：停止自研 Agent 底座，改为 Fork [CowAgent](https://github.com/zhayujie/CowAgent)（MIT）作为主干仓库；当前仓库降级为 **规格说明 + 数据源 + 参考实现**，不再承担完整 Agent 平台职责。核心差异能力（Event / Journal / Decision）先不改造 CowAgent 架构，以真实使用验证为前提。

**依据**：实际试用 CowAgent / Hermes Agent / OpenClaw / Rowboat 后，CowAgent 简洁易用、贴合个人使用习惯；Hermes 能力更强但复杂度与使用门槛明显偏高。多模型、多渠道、工具、调度、记忆基础设施等通用能力社区已有成熟实现，继续自研收益低。

**技术事实**：CowAgent 为 Python，本仓库为 Node + TypeScript，跨语言无法合并代码 —— 因此是 **概念移植 + 数据迁移**，不是仓库合并。

**存量数据核验（已执行只读查询）**：

| 数据 | 行数 | 处理方式 |
|---|---:|---|
| `events` | 576 | 归档，暂不重建事件溯源机制 |
| `memory_nodes` / `memory_relations` | 165 / 252 | 全量迁移（identity 61、entity_* 69、fact 7） |
| `conversation_journals` | 53 | 全量迁移为每日记忆 / 叙事日志 |
| `markdown_files` | 78 | 作为知识库导入源 |
| `conversations` / `messages` | 92 / 1152 | 归档，不逐条导入 |
| `memory_conflicts` | 47 | 不导入，作为记忆质量自查清单 |
| `projects` / `tasks` / `decisions` | 0 / 0 / 0 | 跳过 |

> **关键发现**：项目 / 任务 / 决策三表均为 0 行，说明事件溯源与项目系统尚未被真实使用，迁移风险低于预期；这套重架构是否保留，应以迁移后的真实使用结果判定，而非以已写代码量判定。

**执行顺序**：

1. ✅ 阶段 0：能力对照与缺口清单已完成 → [cowagent-migration.md](./cowagent-migration.md)
2. ⏳ 阶段 1：Fork CowAgent 并本地跑通（需用户侧 GitHub 操作）
3. ⏳ 阶段 2：全量迁移 —— TS 只读导出 → 中间格式（JSON/Markdown）→ Python 导入适配
4. ⏳ 阶段 3：真实使用观察（不改架构），重点看记忆召回准确性、主动提醒价值、历史检索、数据可导出性
5. ⏳ 阶段 4：按缺口清单逐项开发；扩展方式（旁路 TS 服务 / 改源码）验证后再定

**保留自研方向（CowAgent 与本仓库均未实现的缺口）**：共同历史的结构化档案、可解释的独立判断、显式人格文件、判断质量的评测手段、反思需人工确认。

**主要风险**：主力语言转为 Python 导致现有 TS 能力无法直接复用；深度改造后难以跟随上游更新；记忆语义不一致导致历史数据导入后行为变形。

---

## 开发阶段进度

| 阶段 | 名称 | 状态 | 完成日期 |
|------|------|------|----------|
| Phase 0 | 环境设置 | ✅ | 2026-07-15 |
| Phase 1 | 基础助手核心 | ✅ | 2026-07-17 |
| Phase 2 | 记忆系统 | ✅ | 2026-07-22 |
| Phase 3 | 知识检索（Markdown 记忆与知识库） | ✅ | 2026-07-23 |
| Phase 4 | 项目系统 | 🔄 Step 0-3 完成 | 进行中 |
| Phase 5 | 后台任务 | 🔄 待开发 | - |
| 阶段A | Thinking Pipeline 补全（A1~A4 全部完成） | ✅ | 2026-11-26 |
| 阶段B | 安全加固（B1 API Key加密 / B2 审计日志 / B3 认证机制） | ✅ | 2026-07-28 |
| 阶段C | Summary→Journal 合并 + Daily Journal 升级 | ✅ | 2026-08-01 |
| L2 分层记忆 | 阶段1 基础摘要 | ✅ | 2026-07-26 |
| 记忆系统 | Git-like 时间机（实体演化 + Time Machine + 数据迁移） | ✅ | 2026-07-28 |
| 阶段D | 已实现功能的渐进优化（D-P1~D-P9 全部完成，详见下文） | ✅ | 2026-08-01 |
| 阶段D-续 | 数据网络化（双向关联 / Block / Relations / 图谱可视化 / Properties 查询） | ✅ D-N1~D-N4 全部完成 | 2026-08-01 |
| 阶段2 | Node 统一迁移 - Entity → Node（Phase 1-6 全部完成 + 生产库验证通过） | ✅ | 2026-08-02 |
| 阶段E1 | 多用户系统（JWT 认证 / 注册登录 / 个人中心 / 租户隔离 / 知识数据绑定用户） | ✅ | 2026-08-02 |
| 阶段E | 辅助系统（Research/Planning/Notification/Review） | ✅ E1/E2/E3/E4/E5 完成 | - |
| 阶段F | 配置版本化 + 多模态输入 | 🔄 待开发 | - |
| 阶段H | issues.md 安全与可靠性专项治理 | 🔄 H-0~H-4 代码完成，待生产迁移与实测 | - |

---

## 已完成阶段（摘要）

### Phase 0：环境设置
- 目录结构：backend / frontend / storage / config
- 技术栈：Node + TypeScript（后端），Vite + React + TypeScript（前端），SQLite

### Phase 1：基础助手核心
- 数据模型：User / Conversation / Message / Memory / Knowledge / Project / Journal / Decision / LLMProvider / Model
- 7 大 Repository 接口 + SQLite 适配器
- LLM Provider 系统：BaseProvider / HTTPProvider / OpenAI / DeepSeek / ProviderRegistry / ModelRouter
- 8 种 Provider：OpenAI / Anthropic / Google / DeepSeek / Moonshot / Zhipu / Groq / Custom
- Thinking Pipeline：记忆候选提取 / 三策略检索 / 上下文恢复 / 知识搜索 / 任务分析 / Failover
- REST API：聊天（流式+非流式）/ 记忆 / 知识 / 项目 / LLM 配置 / Provider 热更新

### Phase 2：记忆系统
- 6 类记忆（Identity / Preference / Experience / Relationship / Habit / Fact）
- LLM 智能提取（替代正则匹配）+ 静默异步保存
- 三策略检索（identity 全量 + intent 亲和 + 关键词兜底，上限 15 条）
- 跨对话上下文恢复 + 时间间隔感知
- LLM 记忆裁决（替代正则冲突检测）+ 记忆注入简化
- 记忆提取系统重构（方案A：目标驱动 + 结构化提炼 + 上下文回溯）

### Phase 3：知识检索
- Markdown 存储层：Writer / Reader / Indexer
- 对话归档：自动生成 `conversations/YYYY/MM/DD/HH_mm+UUID.md`
- Memory Extractor：LLM 分析对话，生成 profile / preferences / goals / decisions
- Knowledge Manager：inbox / processed / archive 状态流转
- SQLite `markdown_files` 索引表

### Phase 4：项目系统（进行中）
- **Step 0: Event Sourcing 基础设施**（2026-07-25）：Event 实体 / Repository / Service / MemoryEventService / MemoryProjection / MarkdownEventRepository
- **Step 1: 记忆系统 Git-like 改造**（2026-07-28）：实体演化（updateContent）+ 软删除（archive）+ 路由顺序修复 + Time Machine 独立页面 + 数据迁移
- **Step 2: Knowledge Event 化**（2026-11-26）：Memory 侧同构接入知识侧 —— `KnowledgeEventService`（create/update/delete 双写 + 失败回滚）、`KnowledgeProjection`（时间线 / 当前快照 / 指定时间点快照）、`/knowledge/:id/history` 与 `/knowledge/:id/projection` 接口；`KnowledgeFileEventService` 覆盖 Markdown 主写入路径（前端知识库 Tab 的 `PUT /data/knowledge/file`、KnowledgeManager 的生成/状态流转/删除），历史文件首次写入会补基线 `KnowledgeCreated` 保证可回放
- **Step 3: Project System**（2026-11-26）：项目/任务/决策三侧接入事件溯源 —— `ProjectEventService` / `TaskEventService` / `DecisionEventService`（create/update/delete 双写 + 回滚）、`ProjectProjection`（项目自身时间线 / 任务+决策聚合时间线 / 当前与指定时间点快照）；新增 `tasks.user_id` 与 `decisions.user_id/project_id` 迁移；`/projects/:id/history|timeline|projection`、`/projects/:id/tasks`、`/projects/:id/decisions` 全套增删改查接口
  - **前端入口（2026-12-01）**：`ProjectsPage`（项目/任务/决策增删改 + 时间线 + 快照回放），聊天顶栏文件夹图标进入；验证步骤见「验证待办」第 13 条
- 思考异常处理 + 重试策略（保留错误 + 追加新回复）
- 环境信息注入系统（时区/时间/位置/设备/OS，off/coarse/fine 三档）

### L2 分层记忆 - 阶段1
- 基础摘要机制：检测L1溢出 → LLM压缩 → 摘要双写 DB+MD → 注入主 system prompt
- 关键约束：摘要合并入主 system prompt / L1保留10条 / L2 token预算8000 / 错误消息不参与摘要
- 阶段2-3 待开发：embedding 向量化 + 话题边界检测 + LLM Tool Call 主动检索

### 阶段A：Thinking Pipeline 补全（规范 07）— ✅ 全部完成
- A1 工作模式（conversation / research / planning / project_management）
- A2 研究决策（标记 needsResearch）
- A3 规划决策（注入结构化步骤模板）
- A4 风险分析（2026-11-26 完成）：删除类操作 → high；修改类动词 + 数据/成果对象 → high；
  命中后由 prompt 层注入 `<system-instruction>` 谨慎提醒（说明风险原因/影响、给出备份回退建议、确认前不执行不可逆操作）；
  否定/防御表达（不要删除 / 防止误删除）会先剔除，避免误报。详细记录见 [ai-coding-journal.md](./ai-coding-journal.md)
- A5 思考模式手动开关（2026-12-05；2026-12-11 完成答案优先治理）：输入栏明确区分“直接回答 / 深度思考”，默认直接回答；模型配置的 `supportsThinking` 决定深度思考是否可用，直接回答自动路由优先非思考模型；两种模式均以正式回答为完成条件，首轮无正文自动补救一次，仍失败才提示。`reasoning_content` 与 `content` 全程分离，回答后思考保留在消息顶部并折叠；不会把思考冒充答案或无限重试。详见 [ai-coding-journal.md](./ai-coding-journal.md)
- 聊天 UI 加固（2026-12-12）：流式/历史正文共用渲染结构，思考中小窗固定高度并内部滚动，rAF 跟随底部降低布局抖动；textarea 识别 IME composition，候选确认 Enter 不再误发送，Shift+Enter 保留换行。

### 阶段B：安全加固（规范 23）
- B1 API Key 加密存储：AES-256-GCM，密钥从 ENCRYPTION_KEY 派生，密文格式 `enc:v1:<iv>:<authTag>:<cipher>`
- B2 审计日志：`audit_logs` 表 + 16 个标准动作 + `GET /data/audit-logs?limit=N`
- B3 认证机制：初始为 Bearer Token（API_TOKEN）+ `/auth/login` + `/auth/status` + 前端 Login 弹窗；阶段E1 升级为 JWT + API_TOKEN 双模认证（详见阶段E1）

### 阶段D：已实现功能的渐进优化（D-P1~D-P9 全部完成）

> **核心思路**：针对已实现能力（Event Sourcing / Node / 记忆 / Time Machine）立即借鉴优秀方案做优化。
> 详细实施记录见 [ai-coding-journal.md](./ai-coding-journal.md)。

涵盖：Node 模型完整化（D-P1）/ 实体级记忆聚合（D-P2）/ Time Machine reason 字段（D-P3）/ 矛盾记忆深度修复（D-P4）/ 写后校验+冲突暂存+errflowX（D-P5）/ 主题冲突服务化（D-P6）/ 反幻觉+污染检测+Node 统一抽象（D-P7）/ 数据持久化与一致性（D-P8）/ 手动编辑 delta 同步（D-P9）。

**测试规模**：15 套件 / 153 用例（152 通过 / 1 历史遗留失败，与本次无关）。

**关键架构洞察**：Memory 是 Node 的一种 —— `Node = Content + Type + Properties + Relations + Source + History + ComposedOf`，业务属性（trust / persistence / priority）统一收敛到 `properties.xxx`。

### 阶段C：Summary→Journal 合并 + Daily Journal 升级（2026-08-01 完成）

> **核心思路**：将 L2 摘要（Summary）升级为结构化 Journal，借鉴 Logseq Daily Journal 思想按日聚合。
> 详细实施记录见 [ai-coding-journal.md](./ai-coding-journal.md)。

涵盖：类型重命名+字段扩展（keyDecisions/insights/topic）/ JournalService+Daily Journal 聚合 / 幂等迁移脚本 / `/journals` API + 前端「日志」Tab / 旧 Summary 代码清理。

### 阶段D-续：数据网络化（2026-08-01 D-N1~D-N4 全部完成）

> **核心思路**：扩展核心数据模型，让知识/记忆形成**网络**而非孤立节点。
> 关键决定：**没有 Block 概念，Block 思想融入 Node**（Node 本身就是可组合的元知识单位）。
> 详细实施记录见 [ai-coding-journal.md](./ai-coding-journal.md)。

- **D-N1 双向关联**（借鉴 Logseq）：`[[xxx]]` 语法 + `links` 字段 + findBacklinks 反向查询 + 联动注入最多 5 条关联记忆
- **D-N2 Node 自相似组合**：`composedOf` 递归渲染 + 演化追踪 + 循环引用检测
- **D-N3 关系图谱**（借鉴 GraphRAG）：`memory_relations` 表 + 8 种关系类型 + 前端纯 SVG 图谱可视化
- **D-N4 Properties 深化**：多条件 AND 结构化查询 + 前端「按 Properties 筛选」搜索框

---

## 待开发规划

### 阶段H：issues.md 安全与可靠性专项治理（2026-12-03 规划）

> 来源：[issues.md](./issues.md) 01-08。原则：先阻断越权、费用和凭据风险，再处理资源泄漏与静默漏数据，最后优化记忆质量和回答可信度。
> 2026-12-03 已执行只读生产密码/存量配置核验并完成 H-0 代码与自动化回归；未执行生产写迁移、真实微信链路或付费模型请求，生产生效仍需按下列待办确认。

#### H-0 核查结论与处置优先级

| Issue | 当前代码核查结论 | 处置 |
|---|---|---|
| 03 用户资源隔离 | **确认存在缺口**：`llm_providers` 无 `user_id`，LLM 路由/Core/Repository 未传租户，启动时全部 Provider 进入全局 Registry；显式模型选择和 fallback 都可能越出租户。微信凭证、Bot、绑定管理接口也使用全局数据 | **P0，先于其他 LLM 工作修复** |
| 08 密码存储 | [password.ts](../../backend/src/utils/password.ts) 已使用随机盐 scrypt + `timingSafeEqual`，注册/改密均写哈希；当前没有密码专项测试，生产历史值是否仍明文尚未核验 | **P0，核验与补测试，不重复发明加密方案** |
| 02 新用户绑定微信 | 已有强制扫码和一次性绑定码，但“是否存在 active 凭证”及扫码会话是全局判断，可能把其他账号的在线状态当成当前用户状态 | **P1，纳入微信所有权与状态机修复** |
| 04 断连 Bot 占用 | 最新代码已处理 `errcode=-14`、启动时旧凭证去重、重复扫码 retire 旧 Bot，并有生命周期单测；删除凭证仍不会停止运行中 Bot，生产断连场景待实测 | **P1，先回归现有修复，再补删除/停止闭环** |
| 05 限流与静默漏数据 | 公共 LLMCall 只有单模型超时和顺序 fallback；Journal 仍直接 `provider.chat`，失败仅记录并返回 `null`；pending 队列超限后只记录丢弃 | **P1，统一重试、持久化补偿与可见失败** |
| 06 主模型固定超时 | 后台模型优先级写死 `glm-4.7-flash` 等名称；每次失败都可能重复进入同一主模型，缺少健康状态与退避 | **P1，先诊断，再按用户配置治理** |
| 07 重复记忆 | 写入已有归一化精确去重，检索只按 ID 去重；不同 ID 的相同内容仍会在 prompt 重复，语义合并规则不足 | **P2，写入、迁移、注入三层去重** |
| 01 回答前判断为真 | 已有 trust 标签与研究系统，但 prompt 仍笼统要求把记忆当可靠事实；“每次再用 LLM 判断真假”不能保证真实且增加成本 | **P2，改为证据、时效与不确定性治理** |

#### H-0.1 密码与生产凭据核验（Issue 08）

- [x] 只读检查生产 `users.password_hash`：5/5 条均为当前 `salt:hash` 格式，未输出密码、盐或哈希原文；storage 下未发现历史备份，现有 app/error 日志未发现密码字段输出。
- [x] 补 password 专项测试：同密码随机盐不同、正确密码通过、错误/篡改/畸形哈希拒绝、改密后旧密码失效、注册/登录/改密/me 不返回密码字段（10/10 通过）。
- [x] 未发现历史明文，无需执行明文迁移；HTTPS 继续负责传输安全，不增加前端“二次加密”伪装替代。
- **验收状态**：代码与静态生产核验完成；生产旧账号真实登录和改密仍需人工验证，敏感字段 API 回归已通过。

#### H-0.2 租户隔离收口（Issue 03，后续任务共同前置）

- [x] 给 LLM Provider 增加明确 `owner_user_id`，Model 通过 Provider 继承归属；只读迁移清单将现有 4 Provider / 7 Model 全部归入 legacy-default 组，不自动共享给注册用户。
- [x] API → Core → Repository 全链路强制传租户，所有按 ID 的读/改/删同时校验 owner；越权与不存在统一返回 404。
- [x] Registry/ModelRouter 只暴露当前用户 Provider；显式指定无效/他人模型直接报错，自动路由与 fallback 排除禁用和 embedding 模型；无自有模型时明确报错。
- [x] 移除后台模型名硬编码优先级，记忆/实体/关系/Journal/研究/规划服务按用户创建实例，从本人启用模型的能力评分构建主链与 fallback；不修改用户配置。
- [x] 完成资源隔离核查：会话/消息、记忆/知识/Journal、实体/关系、项目/任务/决策、研究/规划/通知/Review 已有用户参数；审计日志改为本人可见、管理员全量；全局微信接口在用户所有权落地前临时仅管理员开放；Markdown 拒绝 `../` 穿越；pending 按 userId 消费并加共享文件锁。
- [x] 2026-12-05 补充修复：Provider/模型创建、修改、删除后自动刷新当前租户运行时（不再要求手动“重新加载”）；新增按 Provider 的独立连通性测试接口，前端测试连接改为带认证且只测当前选中模型，不再复用聊天链路。详见 [ai-coding-journal.md](./ai-coding-journal.md)。
- **验收状态**：双用户自动化覆盖 CRUD、按 ID 访问、override、后台 fallback、pending 重试、审计/微信管理边界和 Markdown 文件路径，A 无法读取或使用 B 的资源；全量回归 30 套件 / 280 用例通过，TypeScript 与 diff 检查通过。生产库尚未执行 `owner_user_id` 迁移；备份后重启服务应用迁移，并确认存量 4 Provider / 7 Model 均归 `default`、注册用户不可见，随后再做真实聊天和后台验证。

#### H-1 微信所有权与生命周期闭环（Issues 02/04，依赖 H-0.2）

> 前置说明：H-0.2 的全局微信管理员限制是止血措施；本阶段完成按 owner 的扫码、状态和凭证管理后，应恢复普通用户对“本人资源”的访问，而非永久要求管理员。
> 2026-12-04 代码与自动化验证已完成，普通用户已恢复本人资源访问；生产写迁移和真实微信全链路尚未执行。

- [x] 明确并实现两步模型：扫码登录创建“微信消息信道 Bot”，一次性 `/bind` 码绑定“AI 用户”；`wechat_credentials` 新增 `owner_user_id`（存量默认归 `default`），active 凭证复用、扫码会话、二维码状态和运行中 Bot 均按 owner 隔离，同一 active 微信账号拒绝被其他用户接管。
- [x] 保留并回归现有 `-14`、重复扫码和启动去重修复；删除凭证统一走 `stop → 中止长轮询/退避 → 等待主循环退出 → Map 删除 → 删除凭证`，重复扫码顶替则停止旧 Bot 后标记 `expired`；停止时清理上下文缓存和 Bot 引用，服务正常关闭保留 active 凭证供重启恢复。
- [x] 前端区分“我的 Bot 在线”和“系统存在其他 Bot”，明确扫码登录消息信道与 `/bind` 绑定 AI 用户是不同步骤；普通用户凭证/绑定列表、删除凭证和解绑均只操作本人资源，越权与不存在统一返回 404。
- **验收状态**：双用户交替/并发扫码、二维码与 Bot 列表隔离、跨用户 CRUD/解绑、同账号接管拒绝、`-14`、重复扫码、启动去重、删除等待退出和长轮询 abort 均有自动化覆盖；全量回归 **31 套件 / 287 用例**通过，前后端 TypeScript 与 diff 检查通过。生产库尚未应用 `wechat_credentials.owner_user_id` 迁移，真实微信 `/bind`、断连、删除、重绑、并发扫码与服务重启仍需人工实测，因此 H-1 暂不标记为生产验收完成。

#### H-2 LLM 调用可靠性与成本治理（Issues 05/06，依赖 H-0.2）

> 2026-12-04 代码与 Mock 自动化验证已完成；未请求真实付费模型，`glm-4.7-flash` 生产可用性与真实服务商退避行为仍待人工验证。

- [x] 用 Mock Provider 复现并分类 429、超时 abort、网络错误、可重试 5xx 与不可重试 4xx；HTTP 层保留状态码和 `Retry-After`，记忆 10s、流式 120s 等既有客户端阈值保持不变，不盲目延长超时。
- [x] 在统一调用层按“用户 + Provider 凭据指纹”限制并发和请求间隔；429 优先遵守 `Retry-After`，其余可重试错误采用有上限指数退避 + jitter；聊天、Journal、记忆、实体、关系、研究和规划共用租户限流与健康状态。
- [x] Journal 接入统一超时、同租户 fallback、持久化补偿和启动恢复；记忆、实体、Journal 队列记录 `userId`、输入指纹、错误类别、下次重试时间与终态，支持重启恢复和本人按指纹人工重放，超限保留终态而非删除。
- [x] 连续超时模型进入有上限冷却窗口，自动路由跳过异常模型但不改写用户配置；显式模型选择严格不 fallback。新增本人 `runtime-health` 与 `background-failures` 状态接口，流式输出开始后禁止重试/切换以避免拼接回答。
- **验收状态**：429、网络/5xx、4xx、超时冷却、流式边界、租户限流、终态重放和 Journal 幂等恢复均有 Mock 覆盖；全量回归 **33 套件 / 300 用例**通过，前后端 TypeScript 与 diff 检查通过。真实模型故障与生产验证见「验证待办」第 20 条，因此 H-2 暂不标记为生产验收完成。

#### H-3 记忆去重与安全合并（Issue 07，依赖 H-2）

> 2026-12-04 代码与隔离 SQLite/Mock 自动化验证已完成；未对生产数据执行重复报告、备份或写迁移。

- [x] 写入层复用统一归一化逻辑，以 `userId + type + normalizedContent` 做精确去重，旧调用未传用户时固定限定 `default` 池；检索截断前去重，prompt 在普通检索与 links 合并后再次按内容去重，作为最后防线。
- [x] 新增只读存量报告与显式软归档服务，以及离线脚本：默认只生成报告，`--apply` 必须提供全新备份目录；保留最新有效内容和来源，冗余项追加 `MemoryArchived` 事件，Markdown 重复行标记“已废除”而非物理删除，重复执行不新增归档事件。
- [x] 自动存量合并不使用词相似度或新增 LLM 调用；同义措辞继续走现有显式 `replace → updateContent`，保持同 ID 和 `MemoryUpdated` 演化记录。不同偏好、长期偏好与当前状态、矛盾值和跨用户记忆不参与自动合并，歧义仍由现有冲突队列或用户确认处理。
- **验收状态**：归一化重复只注入一次、同义措辞可追踪演化、冲突/时间状态保护、跨租户隔离、最新来源保留和迁移幂等均有自动化覆盖；专项 **5 套件 / 46 用例**、全量 **34 套件 / 305 用例**通过，前后端及脚本 TypeScript、diff 检查通过。生产验证见「验证待办」第 21 条，因此 H-3 暂不标记为生产验收完成。

#### H-4 可信回答与主动求知（Issue 01，依赖现有 Research 能力）

> 2026-12-04 代码与固定评测集自动化验证已完成；未请求真实模型，未接入生产 Research 链路。

- [x] 将“判断为真”定义为**有依据、知时效、能表达不确定性**，不承诺绝对真实；新增确定性证据策略，不增加每次回答一次的 LLM 自评调用。
- [x] 建立确定性证据规则：当前用户明确输入优先于历史记忆；用户纠正优先于旧值；LLM 推断必须标为待确认；无 trust 的旧数据归为“来源未标注·需确认”，不再默认高可信；实时/外部事实必须有带来源和时间的证据。
- [x] 对依赖最新信息但无新鲜证据的请求，prompt 要求明确回答“无法确认”、列出所需信息并询问研究授权；普通聊天、已有可靠个人事实和确定性转换保持 `direct`，不触发额外检索或模型调用。
- [x] 修正 prompt 中“所有记忆都是可靠事实”的笼统表述，要求区分事实、推断与未知；记忆行尾增加记录时间与“可能过期”标注；有冲突时展示双方与时效，不静默平均。
- **验收状态**：固定评测集覆盖稳定个人事实、过期记忆、矛盾信息、无网络实时问题、有来源研究、无需检索闲聊，策略与 prompt 断言均通过；全量 Jest **35 套件 / 319 用例**通过，后端 TypeScript 与 diff 检查通过。真实模型最终措辞、联网证据与生产回答质量见「验证待办」第 22 条，因此 H-4 暂不标记为生产验收完成。

#### H-5 推荐执行顺序与阶段闸门

1. **先执行 H-0.1 + H-0.2**：完成密码生产核验、LLM/微信权限止血和双用户回归；未通过隔离测试，不进入重试与后台任务扩展。
2. **再执行 H-1 + H-2**：微信和 LLM 可按模块拆分小步提交，但共享租户上下文，避免各自形成新的全局单例。
3. **随后执行 H-3**：先清理注入重复，再做存量迁移和语义合并，每步均可回滚。
4. **最后执行 H-4**：以固定评测集验证产品行为，再逐步接入主动 Research，避免把“可信”实现成不可控的额外 Agent 循环。
5. 每个子阶段均按“复现/测试 → 最小修改 → 双用户与故障回归 → 生产验证 → 更新本文件状态”收尾；详细操作流水写入 `ai-coding-journal.md`。

> **融入原则**：开源方案的落地不是"原计划做完再优化"，而是在各阶段规划中**渐进融入**。
> 详见 [review-of-architecture.md](./review-of-architecture.md)

### 阶段C：Summary→Journal 合并 + Daily Journal 升级（规范 07/15）— ✅ 已完成

> 已于 2026-08-01 完成，详见上方「已完成阶段」摘要。

### 阶段D-续：数据网络化 — ✅ 已完成（2026-08-01）

> D-N1 双向关联 / D-N2 Node 自相似组合 / D-N3 关系图谱 / D-N4 Properties 深化 已全部完成。
> 核心思路、关键决定与详细实施记录见上方「已完成阶段」摘要 + [ai-coding-journal.md](./ai-coding-journal.md)。

### L2 分层记忆 - 阶段2：话题感知筛选
- Embedding 生成：调用 LLM provider 的 embedding API（智谱 embedding-2 / OpenAI text-embedding-3-small）
- 向量存储：JSON 数组存入 `conversation_summaries.embedding` 字段
- 语义相似度检索：纯 JS cosine similarity（不引入新依赖）
- 话题边界检测：作为压缩触发条件之一
- 相关性阈值：cosine > 0.7 视为相关
- SummaryService.getSummariesForContext 改为按相关性筛选

### L2 分层记忆 - 阶段3：主动检索
- LLM Tool Call：定义 `search_history` tool，LLM 判断需要时主动调用
- 前端关键词触发：检测"上次"/"之前"/"我们聊过"等关键词
- 摘要知识库 API：`/summaries/search` 支持关键词+语义混合检索
- 前端摘要查看界面：MemoryKnowledge 页面新增"摘要"Tab

### Phase 4 后续
- **Step 2**: Knowledge Event 化（知识事件溯源）— ✅ 2026-11-26 完成（详见上方 Phase 4 Step 2）
- **Step 3**: Project System（项目时间线、任务管理、决策追踪）— ✅ 2026-11-26 完成（详见上方 Phase 4 Step 3）

### 阶段E：辅助系统（规范 07/15/16）

> E1（多用户系统 + JWT 认证 + 前端个人中心）已于 2026-08-02 完成，详见上方「已完成阶段」摘要。
> E2（通知系统：定时提醒 / 事件触发 / 主动推送）已于 2026-11-26 完成，详见下方「阶段E2」。

- E2 通知系统（定时提醒、事件触发、主动推送）— ✅ 2026-11-26 完成（详见上方「已完成阶段」摘要）
- E3 研究系统（外部信息检索、知识发现）— ✅ 2026-12-01 完成（详见上方「已完成阶段」摘要）
- E4 规划系统（目标拆解、任务编排、进度跟踪）— ✅ 2026-12-01 完成（详见下方「阶段E4」）
- E5 审查系统（自动 Review、问题检测、改进建议）— ✅ 2026-12-01 完成（详见下方「阶段E5」）

### 阶段F：配置/多模态
- 配置版本化与迁移（LLM Provider / Model 配置的版本控制）
- 多模态输入（图片 / PDF / 音频解析与对话）

### 阶段D 保留项（暂不实现）

| 开源方案 | 借鉴点 | 决策 |
|----------|--------|------|
| **OpenHands** | Plan→Execute→Observe→Retry Agent 循环 | 🔒 保留项：未来用于自动整理知识/生成 Review/执行任务 |
| **LobeChat / MCP** | Provider 抽象 + Tool 接入 | 🔒 保留项：未来 Tool 接口 + Registry + 内置工具 + MCP 协议适配 |
| **LLM 多 Agent** | Multi-Agent 协作 | 🔒 架构原则：**先做 Single Assistant + Multiple Modules**，不要过早引入 |

### 阶段D 技术债：review 暂不实施，但需追踪（review P2-P5）

> review-of-progress 明确指出"现阶段不需要做、不需要改、可以接受"的事项，但不能因此失忆——这些是**已识别的技术债**，等数据增长 / 用户量上来时再回头处理。

| 编号 | 事项 | review 优先级 | 触发条件（何时需要回头） | 解决方向 |
|------|------|--------------|--------------------------|----------|
| **D-T1** | MemoryConflictResolver 字符串规则误判风险 | ⭐⭐⭐ | 出现 3+ 次"被错判为冲突但实际不冲突"的 memory | 升级路径：规则初筛 → LLM conflict judge → archive |
| **D-T2** | ThinkingPipeline 性能瓶颈 | ⭐⭐ | memory > 2000 条 / conversation > 5000 条 / knowledge > 10000 条 | embedding index + hybrid search + memory partition |
| **D-T3** | TypeScript `any` 类型使用 | ⭐⭐ | 新功能 PR 中"any 数量"指标恶化 | `unknown` + 类型守卫渐进替换 |
| **D-T4** | SQLite schema migration 方式（applyMigrations 用 try-catch 静默吞错） | ⭐⭐ | 已有 30+ 条 migration / 出现"找不到迁移"或"重复迁移"问题 | 引入 `database_versions` 表，按 v1/v2/v3 顺序执行 |
| **D-T5** | setInterval 5s 兜底保存的"内存数据库 → 磁盘"序列化开销 | ⭐⭐ | 5s 周期内 export 超过 100ms | D-P8-A 落地后大幅缓解；如仍存在可考虑 sql.js `getFile()` 增量导出 |

**追踪规则**：
- 每次重大重构前先看 D-T 列表，避免"重复造轮子"
- 每个 D-T 项都有明确的"触发条件"——条件满足时升级为 D-P9/D-P10
- 不主动 schedule 任何 D-T 项（避免过早优化）

### 阶段G：Git-like 完善需求（先不实现，未来再看）

> **状态**：🔒 暂不实现，仅作记录。等 Node 统一迁移（阶段 2-5）全部完成后，回头评估是否启动。
>
> **背景**：2026-08-02 审查当前 Git-like 机制（[MemoryEventService.ts](../../backend/src/event/services/MemoryEventService.ts) + [MemoryProjection.ts](../../backend/src/event/projection/MemoryProjection.ts) + [ComposedGraph.ts](../../backend/src/utils/ComposedGraph.ts)）发现的可溯源缺口。
>
> **当前已达成（无需改动）**：
> - 单个 Memory Node 的创建/修改/归档完整事件链（old/new/reason）
> - 任意时间点单 Node 内容快照重建（projectAtTime）
> - 事务化写入 + 失败回滚（DB 改了事件没记 → 自动回滚 DB）
> - 软删除（archive）而非物理删除
> - 组合 Node 写入前环检测（DFS + 路径栈）
> - 子节点变更 → 父节点 version 级联递增（propagateVersionToParents）
> - 组合 Node 在 system prompt 中的实时渲染（expandComposedChildren 三层截断保护）
>
> **待完善缺口（按严重度排序）**：

| 编号 | 缺口 | 当前行为 | 影响 | 修复方向 |
|------|------|---------|------|---------|
| **G-G1** | properties/composedOf/links 变化不写事件 | [MemoryEventService.updateProperties#L349-L353](../../backend/src/event/services/MemoryEventService.ts#L349-L353) 注释明确"不写事件 - 属于配置层面" | "用户的 trust 从 LLM_INFERRED 改成 USER_EXPLICIT 了吗""什么时候把某 Node 加入 composedOf 了"→ 查不到原因 | 新增 `MemoryPropertiesUpdated` / `MemoryComposedOfUpdated` 事件类型 |
| **G-G2** | bumpVersion 不写事件 | [SQLiteMemoryRepository.bumpVersion#L459-L464](../../backend/src/adapter/sqlite/SQLiteMemoryRepository.ts#L459-L464) 仅 version+1，不 append event | 父 P version 从 3→4 看不出是因为子 C 变了还是手动 bump | 新增 `MemoryVersionPropagated` 事件，payload 写 `{childId, childEventId}` |
| **G-G3** | unarchive 不写事件 | [SQLiteMemoryRepository.unarchive#L257-L262](../../backend/src/adapter/sqlite/SQLiteMemoryRepository.ts#L257-L262) 仅改 archived=0 | 完整生命周期事件链断了：Created → Updated → Archived → ???（恢复使用了但事件流没记录） | 新增 `MemoryRestored` 事件类型 |
| **G-G4** | 组合 Node 历史快照 API 未封装 | [MemoryProjection.projectAtTime](../../backend/src/event/projection/MemoryProjection.ts#L73-L101) 只重建单个 Node 自身 content | 要获得 P+C1+G1 三层在 2026-08-01 的完整样子，需手动分别调 projectAtTime 再拼接 | 新增 `projectSubtreeAtTime(rootId, time)` 递归方法 |
| **G-G5** | Entity/Knowledge/Project 等未接入事件系统 | [Event.ts EventEntityType](../../backend/src/event/entities/Event.ts#L2) 仅 'memory'/'knowledge'/'conversation'/'project'/'task'；Entity 完全未接入 | Spec 统一到 Node 后这部分是空白，非 Memory 类 Node 不可溯源 | 阶段 2-5 Node 迁移时同步扩展 EventEntityType |
| **G-G6** | 冲突归档事件缺关联 | MemoryConflictResolver.archiveConflictingBySubject 直接 archive，MemoryArchived 事件 reason 只写归档原因 | "这条记忆是被哪条新记忆触发的冲突归档"无显式关联 | 新增 `MemoryConflictedAndArchived` 事件，payload 加 `{byMemoryId, conflictType}` |
| **G-G7** | Markdown 文件层无版本化 | DB+MD 双写，Markdown 成功写入无版本化 | 文件层历史依赖外部 Git（项目仓库自带 .git） | 建议依赖外部 Git，不内置文件层版本。文档说明即可 |

> **追踪规则**：
> - 不主动 schedule 任何 G-G 项（避免过早优化）
> - 等 Node 统一迁移完成后，G-G5 自然解决（迁移时同步扩展事件系统）
> - G-G1/G-G2/G-G3 是一组（都是"补充事件类型"），可一起做
> - G-G4 依赖 G-G1（需要 composedOf 事件才能正确重建子树历史）
> - G-G7 是文档层面决策，无需代码改动

### 阶段2：Node 统一迁移 - Entity → Node（2026-08-02 Phase 1-5 完成）

> **核心思路**：把 `memory_entities` + `memory_entity_links` 两张表的数据迁移到 `memory_items`（type=entity_*）+ `memory_relations`（type=subject/object/related/mentioned），让 Entity 也成为 Node 的一种。
> **架构决定**：激进完全 Node 化 / 新增 `memory_items.name` 列（COLLATE NOCASE 唯一索引）/ 用 `memory_relations` 表替代 `memory_entity_links`
> **详细实施记录**（含数据模型映射表）见 [ai-coding-journal.md](./ai-coding-journal.md)。

#### Phase 1-5 完成内容（全部 ✅）

- **Phase 1** Schema + 类型定义：MemoryType 扩展 entity_* 枚举 + 双向映射；RELATION_TYPES 合并 ENTITY_LINK_ROLES；`memory_items.name` 列 + 唯一索引 migration
- **Phase 2** SQLiteEntityRepository 重写：改读写 `memory_items`（type=entity_*）+ `memory_relations`，接口保持不变
- **Phase 3** 数据迁移脚本 + 旧表引用审计：20 entity Node + 33 relation 迁移成功；生产代码无直接 SQL 查旧表
- **Phase 4** Service 重构（抽象层透明实现）：EntityExtractor 无代码改动；MemoryExtractor 主路径解耦至 PostProcessingService，删除冗余触发
- **Phase 5** API + 前端适配（抽象层透明实现）：`/entities` 路由 / 前端实体 Tab / client.ts 类型均无代码改动

#### Phase 6: 清理旧表 — ⏳ 待执行（待用户确认，有数据丢失风险需先备份）

| 编号 | 清理项 | 风险 |
|------|--------|------|
| **C-1** | `schema.sql` 删除旧表定义 | 低 |
| **C-2** | migration `drop_legacy_entity_tables` 删除已有库旧表 | 中（旧数据已迁移） |
| **C-3** | 删除两个一次性迁移/验证脚本 | 低 |
| **C-4** | `tests/helpers/db.ts` 清理列表删旧表 | 低 |
| **C-5** | `types/index.ts` 旧表历史注释清理 | 无 |

#### 验证状态

- ✅ TypeScript 类型检查：0 错误
- ✅ Jest 测试：15 套件 / 153 用例全通过
- ✅ 实际数据库迁移验证：20 entity Node + 33 relation 迁移成功，name 唯一性 ✓
- ✅ 抽样检查：邓宇 / 小宇 / 王者荣耀 等 entity Node 字段正确

### 阶段E1：多用户系统 + JWT 认证 + 前端个人中心（2026-08-02 完成）

> **核心思路**：从单用户模式升级为多用户系统，实现 Zero Trust Identity 认证 + 租户数据隔离 + 知识双端绑定用户。
> **设计原则**：显式身份 / 默认拒绝 / 租户上下文 / 审计痕迹。
> **统一约定**：所有业务方法末尾追加 `userId?: string` —— 不传 = 后台全局；传 'default' = 单用户兼容池；真实用户 = 专属隔离。
> **详细实施记录**见 [ai-coding-journal.md](./ai-coding-journal.md)。

#### E1-1 ~ E1-8 完成内容（全部 ✅）

- **E1-1 后端类型与数据模型**：`User` / `JWTPayload` / `PublicUser` 等接口；核心业务表加 `user_id` 字段（FK users ON DELETE CASCADE）+ `idx_*_user_id` 索引
- **E1-2 JWT 认证**：`jwtAuth.ts`（签发/验证/密钥派生）+ `password.ts`（scrypt 哈希 + timing-safe 比较）；三级认证（JWT Bearer → API_TOKEN 管理员 → 开发 guest）+ 公开路径白名单 + 恒定时间比较防枚举
- **E1-3 用户管理 API**：注册 / 登录 / me / 改密码 / 绑定查询 / 微信解绑 / 登出；`resolveUserId` 统一解析业务 user_id
- **E1-4 租户数据隔离 + 知识双端绑定**：DB 层查询加 `WHERE user_id = ?`；文件层 `MarkdownWriter/Reader.withUserScope(userId)` 写入 `data/users/{user_id}/`；AssistantCore 方法贯穿 userId
- **E1-5 前端登录/注册/个人中心**：`client.ts` 用户 API + Axios 拦截器注入 Bearer Token + 401 跳转；`Login.tsx` 三模式；`SettingsPage.tsx` 四 Tab（资料/安全/绑定/环境）；App 路由守卫
- **E1-6 chat 管线按用户归属**：ThinkingPipeline / PostProcessingService / MemoryExtractor / JournalService / ConversationArchiver / WechatBot / 路由层全穿 userId
- **E1-7 前端微信扫码登录机器人**：`qrcode` 依赖 + 二维码渲染 + 2s 轮询状态机（wait/scaned/confirmed/expired）
- **E1-8 剩余服务租户隔离补全**：g1 事件 / g3 SyncManager+memory 文件 / g4 entities / g5 relations / g6 journals / g7 审计日志 / g8 conflicts+projects 全链路透传；f1 前端顶栏头像按钮进入个人中心
- **E1-9 微信绑定多用户扫码优化**：修复"已有机器人在线时点生成二维码不出图"UX 问题；`startLogin({ force: true })` 强制重新扫码参数（后端 AuthService → Channel → API → 前端 client 全链路）；前端「机器人已在线」提示框 + `/bind` 绑定流程说明 + 「强制重新扫码」按钮；技术笔记补充 force 参数与多用户绑定说明

#### 验证状态

- ✅ TypeScript 类型检查：前后端均 0 错误
- ✅ Jest 测试：15 套件 / 153 用例全通过（含记忆提取 / 事件 / 关系图谱回归）
- ✅ 端到端 API 测试：注册（201）/ 登录签发 JWT（200）/ 未认证 401 / 带 Token 获取用户信息（200）/ 修改用户名（200）/ 绑定信息查询（200）/ 退出登录（200）
- ✅ 认证模式兼容：JWT Bearer Token 与 API_TOKEN 管理员模式向后兼容，开发模式匿名 guest 兜底
- ✅ 临时验证脚本清理：删除 `check-migrations.cjs` / `check-users*.cjs` / `test-user.cjs` / `test-alter.cjs`（未被引用，纯开发期调试用）
- ✅ E1-9 回归：前后端 typecheck 0 错误；force=true 时二维码正常生成；force=false 复用 active 凭证时前端显示「机器人已在线」提示

#### E1-10 微信渠道实测验证（2026-08-03）

> **背景**：2026-08-03 现场实机验证（多账号扫码 / 重复扫码顶替 / bot 存活探测），纠正了早期文档中"一个 bot 可服务多个微信用户"的错误假设。完整协议结论见 [wechat-integration.md](../../technical_notes/wechat-integration.md#13-核心工作模型2026-08-03-实测验证)。

- **实测确认**：
  - 二维码 = 一次性绑定确认票据：一个码只能被一个微信账号确认成功一次，确认后作废（其他账号再扫显示"已过期"）
  - 机器人 = 专属消息信道：一个微信账号同一时刻只能有一个有效 bot；重复扫码 = 新 bot 顶替旧 bot，旧 bot 立即失效（getupdates 返回 `session timeout`）
  - 多用户连接：N 个账号需要各自扫码建 bot，各自 `/bind` 绑定，互不干扰（旧假设"一个 bot 服务多用户"已被推翻）
- **发现待修复代码项（W-1 ~ W-3，本次仅记录，未编码）**：
  - **W-1**：[WechatBot.ts](../../backend/src/wechat/WechatBot.ts) 主循环外层判断 `resp.ret !== undefined && resp.ret !== 0`，但微信 session 失效只返回 `{"errcode":-14}`（无 ret 字段）→ `-14` 失效检测永不触发，死 bot 一直保持 active、进程空转。修复方向：把 `errcode === -14` 检测移到外层条件之前，或改为 `resp.ret !== 0 || resp.errcode !== undefined` 统一进入错误分支
  - **W-2**：重复扫码后旧凭证不自动清理 → 凭证表膨胀。修复方向：同一微信账号扫码确认时，将旧 active 凭证标记 expired / 删除
  - **W-3**：`wechat_bindings.wechat_account_id` 不会随重复扫码更新（仍指向已失效旧 bot）。修复方向：重扫码确认后按 wechat_user_id 更新绑定记录
- **僵尸凭证清理建议**：实测 5 个凭证中仅 2 个存活，建议删除 3 个已失效凭证（见下方验证待办第 5 条）

#### E1-11 微信绑定安全加固（方案A：一次性绑定码）✅ 已完成（2026-11-25）

> **背景**：`/bind <ai_user_id>` 存在严重安全缺陷——原 [WechatBot.ts](../../backend/src/wechat/WechatBot.ts) 只校验 ai_user_id 存在，不校验发消息者身份。任何微信账号只要知道他人 ai_user_id（固定 UUID）即可冒名绑定，以受害者身份对话、读取其记忆/知识并写入污染数据（详见 [wechat-integration.md 10 节安全警告](../../technical_notes/wechat-integration.md)）。
> **方案（用户已确认方向 A）**：绑定凭据从"固定公开的 ai_user_id"改为"网页端生成的一次性绑定码"，`/bind` 不再接受 ai_user_id。

- **流程设计（已落地）**：网页个人中心（JWT 已认证）点"生成绑定码" → 后端生成 8 位随机短码（约 10 分钟有效、一次性）并与生成者预关联 → 微信发 `/bind <码>` → Bot 核销后绑定成功立即作废
- **后端实现**：
  - 新增 `wechat_bind_codes` 表（`code` 唯一、`ai_user_id` 预关联、`expires_at` 过期、`used_at` 核销标记）+ `idx_wechat_bind_codes_expires_at` 索引；schema.sql 与 `database.ts` 迁移同步
  - 新增 [WechatBindCodeRepository](../../backend/src/repository/WechatRepository.ts)（`create` / `consume`）与 [SQLiteWechatBindCodeRepository](../../backend/src/adapter/sqlite/SQLiteWechatRepository.ts)：32 进制无易混淆字母表、`randomBytes` 取模无偏；核销用 `UPDATE ... WHERE used_at IS NULL` 条件更新保证并发下只有一次成功；生成时顺带清理过期码
  - 类型新增 `WechatBindCode` / `WECHAT_BIND_CODE_TTL_MS` / `WECHAT_BIND_CODE_LENGTH`
  - [WechatBot.ts](../../backend/src/wechat/WechatBot.ts) 的 `/bind` 改为核销绑定码：无效/过期/已使用统一提示重新生成；未绑定提示与 `/help`、`/clear` 文案同步更新；`WechatChannel` / `server.ts` 完成仓储接线
  - 新增 `POST /users/me/wechat/bind-code`（JWT 已认证）生成绑定码，返回 `{ code, expiresAt, ttlMs }`
- **前端实现**：[SettingsPage.tsx](../../frontend/src/components/SettingsPage.tsx) 绑定 Tab 第 2 步改为"生成一次性绑定码"——展示绑定码 + 复制按钮 + 有效期，第 3 步指引发送 `/bind <绑定码>`；移除页面中"你的 AI 用户 ID"与 `/bind <ai_user_id>` 指引
- **验证**：前后端 TypeScript typecheck 0 错误；Jest 18 套件 / 190 用例全通过（新增 `tests/wechat-bind-code.test.ts` 覆盖一次性核销、重放失败、大小写归一、过期失效、无效码）
- **待手工验证**：真实扫码 + 微信发码链路未做端到端实测，步骤见下方「验证待办」第 7 条

### 阶段E2：通知系统（规范 19）✅ 已完成（2026-11-26）

> **核心思路**：Notification 只负责"最后一步：发送"（规范 19.20）——待提醒事项由用户显式创建或领域事件产生，通知服务负责排队、去重、低打扰与推送。
> **详细实施记录**见 [ai-coding-journal.md](./ai-coding-journal.md)。

- **数据模型**：`notifications` 表（type / priority / status / scheduled_at / dedup_key / source_type / source_id / metadata）+ `notification_settings` 表（enabled / 静默时段），schema.sql 与 database.ts 迁移同步
- **仓储层**：`NotificationRepository` / `NotificationSettingsRepository` + SQLite 实现（到点查询按优先级排序、去重窗口检查、按来源批量取消、设置 upsert）
- **服务层** `NotificationService`：
  - 定时提醒：`dispatchDue()` 到点派发 + `startDispatcher()` 30s 轮询
  - 去重：同一 `dedup_key` 24h 内只创建一次（规范 19.15）
  - 低打扰：用户开关 + 静默时段（支持跨午夜，`critical` 可穿透），静默期内自动顺延到结束时间（规范 19.14/19.17）
  - 主动推送：内存订阅中心，SSE 按 userId 隔离推送
- **事件触发** `NotificationEventBridge`：订阅 `EventService.onAppend` —— 任务创建/改期 → 截止提醒（提前 1 天）；任务完成/取消/删除 → 撤销未发送提醒；项目进入 `blocked` → 风险提示（每项目每天最多一条）
- **API**：`GET/POST /notifications`、`GET/PUT /notifications/settings`、`GET /notifications/stream`（SSE）、`POST /notifications/dispatch`（手动派发）、`GET /notifications/:id`、`PUT /:id/read|dismiss|cancel`、`DELETE /:id`
- **生命周期**：派发器随 server 启动，SIGTERM/SIGINT 时停止；事件桥在 `initServices` 中装配
- **前端入口（2026-12-01）**：`NotificationsPage`（列表 / 已读忽略取消删除 / 新建提醒 / 设置 / SSE 实时插入）+ 聊天顶栏 `NotificationBell` 未读角标；验证步骤见「验证待办」第 13 条

### 阶段E3：研究系统（规范 16）✅ 已完成（2026-12-01）

> **核心思路**：研究系统只负责"收集信息、验证事实、分析证据"，输出 Evidence 而非答案（规范 16.1/16.10）；Assistant 再基于记忆/知识/证据综合回复。
> **详细实施记录**见 [ai-coding-journal.md](./ai-coding-journal.md)。

- **数据模型**：`research_records` 表（question / plan / status / confidence / conclusion / risks / recommendation / sources JSON / evidence JSON / tags JSON / project_id / knowledge_id / reviewed_at），schema.sql 与 database.ts 迁移同步
- **仓储层**：`ResearchRepository` + `SQLiteResearchRepository`（CRUD / 按状态与项目过滤 / 待复审查询；JSON 列安全解析，脏数据降级为空数组）
- **外部来源抓取** `WebContentFetcher`（仅 Node 内置 fetch，无新依赖）：
  - `fetchPage`：15s 超时、UA 头、HTML 噪声标签（script/style/nav/footer 等）剔除、实体解码、空白压缩、正文截断 6000 字符
  - `classifySource`：按域名/路径启发式识别官方文档 / 学术 / 行业报告 / 开源社区 / 论坛 / 社交 / 新闻 / 博客，并按规范 16.6 赋权
  - `search`：可选外部检索，读取 `RESEARCH_SEARCH_ENDPOINT`（SearXNG 兼容 JSON）+ `RESEARCH_SEARCH_TOKEN`；未配置时明确提示改用 urls
- **服务层** `ResearchService`（规范 16.3 生命周期）：
  - `collect`：urls 与 search_query 合并去重 → 并发抓取（单条失败保留 `status=failed` 与原因）→ 按可信度排序 → 上限 10 条来源 → 状态置 `collected`
  - `synthesize`：把来源正文按预算拼入提示词，要求交叉验证、区分事实与推断、证据必须回溯来源；解析 JSON 得到 conclusion / risks / recommendation / confidence / evidence，证据回填记录内 `source_id`；解析失败降级为"原文作结论 + low"
  - `buildReport`：渲染人类可读报告（结论 / 依据 / 风险 / 建议 / 来源，规范 16.17）
  - `promoteToKnowledge`：仅 `synthesized` 可晋升，写入 `knowledge_items`（category=research，source=`research:<id>`，properties 带 researchId/confidence/来源数）；幂等，优先走 `KnowledgeEventService` 落事件
  - `review` / `listStale`：过期复审（默认 180 天，规范 16.16）
- **模型选择**：复用后台任务模型策略 + fallback 链，不硬编码模型；无可用 Provider 时 `clearLLM()` 退化为"仅收集来源"
- **API**：`GET/POST /research`、`GET /research/stale`、`GET/PUT/DELETE /research/:id`、`POST /:id/collect|synthesize|promote|review`、`GET /:id/report`
- **事件溯源（2026-12-01 补齐）**：`ResearchEventService` + `ResearchProjection` 接入 Event Sourcing；研究创建/更新/删除写 `ResearchCreated/Updated/Archived` 事件，`GET /research/:id/history` 与 `GET /research/:id/projection?at=` 支持历史与按时间回放；sources / evidence / tags 为集合型字段不写事件（与知识 properties 同一约定）
- **前端入口（2026-12-01）**：`ResearchPage`（创建 / 收集来源 / 综合证据 / 报告 / 晋升知识 / 复审 + 状态与可信度调整），聊天顶栏显微镜图标进入；验证步骤见「验证待办」第 17 条
- **提示词同步**：`needsResearch` 指令不再声称"系统未集成外部研究工具"，改为引导用户在研究模块补充资料后再下结论
- **验证**：后端 TypeScript 0 错误；Jest 23 套件 / 229 用例全通过（新增 `tests/research.test.ts` 9 用例：CRUD/租户隔离、HTML 清洗与来源分类、失败来源与重复 URL、未配置搜索、JSON 综合与证据回溯、综合前置校验、知识晋升幂等、过期复审、报告渲染）
- **已知局限（本阶段有意保留）**：
  - 前端为接口能力的可视化外壳：搜索发现依赖后端检索端点，报告为 Markdown 原样渲染，来源只展示摘要，验证步骤见「验证待办」第 17 条
  - 外部"发现"依赖用户自建 SearXNG 兼容端点，未内置搜索服务商适配
  - 聊天链路未自动触发研究（needsResearch 仍只做提示，不自动收集证据）
  - 研究事件仅追踪 question / plan / status / confidence / conclusion / risks / recommendation / project_id / knowledge_id / reviewed_at，sources / evidence / tags 不写事件；晋升只写入 `knowledge_items`，不生成 Markdown 知识文件
  - 来源分类为域名启发式；不支持 PDF 解析与 JS 渲染页面；无 embedding 检索与自动定时复审

### 阶段E4：规划系统（规范 17）✅ 已完成（2026-12-01）

> **核心思路**：规划不是生成漂亮计划，而是帮助用户持续推进目标（规范 17.1/17.20）。落地 Vision → Goal → Project → Milestone → Task → Next Action 层级：Project/Task 复用既有表，Goal/Milestone 新增；拆解只"提议"，用户确认后才落库（规范 17.18）。
> **详细实施记录**见 [ai-coding-journal.md](./ai-coding-journal.md)。

- **数据模型**：`planning_goals`（level=vision/goal、parent_id、success_criteria、status）与 `planning_milestones`（project_id、goal_id、status、due_date、sort_order）；`projects.goal_id` 建立 Goal → Project 关联；`tasks` 新增 `milestone_id` / `depends_on`(JSON) / `sort_order`。schema.sql 与 database.ts 迁移同步
- **仓储层**：`PlanningRepository` + `SQLitePlanningRepository`（目标/里程碑 CRUD、项目关联/解绑、删除目标时清理子目标与关联）；`SQLiteProjectRepository` 扩展任务规划字段与依赖 JSON 解析；项目删除时同步清理里程碑
- **服务层** `PlanningService`：
  - **目标**：Vision/Goal 层级校验（Vision 无上级、Goal 只能挂 Vision）、状态流转、租户隔离
  - **目标拆解**：`proposeBreakdown` 调用后台模型策略 + fallback 链，要求输出"里程碑 + 任务 + 依赖下标"JSON，并归一优先级、过滤空标题/越界依赖/自引用；`applyBreakdown` 两阶段写入（先建任务拿 ID 再回填 depends_on），失败自动回滚，成功后建立 Goal → Project 关联
  - **任务编排**：`updateTaskPlan` 设置里程碑/依赖/排序；拒绝自依赖、跨项目依赖与依赖环（DFS）
  - **进度跟踪**：`getProjectProgress` 输出完成率、里程碑进度、唯一 Next Action、可执行任务、阻塞任务与健康度；`getGoalProgress` 跨项目汇总；`getOverview` 返回目标 + 项目总览
  - **健康度**：completed / blocked / at_risk / stalled / healthy（综合完成度、项目状态、依赖阻塞、逾期与 14 天活跃度）
- **模型选择**：复用后台任务模型策略 + fallback 链，不硬编码模型；无可用 Provider 时 `clearLLM()` 退化为"仅手工规划"
- **API**：`GET/POST /planning/goals`、`GET/PUT/DELETE /planning/goals/:id`、`GET /planning/goals/:id/progress`、`POST/DELETE /planning/goals/:id/projects`、`POST /planning/goals/:id/breakdown`、`POST /planning/goals/:id/breakdown/apply`、`GET/POST /planning/milestones`、`PUT/DELETE /planning/milestones/:id`、`PUT /planning/tasks/:taskId/plan`、`GET /planning/projects/:projectId/progress`、`GET /planning/projects/:projectId/next-action`、`GET /planning/overview`
- **事件溯源（2026-12-01 补齐）**：`GoalEventService` / `MilestoneEventService` + `PlanningProjection` 接入 Event Sourcing；目标/里程碑创建、更新、删除写 `GoalCreated/Updated/Archived`、`MilestoneCreated/Updated/Archived` 事件；`GET /planning/goals/:id/history|timeline|projection?at=` 与 `GET /planning/milestones/:id/history|projection?at=` 支持历史、目标时间线（聚合关联里程碑）与按时间回放
- **前端入口（2026-12-01）**：`PlanningPage`（目标与里程碑 / 拆解提议与确认 / 任务编排 / 项目进度与 Next Action），聊天顶栏靶心图标进入；验证步骤见「验证待办」第 17 条
- **提示词同步**：`needsPlan` 指令补充"系统已提供规划模块（目标/里程碑/任务依赖/进度跟踪）"，引导用户在规划模块长期跟踪，而不是只在聊天里输出一次性步骤
- **验证**：后端 TypeScript 0 错误；Jest 24 套件 / 237 用例全通过（新增 `tests/planning.test.ts` 8 用例：目标 CRUD/层级/租户、里程碑归属、依赖编排与环检测、进度与 Next Action、阻塞放行、目标汇总、LLM 拆解与应用、拆解失败回滚）
- **已知局限（本阶段有意保留）**：
  - 拆解提议只能整体应用或整体丢弃，暂不支持逐条删改；任务依赖使用多选列表框，任务多时体验一般；验证步骤见「验证待办」第 17 条
  - 规划目标/里程碑事件只追踪内容与状态类字段，parent_id / goal_id / sort_order 属关联与排序元数据不写事件；任务继续沿用 TaskCreated/TaskUpdated 事件
  - 目标与项目的关联（`projects.goal_id`）为连接字段，不写事件
  - 任务状态变化会自动推进/回退里程碑状态（2026-12-01 补齐），但调整任务归属里程碑与删除任务暂不触发重算；目标进度为实时聚合，无需额外写库
  - 无多项目资源冲突排程、无日历整合、无自动周期复盘（规范 17.14/17.15/17.17 留待后续）
  - 聊天链路不会自动调用拆解（needsPlan 仅做提示）；拆解质量取决于模型能力

### 阶段E5：审查系统（规范 18）✅ 已完成（2026-12-01）

> **核心思路**：审查不是生成总结，而是帮助用户从事实中发现问题、识别规律并明确下一步（规范 18.1/18.2/18.20）。E5 采用"确定性分析优先"：事实收集 → 规则化问题检测 → 长期模式识别 → 可执行建议 / Next Action / 知识沉淀候选；不依赖聊天记录，也不对用户做价值评判，最终采纳权属于用户（规范 18.15/18.21）。
> **详细实施记录**见 [ai-coding-journal.md](./ai-coding-journal.md)。

- **数据模型**：`review_records` 表（level / status / project_id / period_start / period_end / title / summary / facts / issues / patterns / suggestions / next_actions / promotions / reflections），结构化字段以 JSON 保存；schema.sql 与 database.ts 迁移同步
- **仓储层**：`ReviewRepository` + `SQLiteReviewRepository`（创建 / 按 id 查询 / 按用户与层级/项目过滤 / 更新状态与摘要 / 删除；JSON 列安全解析，脏数据降级为空数组/空对象）
- **服务层** `ReviewService`（规范 18.3/18.11/18.14/18.15/18.17/18.18/18.19）：
  - **事实收集**：按审查层级汇总 Project / Task / Decision / Knowledge / Research / Journal / Planning（Goal、Milestone）/ Memory 的数量与状态；项目级审查从项目创建时间开始，时间型审查按层级回推（event/daily=1 天、weekly=7、monthly=30、quarterly=90、yearly=365），显式 `period_start/period_end` 优先
  - **问题检测**（规则化、附带证据）：逾期任务（按逾期天数分级）、依赖阻塞任务、blocked 项目、停滞项目（14 天无活动且有未完成任务）、逾期里程碑、停滞目标（30 天未更新）、过期研究（180 天未复审）
  - **长期模式**：重复逾期、整体完成率偏低（≥5 个任务且完成率 <30%）、WIP 过载、同时推进项目过多、知识积累方向（按 category 汇总 Top 3）、研究结论待复审堆积
  - **改进建议**：每条建议都绑定具体问题或模式，包含任务/项目标题与事实证据；不做空泛评价
  - **Next Action**：从依赖已满足的 pending/in_progress 任务中按"优先级 → 截止日期 → 排序 → 创建时间"推导，最多返回 3 条
  - **知识沉淀候选**：已综合且中/高可信、尚未晋升的研究 → Knowledge；已完成且有决策的项目 → Best Practice
  - **反思问题**：按检测结果动态生成，启发为主，最多 5 条
  - **报告** `buildReport`：概述 / 事实数据 / 问题检测 / 长期模式 / 改进建议 / Next Action / 知识沉淀建议 / 反思问题（Markdown）
- **模型选择**：本阶段不调用 LLM，审查结论完全来自事实与确定性规则，避免幻觉；后续如需自然语言润色再复用后台模型策略
- **API**：`GET/POST /reviews`、`GET/PUT/DELETE /reviews/:id`、`GET /reviews/:id/report`
- **前端入口（2026-12-01）**：`ReviewsPage`（生成 / 层级过滤列表 / 详情 / 报告 / 摘要与状态更新），聊天顶栏剪贴板图标进入；验证步骤见「验证待办」第 17 条
- **验证**：后端 TypeScript 0 错误；Jest 25 套件 / 245 用例全通过（新增 `tests/review.test.ts` 8 用例：逾期与依赖阻塞、项目级范围与校验、四类问题检测、六类长期模式与研究沉淀、项目最佳实践候选、报告渲染、租户隔离与状态更新、显式时间区间）
- **顺手修复**：`SQLiteKnowledgeRepository.findAll(userId)` 原先把租户条件拼在 `ORDER BY` 之后导致 SQL 语法错误，已改为在排序前拼接 WHERE（审查系统按用户读取知识时触发）
- **已知局限（本阶段有意保留）**：
  - 前端只展示生成时快照，不随业务数据自动刷新；无分页与搜索；验证步骤见「验证待办」第 17 条
  - 审查记录未接入 Event Sourcing；`facts` 为生成时快照，不随业务数据自动刷新
  - 无自动定时审查与主动提醒（规范 18.17 默认不打扰）；需手动调用 `POST /reviews`
  - 问题检测/模式识别为规则与阈值判断，阈值集中在 `types/index.ts` 常量中，尚无个性化学习
  - 知识沉淀候选只"建议"，不会自动写入 Knowledge；研究晋升仍需走 `/research/:id/promote`
  - 决策只能按项目读取，独立决策（无 project_id）暂不纳入统计

### 验证待办

1. **记忆提取系统重构效果验证**：发送包含用户新信息的对话，检查 `profile.md` 是否自动添加结构化条目，验证方案A 是否解决信息漏提取问题
2. **Git-like 改造回归验证**：新对话（猫）归档后提取，检查记忆是否能正确演化（updateContent）而非丢失
3. **D-P7 真实场景验证**（2026-08-01 完整落地，待用户手动测试）：
   - 反幻觉：开新对话问"我妈妈工作地点"，AI 不应再凭空生成"广州市越秀区..."地址
   - 偏好提取：开新对话说"我喜欢玩王者荣耀" → `data/memory/preferences.md` 应出现"游戏偏好：王者荣耀"
   - 跨主题防护：开新对话说"我妈妈叫王芳" → 应新建"妈妈姓名：王芳"，不应 replace 旧"妈妈工作地点：未知"
   - 并列/否定语义：开新对话说"我还有一个小名叫土豆" → 新增"用户其他小名：土豆"（不 replace 旧"用户小名：小宇"）；说"我现在不玩原神了" → 旧"游戏偏好：原神" 被 updateContent 为"游戏偏好：不再玩原神"
4. **D-P9 手动编辑验证**：前端"身份档案"页改"用户姓名"→ 保存 → 等 60s 后验证未被覆盖回旧值；开新对话说"我叫小宇不是陆珺" → DB 只剩一条"用户姓名：小宇"
5. **僵尸微信凭证清理**（E1-10 实测遗留）：删除已实测失效的凭证 `60460ac75c78@im.bot` / `a2ee07042c09@im.bot` / `d886aa1612ae@im.bot`（getupdates 均返回 `session timeout`），保留存活凭证 `7272b6ac1020@im.bot` 与 `3ef6e294de02@im.bot`（需用户确认后再操作）
6. **环境上下文可信度验证**（2026-09-25 修复，待用户实测）：
   - 需先**重启后端**，使 `users` 表 `timezone`/`region` 迁移列生效
   - 网页端问"现在几点 / 今天几号 / 我在哪" → 应准确（不再报过期时间）
   - 微信端问同样问题 → 应给出按用户时区推算的当地时间，并说明是推算
   - 说"我今天入职了" → 记忆条目应为绝对日期（时间锚点生效）
   - `profile.md` 中 `当前日期：2026年9月24日` / `当前时间：2026年8月1日21:31` 两条脏记忆，按用户决定由其在记忆页面手动删除
7. **E1-11 微信一次性绑定码手工验证**（2026-11-26 完成编码，待集中手工测试）：
   - **前置**：重启后端（`wechat_bind_codes` 表在启动迁移中创建）；`WECHAT_ENABLED=true` 并完成一次扫码使机器人在线；网页端使用**已注册账号 JWT 登录**（访客模式不会返回绑定码）
   - **生成**：个人中心 → 账号绑定 → 点「生成绑定码」→ 应显示 8 位大写字母/数字码、复制按钮与「有效期至 HH:mm:ss」；点「复制」应变为「已复制」
   - **正常绑定**：微信向机器人发送 `/bind <绑定码>` → 回复「已绑定到系统用户:<邮箱或用户名>」；刷新网页绑定列表应出现该微信账号；同一个码再发一次 → 回复「绑定码无效、已使用或已过期,请在网页个人中心重新生成」
   - **过期**：生成码后等待超过 10 分钟再发送 → 同上无效提示
   - **错误输入**：`/bind`（无参数）→ 显示用法提示；`/bind ABC`（不存在的码）→ 无效提示；发送**小写**码 → 应绑定成功（大小写归一）
   - **旧方式回归**：`/bind <任一真实 ai_user_id>` → 应被当作无效绑定码拒绝，不再接受 ai_user_id
   - **换绑隔离**：账号 A 绑定并聊几句 → **不解绑**，直接用账号 B 生成的绑定码再发 `/bind <B 的码>` → 机器人回复已绑定到 B；随后再发消息应进入**新会话**（不应看到 A 的对话内容）；检查 `wechat_bindings.conversation_id` 已被清空，网页绑定列表显示为 B
   - **未登录**：不带 JWT 调用 `POST /users/me/wechat/bind-code` → 应返回 401/404，且不返回任何码
   - **落库检查**：`SELECT code, ai_user_id, expires_at, used_at FROM wechat_bind_codes;` 核销后 `used_at` 非空；下一次生成时应清理已过期记录
8. **A4 风险分析手工验证**（2026-11-26 完成编码，待集中手工测试）：
   - **前置**：重启后端；打开后端日志，观察 `[task-context] mode=..., risk=..., needsResearch=..., needsPlan=...` 行
   - **删除类 → high**：网页发"帮我删除记忆里关于妈妈的条目" → 日志 `risk=high`；回复应先说明风险（原因/影响）并建议备份或二次确认，不应直接给出不可逆执行步骤
   - **修改类 → high**：发"帮我改一下项目里的配置"（含修改动词 + 数据对象）→ 日志 `risk=high`
   - **低风险**：发"今天心情不好，想改一下心情"、"测试覆盖率现在多少" → 日志 `risk=low`，回复中不出现风险提示
   - **否定/防御表达**：发"不要删除我的知识库文件"、"怎么防止误删除数据" → `risk=low`（不应误报）
   - **渠道覆盖**：网页（流式）与微信（非流式）各测一条高风险消息，确认两条路径注入一致
   - **预期边界**：纯英文修改类（如 "update the file"）当前不识别数据对象，判为 low（关键词表以中文为主，属已知局限）
9. **Phase 4 Step 2 知识事件溯源手工验证**（2026-11-26 完成编码，待集中手工测试）：
   - **前置**：重启后端（`initServices` 新增第三个参数 `knowledgeRepository`，未重启则 `getKnowledgeEventService()` 返回 null，知识写入会走无事件的降级路径）；准备一个已注册账号的 JWT
   - **说明**：前端「知识库」Tab 读写的是 **Markdown 文件**（`/data/knowledge/*`），不走 `/knowledge` REST；`knowledge_items` 表的写路径目前只有 `/knowledge` 接口，因此本条为接口级验证（Markdown 主写入路径的事件覆盖见第 10 条）
   - **创建**：`POST /knowledge`（body: `{"title":"测试知识","content":"正文","category":"test"}`）→ 201 返回 id；`GET /knowledge/:id/history` → 1 条「创建知识 [test]: 测试知识」；查库 `SELECT event_type, payload FROM events WHERE entity_type='knowledge' AND entity_id='<id>';` → `KnowledgeCreated`
   - **更新**：`PUT /knowledge/:id`（body: `{"title":"改后标题","content":"改后正文"}`）→ history 多一条「更新知识: title: ... → ...; content: ... → ...」；`GET /knowledge/:id/projection` → 返回改后的 title/content；`GET /knowledge/:id/projection?at=<更新前的 ISO 时间>` → 返回旧值
   - **非追踪字段**：`PUT /knowledge/:id`（body: `{"importance":5}`）→ events 不应新增 `KnowledgeUpdated`（properties/composedOf/importance/source 不写事件）
   - **删除**：`DELETE /knowledge/:id` → `SELECT * FROM knowledge_items WHERE id='<id>';` 无行；history 末条「删除知识: 用户删除知识」；`GET /knowledge/:id/projection` → `data: null`
   - **租户隔离**：用账号 B 的 JWT 请求账号 A 的知识 id：`GET /knowledge/:id` → 404；`GET /knowledge/:id/history` → 空数组；`GET /knowledge/:id/projection` → `data: null`（事件按 `user_id` 过滤）
   - **事件文件**：`data/users/<userId>/events/knowledge/<id>.md`（default 用户为 `data/events/knowledge/<id>.md`）应看到追加的事件块
   - **失败注入（可选）**：临时把 `events` 表改为不可写或断库后创建/更新 → 知识行应被回滚（`knowledge_items` 不留残行）；删除则会「行已删但事件缺失」，同时后端日志/errflowX 有上报（预期行为，非 bug）
10. **Phase 4 Step 2 知识 Markdown 主写入路径事件手工验证**（2026-11-26 完成编码，待集中手工测试）：
   - **前置**：重启后端；前端登录**已注册账号**（guest/default 用户事件也落库，但验证租户隔离需要两个真实账号）；准备至少一个 `data/users/<userId>/knowledge/inbox/*.md` 或 `data/knowledge/inbox/*.md` 文件（可由历史数据或手动创建）
   - **首次保存历史知识（基线）**：前端进入「知识库」Tab → 选中一个**存量** md 文件 → 编辑少量文字 → 保存 → 应返回成功；`GET /data/knowledge/events/all` 应出现该文件的 **两条**事件：先 `KnowledgeCreated`（payload.content = 保存前原文，含 `path`），后 `KnowledgeUpdated`（payload.changes 含 `content` 的 old/new，标题变化时另有一条 `title`）
   - **再次保存（普通更新）**：再改一次内容保存 → 只新增一条 `KnowledgeUpdated`；`entity_id` = 文件名去 `.md`（`path` 字段记录租户相对路径，形如 `knowledge/inbox/<id>.md`，不含 `users/<uid>/` 前缀，前缀由文件层按 userId 自动追加）
   - **幂等保存**：不改内容直接点保存 → 不新增任何事件
   - **文件知识投影**：`GET /knowledge/<文件名去 .md>/history` → 返回该文件的时间线；`GET /knowledge/<文件名去 .md>/projection` → 返回最近一次保存后的快照（title/content/path），`?at=<保存前 ISO 时间>` → 返回保存前内容（存量知识首次保存时因基线事件也可回放）
   - **新建文件**：`PUT /data/knowledge/file`（body: `{"path":"knowledge/inbox/<新uuid>.md","content":"# 新知识\n\n正文"}`）→ 文件创建成功 + 一条 `KnowledgeCreated`（title=「新知识」，path=该路径）
   - **事件文件**：`data/users/<userId>/events/knowledge/<id>.md`（default 为 `data/events/knowledge/<id>.md`）应看到追加的事件块
   - **租户隔离**：账号 A 保存后，用账号 B 的 JWT 调 `GET /data/knowledge/events/all` → 不应出现 A 的事件（事件按 `user_id` 过滤）
   - **功能回归**：知识库 Tab 列表 / 查看 / 编辑 / 保存均正常；审计日志仍记录 `UPDATE_KNOWLEDGE`（`GET /data/audit-logs?limit=20`）
   - **失败注入（可选）**：让 events 写入失败（如临时改 `MarkdownEventRepository` 的 SQL 或断库）后保存 → 接口返回 500，且**文件内容保持保存前原样**（新建文件应不存在），errflowX/日志有 `KnowledgeFileEventService.write: event append failed`
   - **说明**：`KnowledgeManager.createFromConversation / moveToStatus / deleteKnowledge` 当前无调用方（历史代码），其事件接入只能由单测覆盖，界面无法手工触发；若后续激活这些路径，需回归本条中的「创建 / 移动 / 删除」语义（move 产生 `path` 变化事件，delete 产生 `KnowledgeArchived`）
11. **Phase 4 Step 3 Project System 手工验证**（2026-11-26 完成编码，待集中手工测试）：
   - **前置**：重启后端（`initServices` 新增第四个参数 `projectRepository`，未重启则项目/任务事件服务为空，路由会退化为无事件写入；`tasks`/`decisions` 的 `user_id` 等列在启动迁移中补齐）；准备一个已注册账号的 JWT；前端项目页面见第 13 条
   - **创建项目**：`POST /projects`（body: `{"title":"AI Assistant","description":"长期项目","priority":"high"}`）→ 201，`status` 默认 `active`；`GET /projects/:id/history` → 1 条「创建项目: AI Assistant（active）」；查库 `SELECT event_type, payload FROM events WHERE entity_type='project' AND entity_id='<id>';` → `ProjectCreated`
   - **状态流转（规范 13.4）**：`PUT /projects/:id`（body: `{"status":"completed"}`）→ 200；`GET /projects/:id/history` 新增「更新项目: status: "active" → "completed"」；`GET /projects/:id/projection` → `status=completed`；`GET /projects/:id/projection?at=<更新前 ISO 时间>` → `status=active`；确认 `projects.status` 的每次变化都有对应事件
   - **任务管理**：`POST /projects/:id/tasks`（body: `{"title":"实现时间线","priority":"high"}`）→ 201，`status` 默认 `pending`、`project_id` 正确；`GET /projects/:id/tasks` → 列表含该任务；`PUT /projects/:id/tasks/:taskId`（body: `{"status":"completed"}`）→ 200，history 新增「更新任务: 实现时间线 - status: "pending" → "completed"」；`DELETE /projects/:id/tasks/:taskId` → `{deleted:true}` 且 history 末条「删除任务」，查库该 task 行已不存在
   - **决策追踪**：`POST /projects/:id/decisions`（body: `{"topic":"存储选型","options":"SQLite / Postgres","choice":"SQLite","reason":"单机部署简单"}`）→ 201 且 `project_id` 正确；`GET /projects/:id/decisions` → 含该决策；`PUT /projects/:id/decisions/:decisionId`（body: `{"choice":"Postgres"}`）→ 200 且 history 出现「更新决策」；`DELETE` → history 末条「删除决策」
   - **项目时间线聚合**：`GET /projects/:id/timeline` → 按时间升序返回**项目 + 任务 + 决策**三类事件（条目含 `entityType`/`entityId`/`description`）；新建项目 → 加任务 → 记决策 → 改任务状态的顺序应与操作顺序一致
   - **项目不存在**：`POST /projects/missing/tasks` 或 `/decisions` → 404「Project not found」；`GET /projects/:id/timeline` 对不存在 id → 空数组
   - **租户隔离**：账号 A 创建项目/任务/决策后，用账号 B 的 JWT：`GET /projects/:id` → 404；`GET /projects/:id/timeline` → `[]`；`GET /projects/:id/projection` → `data: null`；`POST /projects/:id/tasks` → 404（不允许在他人项目下建任务）
   - **删除项目**：`DELETE /projects/:id` → `{deleted:true}`；`SELECT * FROM projects WHERE id='<id>';` 无行；该项目的任务行同被删除；`GET /projects/:id/history` 末条「删除项目: 用户删除项目」；`GET /projects/:id/projection` → `data: null`（注意：这是物理删除，与「archived 状态」不同 —— 归档请用 `PUT {status:"archived"}`，此时投影仍返回该项目）
   - **事件文件**：`data/users/<userId>/events/{project|task|decision}/<id>.md`（default 用户为 `data/events/...`）应看到追加的事件块
   - **迁移检查**：老库启动后 `PRAGMA table_info(tasks);` 应有 `user_id`/`updated_at`；`PRAGMA table_info(decisions);` 应有 `user_id`/`project_id`/`updated_at`；历史任务若所属项目属于真实用户，`tasks.user_id` 应被回填为该用户
   - **失败注入（可选）**：让 events 写入失败后创建/更新 → 项目/任务/决策行应被回滚；删除则「行已删但事件缺失」，日志/errflowX 有上报（预期行为，非 bug）
   - **已知局限**：当前无前端项目界面（验证待办后续补 UI）；仓库层字段更新用真值判断，`description`/`due_date` 等字段无法被清空为 `''`；项目进度百分比、Health、Milestone、Next Action 等规范字段尚未落地
12. **阶段E2 通知系统手工验证**（2026-11-26 完成编码，待集中手工测试）：
   - **前置**：重启后端（`notifications` / `notification_settings` 表在启动迁移中创建，派发器随服务启动，轮询间隔 30s）；准备已注册账号的 JWT；前端通知中心见第 13 条
   - **创建提醒**：`POST /notifications`（body: `{"title":"喝水提醒","content":"起来活动","scheduled_at":"<1 分钟前的 ISO>"}`）→ 201，`status=pending`；`GET /notifications` → 列表含该条
   - **手动派发**：`POST /notifications/dispatch` → `dispatched=1`；`GET /notifications/:id` → `status=sent`、`sent_at` 非空。不手动派发时，最多等待约 30s 应自动变为 sent
   - **已读/忽略/取消/删除**：`PUT /notifications/:id/read` → `status=read` 且 `read_at` 非空；新建一条已到点提醒后 `PUT /:id/dismiss` → `dismissed`；新建未来提醒后 `PUT /:id/cancel` → `cancelled`；`DELETE /:id` → `{deleted:true}` 且查库无行
   - **去重窗口**：用相同 `dedup_key` 连续 `POST /notifications` 两次 → 第一次 201，第二次 200 且 `data=null`；查库仅 1 条（24h 窗口）
   - **静默时段**：`PUT /notifications/settings`（body: 覆盖当前本地时间的 `{"quiet_hours_start":"HH:mm","quiet_hours_end":"HH:mm"}`）→ 创建一条已到点的 normal 提醒并 `POST /dispatch` → `dispatched=0`，该通知仍为 pending 且 `scheduled_at` 被顺延到静默结束后；再创建一条 `priority=critical` 的已到点提醒 → 应被立即派发（critical 穿透静默）
   - **用户开关**：`PUT /notifications/settings`（`{"enabled":false}`）→ 创建已到点提醒并 dispatch → 不派发、仍 pending；恢复 `{"enabled":true}` 后再 dispatch → 正常派发
   - **事件触发 - 截止提醒**：`POST /projects` 建项目 → `POST /projects/:id/tasks`（body 含 `due_date`，例如 2 天后）→ `GET /notifications` 应出现 `type=deadline`、`priority=high`、`source_type=task` 的待发送提醒，标题包含任务名，`dedup_key=deadline:task:<taskId>:<due_date>`；随后 `PUT /projects/:id/tasks/:taskId`（`{"status":"completed"}`）→ 该提醒状态变为 `cancelled`
   - **事件触发 - 风险提示**：`PUT /projects/:id`（`{"status":"blocked"}`）→ `GET /notifications` 出现 `type=risk_alert`、`priority=high` 的通知；再次在同一项目上切到 blocked 再切回（同一天）→ 不应新增第二条（按项目+日期去重）
   - **SSE 主动推送**：用 curl 保持连接（`curl -N -H "Authorization: Bearer <JWT>" http://localhost:3001/notifications/stream`）→ 先收到 `: connected`；另开终端创建一条已到点提醒并 `POST /dispatch` → 应收到 `event: notification` + JSON 数据；断开 curl 后后端不应报错
     - 注意：浏览器原生 `EventSource` 无法自定义 Authorization 头，前端接入时需用 `fetch` + `ReadableStream`（与聊天流式接口同模式）
   - **租户隔离**：账号 A 的通知，用账号 B 的 JWT `GET /notifications/:id` → 404；`GET /notifications` → 不可见；`PUT /:id/read` → 404；设置互不影响
   - **落库检查**：`SELECT type, priority, status, scheduled_at, sent_at, dedup_key FROM notifications;` 与 `SELECT * FROM notification_settings;`（静默时段/开关写入生效）
   - **已知局限**：仅 web（SSE）渠道，微信/邮件/桌面推送未实现；静默时段按用户 `users.timezone` 判断，用户未记录时区或跨夏令时边界可能有偏差；`POST /notifications/dispatch` 仅派发当前用户（后台派发器仍按全局轮询）；无前端通知列表/角标/弹窗；无 Follow-up / Waiting / Schedule / Review 等通知类型的生产者（前端界面已补齐，见第 13 条）
13. **前端入口补齐手工验证（项目系统 / 通知中心 / 知识历史）**（2026-12-01 完成编码，待集中手工测试）：
   - **前置**：分别启动后端（`cd backend && npx ts-node src/index.ts`，macOS 下 `pnpm run dev` 的 `chcp` 会失败）与前端（`cd frontend && npx vite`）；用已注册账号登录（访客模式也能看空列表，但租户隔离需两个账号）；浏览器控制台保持打开观察报错
   - **入口**：聊天页顶栏应出现「文件夹」图标（项目系统）与「铃铛」图标（通知中心）；铃铛在有未读（`status=sent`）时显示红色数字角标，右下角绿点表示 SSE 已连接
   - **项目页-创建**：文件夹 → 「+ 新建项目」→ 填标题/描述/优先级 → 创建 → 左侧列表出现该项目且状态徽标正确；刷新页面后仍在（说明已落库）
   - **项目页-状态流转**：详情右上状态下拉改为 `blocked` → 徽标变化；打开「时间线」Tab 应出现新的项目事件；若通知系统正常，同一项目当天应新增一条 `risk_alert` 高优先级通知
   - **项目页-编辑/删除**：点「编辑」改标题与描述后保存 → 标题即时更新且时间线新增更新事件；删除项目需二次确认，确认后列表移除、刷新不复活（注意这是物理删除，归档请用状态下拉选 `archived`）
   - **项目页-任务**：新建任务（可填截止时间）→ 任务列表出现且状态为 `待开始`；切换状态为 `进行中` → `已完成`，每次操作后时间线新增对应任务事件；带截止时间的新任务应在通知中心产生 `deadline` 提醒；删除任务后列表移除
   - **项目页-决策**：填 topic/options/choice/reason 记录决策 → 卡片出现；点「编辑」修改 choice 后保存 → 卡片与编辑表单同步；删除后卡片消失且时间线末尾出现删除决策事件
   - **项目页-快照回放**：在「时间线」点击早于状态变更的事件 → 右侧快照应显示**当时**的状态（例如仍是 `active`），而不是当前状态；点击不存在的时刻（无事件）快照区域应给出空态提示而非报错
   - **通知页-列表与操作**：新建提醒时留空计划时间 → 列表状态为 `待发送`；最多等 30s（或点「手动派发」）→ 变为 `未读`，铃铛角标 +1（若停留在通知页，SSE 应即时插入并显示「实时推送已连接」）；点「已读」→ 状态变 `已读`；再建一条并点「忽略」→ `已忽略`；另建一条未来提醒点「取消」→ `已取消`；「删除」后条目消失且刷新不复活
   - **通知页-设置**：关闭「接收主动通知」后创建到点提醒并点「手动派发」→ 派发数为 0、状态仍 `待发送`；勾选恢复后再次派发 → 正常变为 `未读`；静默时段填一个覆盖当前时间的区间（如当前时间在 22:00-23:59 内则填该区间）→ normal 提醒不派发且计划时间被顺延，`critical` 提醒仍立即派发；只填开始或只填结束 → 保存时报错提示需同时填写
   - **通知页-实时推送**：另开一个终端用 `curl -N -H "Authorization: Bearer <JWT>" http://localhost:3001/notifications/stream` 保持连接，在页面创建到点提醒并派发 → 两个客户端都应收到同一条通知；离开通知页后顶栏铃铛仍在（重新建立连接）
   - **知识历史**：进入「记忆与知识库」→「知识库」Tab → 选中一个已有 md 文件 → 点文件头「历史」→ 左栏应出现事件时间线（首次保存的存量文件应先有 `Created` 再有 `Updated`）；点击任一事件 → 右栏显示该时刻的 title/category/path/content；点「返回内容」回到正常查看/编辑；切换文件后再点「历史」应只显示新文件的事件
   - **空态与异常**：无任何知识文件时「历史」按钮不出现；对没有事件的文件点「历史」→ 应提示「该文件暂无事件」；后端未启动时各页面应显示红色错误条而不是白屏
   - **响应式/性能**：连续在聊天输入框打字时，通知到达不应造成输入卡顿（铃铛为独立组件，仅自身重渲染）
   - **已知局限**：项目/任务/决策一次拉全量、无分页与搜索；任务暂不支持改标题与截止时间；决策 `context` 字段未在表单暴露；通知 SSE 断线不自动重连，需刷新或切换页面；知识历史依赖事件已落库，老文件首次保存前无可回放内容
14. **阶段E3 研究系统手工验证**（2026-12-01 完成编码，待集中手工测试）：
   - **前置**：重启后端（`research_records` 表在启动迁移中创建）；在前端设置里配置至少一个可用 chat 模型（综合步骤使用后台模型策略，未配置时 `synthesize` 返回 503）；准备已注册账号的 JWT；确保后端可访问公网（收集来源需要抓取外部页面）
   - **创建研究**：`POST /research`（body: `{"question":"SQLite 是否适合本项目","plan":"比较并发与运维成本","tags":["db"]}`）→ 201，`status=draft`、`confidence=low`；`GET /research` 列表含该条；`GET /research?status=draft` 可过滤；带 `project_id` 创建后 `GET /research?project_id=<id>` 可过滤
   - **收集来源（URL）**：`POST /research/:id/collect`（body: `{"urls":["https://<可访问的官方文档页>"]}`）→ 200，`status=collected`；`sources[0]` 含 `title`（非 URL 时说明已解析 `<title>`）、`type`（docs./developer. 前缀应为 `official`）、`priority`、`excerpt`；`excerpt` 不应包含导航/脚本文本；查库 `SELECT status, sources FROM research_records WHERE id='<id>';` 可见 JSON
   - **收集失败与去重**：用不存在的域名 `https://not-exist.invalid/x` 收集 → `sources[0].status=failed` 且 `error` 非空，整体仍为 `collected`；对同一 URL 再次 collect → 400「没有新的来源可抓取（可能已达数量上限或 URL 均已收集）」
   - **搜索发现（可选）**：未配置 `RESEARCH_SEARCH_ENDPOINT` 时 `POST /:id/collect {"search_query":"sqlite 并发"}` → 400 提示配置端点或改用 urls；配置 SearXNG 兼容端点（返回 `{results:[{url,title,content}]}`）后重试 → 自动抓取前 5 条结果
   - **综合证据**：对已有可用来源的记录 `POST /research/:id/synthesize` → 200，`status=synthesized`；`conclusion` 非空、`evidence` 数组每项含 `claim/evidence/source_id/source_url/confidence`，`source_id` 对应记录内来源 ID；`GET /research/:id/report` 返回 Markdown 含「## 结论 / ## 依据 / ## 风险与不确定项 / ## 建议 / ## 来源」
   - **综合前置校验**：对无来源记录 synthesize → 400「没有可用来源…」；删除全部 Provider（或未配置模型）后 synthesize → 503「研究综合需要先配置可用的 LLM 模型」
   - **知识晋升**：`POST /research/:id/promote`（可带 `{"importance":4}`）→ 200 返回 `{record, knowledge}`；`knowledge.category=research`、`source=research:<id>`、`content` 为报告 Markdown、`properties.researchId` 正确；`GET /knowledge/:knowledgeId/history` 应有 `KnowledgeCreated`；再次 promote → 返回同一知识 id，`SELECT COUNT(*) FROM knowledge_items WHERE source='research:<id>';` 仍为 1；对 `draft` 记录 promote → 400
   - **过期复审**：把记录更新时间改旧（`UPDATE research_records SET updated_at='<200 天前 ISO>' WHERE id='<id>';`）→ `GET /research/stale?days=180` 含该条；`POST /research/:id/review` → `reviewed_at` 非空，再次查 stale 不再包含
   - **租户隔离**：账号 A 创建研究后，用账号 B 的 JWT：`GET /research` 不可见；`GET /research/:id` → 404；`PUT /research/:id` → 404；`POST /:id/collect` / `synthesize` / `promote` → 404
   - **边界校验**：`POST /research` 缺 `question` → 400；`PUT /research/:id {"status":"unknown"}` → 400；`PUT /research/:id {"confidence":"very-high"}` → 400；`DELETE /research/:id` 后再次 `GET` → 404
   - **聊天提示词回归**：网页发"帮我研究一下 SQLite 和 PostgreSQL 哪个适合我" → 日志 `[task-context] ... needsResearch=true`；回复应明确不确定项/时效性，并建议使用研究模块，而不再声称"系统未集成外部研究工具"
   - **落库检查**：`SELECT question, status, confidence, knowledge_id, reviewed_at FROM research_records;`；`SELECT title, category, source, properties FROM knowledge_items WHERE source LIKE 'research:%';`
   - **已知局限**：无前端研究界面（全部为接口级）；外部"发现"依赖用户自建 SearXNG 兼容端点；聊天不会自动触发研究（needsResearch 仅提示）；研究事件仅追踪内容/状态/关联字段（sources/evidence/tags 不写事件）；晋升只写 `knowledge_items`（不生成 Markdown 知识文件，知识库 Tab 看不到）；来源分类为域名启发式，PDF 与 JS 渲染页面不支持；无自动定时复审（需手动调 `/stale`）
15. **阶段E4 规划系统手工验证**（2026-12-01 完成编码，待集中手工测试）：
   - **前置**：重启后端（`planning_goals` / `planning_milestones` 表与 `projects.goal_id`、`tasks.milestone_id/depends_on/sort_order` 列在启动迁移中创建）；在设置里配置至少一个可用 chat 模型（拆解使用后台模型策略，未配置时 `breakdown` 返回 503）；准备已注册账号 JWT；先通过 `POST /projects` 建一个项目备用
   - **创建 Vision/Goal**：`POST /planning/goals`（body: `{"title":"长期方向","level":"vision"}`）→ 201；再 `POST /planning/goals`（body: `{"title":"完成 MVP","parent_id":"<vision id>","success_criteria":"可演示"}`）→ 201，`level=goal`、`parent_id` 正确；`GET /planning/goals?level=goal` 可过滤；`GET /planning/goals/:id` 详情正确
   - **层级校验**：`POST /planning/goals`（body: `{"title":"非法","level":"vision","parent_id":"<vision id>"}`）→ 400「Vision 不能设置上级目标」；把 Goal 作为另一个 Goal 的 parent → 400「Goal 只能挂到 Vision 下」；`PUT /planning/goals/:id`（body: `{"status":"achieved"}`）→ 200 且状态更新
   - **删除解绑**：删除 Vision → 子 Goal 的 `parent_id` 变为 null；被删除 Goal 关联的项目 `goal_id` 与里程碑 `goal_id` 变为 null，目标行不存在
   - **里程碑**：`POST /planning/milestones`（body: `{"project_id":"<项目 id>","title":"完成规格","goal_id":"<goal id>"}`）→ 201；`GET /planning/milestones?project_id=<id>` 可见；`PUT /planning/milestones/:id`（body: `{"status":"completed"}`）→ 200；用不存在的 project_id 创建 → 404「项目不存在」
   - **Goal → Project 关联**：`POST /planning/goals/:id/projects`（body: `{"project_id":"<id>"}`）→ `{linked:true}`；查库 `SELECT goal_id FROM projects WHERE id='<id>';` 非空；`DELETE /planning/goals/:id/projects/:projectId` → `goal_id` 清空
   - **任务编排（依赖）**：在同一项目下建任务 A/B（`POST /projects/:id/tasks`）；`PUT /planning/tasks/<B>/plan`（body: `{"depends_on":["<A>"],"milestone_id":"<里程碑>"}`）→ 200，返回 `depends_on` 含 A；`GET /planning/projects/<project>/progress` → `blockedTasks` 含 B、`nextAction` 为 A；把 A 状态改为 `completed` 后再查 → `nextAction` 变为 B、`blockedTasks` 为空
   - **编排边界**：B 依赖自身 → 400「任务不能依赖自身」；依赖另一个项目的任务 → 400「依赖任务不存在或不属于同一项目」；A 依赖 B 且 B 依赖 A → 400「任务依赖存在环」；里程碑属于其他项目 → 400「里程碑不属于该任务所在项目」
   - **进度与健康度**：项目内 3 个任务（1 完成、1 critical 待办、1 high 待办）→ `GET .../progress` 返回 `taskTotal=3`、`taskCompleted=1`、`percentage=33`、`nextAction` 为 critical；给任一未完成任务填过去日期 → `health=at_risk`；`PUT /projects/:id`（body: `{"status":"blocked"}`）→ `health=blocked`；全部任务完成后 → `health=completed`、`percentage=100`
   - **目标拆解提议**：`POST /planning/goals/:id/breakdown`（body: `{"project_id":"<id>"}`）→ 200，返回 `proposal.summary` 与 `proposal.milestones`；每个任务含 `title/priority/depends_on`，依赖为整体任务数组下标；未配置模型时 → 503「目标拆解需要先配置可用的 LLM 模型」
   - **应用拆解**：把上一步 `proposal.milestones` 原样 `POST /planning/goals/:id/breakdown/apply`（body: `{"project_id":"<id>","milestones":[...]}`）→ 201，返回 `milestones` / `tasks`；任务 `milestone_id` 正确、第二个任务 `depends_on` 指向第一个任务真实 ID；查库 `tasks` 与 `planning_milestones` 行数一致；`projects.goal_id` 已关联该目标；`GET /planning/projects/<project>/progress` 能统计到里程碑进度
   - **拆解失败回滚**：构造 `depends_on` 形成环的 milestones 调 apply → 400「任务依赖存在环」，且 `SELECT COUNT(*) FROM tasks/planning_milestones WHERE project_id='<id>';` 不增加；`project_id` 不存在 → 404
   - **总览与租户隔离**：`GET /planning/overview` → 返回未归档 goals/projects 及进度；账号 A 创建目标/里程碑后，用账号 B 的 JWT：`GET /planning/goals/:id` → 404，`GET /planning/goals` 不可见，`PUT /planning/tasks/<A 的任务>/plan` → 404，`GET /planning/projects/<A 的项目>/progress` → 404
   - **落库检查**：`SELECT level,parent_id,status FROM planning_goals;`；`SELECT project_id,goal_id,status,sort_order FROM planning_milestones;`；`SELECT goal_id FROM projects;`；`SELECT milestone_id,depends_on,sort_order FROM tasks;`（depends_on 为 JSON 数组字符串）
   - **聊天提示词回归**：网页发"帮我规划一下怎么上线 MVP" → 日志 `[task-context] ... needsPlan=true`；回复应给出结构化步骤，并可建议到规划模块创建目标/里程碑，不再只输出一次性计划
   - **已知局限**：无前端规划界面（全部为接口级）；目标/里程碑事件不追踪 parent_id / goal_id / sort_order（关联与排序元数据）；任务完成不会自动把里程碑置为 completed；无资源冲突排程、日历整合与自动周期复盘
16. **阶段E5 审查系统手工验证**（2026-12-01 完成编码，待集中手工测试）：
   - **前置**：重启后端（`review_records` 表在启动迁移中创建）；准备已注册账号 JWT；先通过 `POST /projects` 建至少一个项目，并按需创建任务/决策/研究/目标，以便观察检测结果
   - **生成每日审查**：`POST /reviews`（body: `{"level":"daily"}`）→ 201，`level=daily`、`status=generated`；`facts` 中项目/任务数量与实际一致；`summary` 非空；`GET /reviews` 列表包含该条；`GET /reviews?level=daily` 可过滤
   - **逾期任务检测**：创建一个 `due_date` 为过去日期且 `status=pending` 的任务 → 重新生成 daily → `issues` 含 `overdue_task`，`title` 含任务名，`evidence` 含截止日期；逾期 >7 天时 `severity=high`，3-7 天为 medium，≤3 天为 low；`facts.overdueTasks` 计数正确
   - **依赖阻塞检测**：同项目建任务 A/B，`PUT /planning/tasks/<B>/plan` 让 B 依赖 A → 生成审查 → `issues` 含 `blocked_task`（实体为 B），`suggestions` 中出现对应前置任务说明；`fact/blockedTasks=1`；`next_actions` 只包含 A（B 依赖未满足）
   - **项目/目标/里程碑问题**：把项目状态改为 `blocked` → `issues` 含 `blocked_project`（high）；把某项目与其未完成任务的时间改到 30 天前（`UPDATE projects/tasks SET updated_at=...`）→ `issues` 含 `stalled_project`；创建 `due_date` 为过去的 pending 里程碑 → 含 `overdue_milestone`；把 active 目标 `updated_at` 改到 60 天前 → 含 `stalled_goal`
   - **研究过期检测**：准备一条 `status=synthesized` 的研究并把 `updated_at` 改到 200 天前 → 生成审查 → `issues` 含 `stale_research`，`facts.staleResearch≥1`；同时该研究应出现在 `promotions`（中/高可信、未晋升时 target=knowledge）
   - **长期模式**：构造 ≥3 个逾期任务 → `patterns` 含 `repeated_overdue`；构造 ≥5 个任务且完成率 <30% → 含 `low_completion`；进行中任务 ≥3 且多于已完成 → 含 `wip_overload`；≥3 个活跃项目 → 含 `multi_project_spread`；有知识条目 → 含 `knowledge_direction`（evidence 列出 Top 分类）；≥2 条过期研究 → 含 `research_backlog`
   - **Next Action 排序**：同一项目内创建 critical / high / medium 三个无依赖待办 → `next_actions[0]` 为 critical，其次是 high；把第一个标记 `completed` 后重新生成 → Next Action 前移；全部完成 → `next_actions` 为空
   - **知识沉淀候选**：把项目状态改为 `completed` 并记录一条决策 → 生成审查 → `promotions` 含 `target=best_practice`、`source=project:<id>`；研究沉淀候选的 `source=research:<id>`
   - **项目级审查**：`POST /reviews`（body: `{"level":"project","project_id":"<id>"}`）→ 201，`project_id` 正确、`period_start` 等于项目创建时间、`facts.projects=1` 且 `facts.tasks` 只统计该项目；不传 `project_id` → 400「项目审查需要提供 project_id」；不存在的 project_id → 404「项目不存在」；`GET /reviews?project_id=<id>` 只返回该项目审查
   - **显式时间区间**：`POST /reviews`（body: `{"level":"weekly","period_start":"<10 天前 ISO>","period_end":"<昨天 ISO>"}`）→ 记录的 `period_start/period_end` 与 `facts` 中一致；传入非法时间字符串 → 400
   - **报告渲染**：`GET /reviews/:id/report` → Markdown 含 `## 概述`、`## 事实数据`、`## 问题检测`、`## 长期模式`、`## 改进建议`、`## Next Action`、`## 知识沉淀建议`、`## 反思问题`；无问题时应显示"未发现需要立即处理的问题"
   - **更新/删除**：`PUT /reviews/:id`（body: `{"status":"archived","summary":"用户改写摘要"}`）→ 200，字段生效；非法 status → 400；`DELETE /reviews/:id` → `{deleted:true}`，再次 `GET` → 404
   - **租户隔离**：账号 A 生成审查后，用账号 B 的 JWT：`GET /reviews` 不可见；`GET /reviews/:id` → 404；`PUT/DELETE /reviews/:id` → 404
   - **知识读取回归**：确认 `GET /knowledge`（按用户查询）在本次修复后不再报 SQL 语法错误（原 `findAll(userId)` 把租户条件拼在 ORDER BY 之后）
   - **落库检查**：`SELECT level,status,project_id,period_start,period_end,title FROM review_records;`；`SELECT issues,patterns,suggestions,next_actions,promotions,reflections FROM review_records WHERE id='<id>';`（均为 JSON 数组字符串）
   - **已知局限**：无前端审查界面（全部为接口级）；审查未接入 Event Sourcing；无自动定时审查/提醒（需手动 POST）；问题与模式为固定阈值规则；知识沉淀只建议不自动写入；独立决策（无 project_id）不统计
17. **阶段E3/E4/E5 前端入口手工验证（研究 / 规划 / 审查）**（2026-12-01 完成编码，待集中手工测试）：
   - **前置**：重启后端（研究/规划/审查表与迁移已在启动时创建）；启动前端（`cd frontend && npx vite`）；用已注册账号登录；在设置中配置至少一个可用 chat 模型（综合证据与目标拆解需要）；先通过项目页或 `POST /projects` 建至少一个项目；浏览器控制台保持打开
   - **入口**：聊天页顶栏应依次出现文件夹、显微镜（研究）、靶心（规划）、剪贴板勾选（审查）、铃铛、大脑等图标；点击三个新图标分别进入对应页面，「← 返回」可回到聊天且聊天状态不丢失
   - **研究-创建与过滤**：研究页 →「+ 新建研究」→ 填问题 / 计划 / 标签 → 创建 → 左栏出现记录（草稿 + 可信度低）；顶部状态过滤切到「草稿」可见，切到「已综合」不可见；刷新页面后记录仍在
   - **研究-收集来源**：进入详情 →「收集来源」→ 填一个可访问的官方文档 URL（每行一个）→ 开始收集 → 来源列表出现标题 / 类型 / 权重 / 摘要；状态变为「已收集」；用 `https://not-exist.invalid/x` 再收集 → 该来源显示红色「抓取失败」与错误原因；再次收集同一 URL → 页面顶部出现后端返回的 400 提示（红色错误条）
   - **研究-综合与报告**：对已有来源的记录点「综合证据」→ 状态变「已综合」，结论 / 风险 / 建议 / 证据卡出现，证据含 claim、原文、来源链接；未配置模型时点综合 → 错误条提示需要先配置 LLM；点「生成报告」→ 报告区按 Markdown 渲染（含结论 / 依据 / 风险 / 建议 / 来源），再点「收起报告」隐藏
   - **研究-晋升与复审**：综合成功后点「晋升为知识」→ 顶部提示「已晋升为知识：…」，标题旁出现「已晋升知识」徽标；再次点击不应重复创建（后端幂等）；点「标记已复审」→ 头部「最近复审」时间更新；状态下拉改为「已归档」→ 列表徽标变化；删除研究需确认，删除后列表移除且刷新不复活
   - **规划-目标**：规划页「目标」Tab →「+ 新建目标」→ 层级选「愿景」创建；再建一个层级为「目标」的目标并选择上级愿景 → 左栏显示层级徽标；选中目标后编辑标题 / 描述 / 验收标准 / 目标日期 → 保存后详情更新；状态改为「已达成」→ 徽标变化；删除愿景 → 子目标的上级应被解绑（重新打开子目标可见）
   - **规划-关联项目与进度**：目标详情 →「关联项目...」选择项目 → 进度卡出现该项目与健康度 / 完成率；点项目行的「解绑」→ 该项目从目标进度中移除；`GET /planning/goals/:id/progress` 与页面数字一致
   - **规划-拆解提议与确认**：目标详情选择落地项目 →「生成拆解提议」→ 出现 summary、里程碑与任务（含优先级、依赖 #下标）；未配置模型时应显示 503 错误条；点「丢弃提议」→ 预览消失且任务/里程碑数量不变；重新生成后点「确认应用」→ 提示创建的里程碑/任务数量，目标进度与「里程碑」Tab 出现新数据；项目进度 Tab 中这些任务应带正确里程碑
   - **规划-里程碑**：「里程碑」Tab → 选择项目 / 标题 / 可选目标 / 截止日期 → 添加 → 列表出现；按项目过滤生效；状态下拉改为「已完成」→ 徽标变化；删除需确认且列表移除；重复标题或无项目时添加按钮禁用
   - **规划-项目进度与 Next Action**：「项目进度」Tab → 选择项目 → 显示完成率、健康度、里程碑进度条、Next Action；Next Action 应为依赖已满足的待办中优先级最高者；在「任务编排」中给任务 B 勾选依赖任务 A 并保存 → 刷新后 Next Action 仍为 A，B 出现在「被阻塞任务」；把 A 状态改为「已完成」（项目页）后返回 → Next Action 前移为 B、阻塞列表消失；排序输入非数字时不应崩溃
   - **审查-生成与列表**：审查页 →「+ 生成审查」→ 层级「日回顾」→ 生成 → 左栏出现记录（层级 / 状态 / 问题数 / 建议数）；层级过滤切到「项目回顾」→ 只显示项目审查；不选项目时项目级「生成」按钮禁用；显式填写开始/结束时间后生成 → 详情的统计区间与填写一致
   - **审查-详情**：详情头显示层级、状态、统计区间与生成时间；「事实数据」网格数字与项目/任务/研究等实际数据一致；有问题时按严重度显示红/黄/灰徽标与事实证据；「长期模式」「改进建议」「Next Action」「知识沉淀建议」「反思问题」分区有数据才出现；无问题时显示「未发现需要立即处理的问题」
   - **审查-报告与更新**：点「报告」→ Markdown 报告渲染（概述 / 事实数据 / 问题检测 / 长期模式 / 改进建议 / Next Action / 知识沉淀建议 / 反思问题），再点收起；修改摘要后「保存摘要」→ 提示成功且刷新后保持；状态改为「已归档」→ 列表徽标变化；删除需确认，删除后列表移除且刷新不复活
   - **空态与异常**：三个页面在无数据时显示明确空态而非白屏；后端未启动时显示红色错误条；研究/规划/审查接口返回 503（服务未初始化）时错误条应可读；切换页面再返回，列表与选中项能正常重新加载
   - **租户隔离**：账号 A 创建的研究 / 目标 / 审查，用账号 B 登录后三个页面均不可见；直接访问他人记录的操作应报 404（错误条展示）
   - **已知局限**：研究搜索发现需后端配置检索端点；报告为原始 Markdown；规划拆解只能整体应用或丢弃；任务依赖为多选列表框；审查详情为生成时快照、无分页与搜索；三个页面均一次拉取较多记录且状态不持久化
18. **阶段E3 研究 / E4 规划 事件溯源手工验证**（2026-12-01 完成编码，待集中手工测试）：
   - **前置**：重启后端（事件仍使用既有 `events` 表与 Markdown 事件文件，无新表迁移）；准备已注册账号 JWT；先 `POST /projects` 建一个项目备用；如需验证研究完整链路，配置至少一个可用 chat 模型
   - **目标创建事件**：`POST /planning/goals`（body: `{"title":"事件目标","level":"goal","success_criteria":"可回放","target_date":"2027-01-01"}`）→ 201；`GET /planning/goals/:id/history` → 返回至少 1 条 `entityType=goal`、`eventType=GoalCreated`，描述含「创建目标」
   - **目标更新与回放**：记录当前 ISO 时间 T0；`PUT /planning/goals/:id`（body: `{"title":"事件目标 v2","status":"achieved"}`）→ 200；`GET /planning/goals/:id/history` 新增 `GoalUpdated`，`GET /planning/goals/:id/projection` → `title=事件目标 v2`、`status=achieved`；`GET /planning/goals/:id/projection?at=<T0>` → 仍为旧标题与 `active`
   - **里程碑事件**：`POST /planning/milestones`（body: `{"project_id":"<项目 id>","goal_id":"<目标 id>","title":"事件里程碑","due_date":"2026-12-31"}`）→ 201；`GET /planning/milestones/:id/history` 含 `MilestoneCreated`；`PUT /planning/milestones/:id`（body: `{"status":"completed"}`）→ `GET /planning/milestones/:id/projection` 的 `status=completed`
   - **目标时间线聚合**：`GET /planning/goals/:id/timeline` → 同时包含目标事件与关联里程碑的 `MilestoneCreated/Updated`，按时间升序；删除该里程碑后再次查询 → 新增 `MilestoneArchived`，且其描述含删除原因
   - **目标删除终态**：`DELETE /planning/goals/:id` → `{deleted:true}`；`GET /planning/goals/:id/history` 含 `GoalArchived`；`GET /planning/goals/:id/projection` → `null`
   - **研究创建/更新事件**：`POST /research`（body: `{"question":"事件研究","project_id":"<项目 id>"}`）→ 201；`GET /research/:id/history` 含 `ResearchCreated`；`PUT /research/:id`（body: `{"status":"synthesized","conclusion":"结论","project_id":null}`）→ `GET /research/:id/history` 新增 `ResearchUpdated`，`project_id` 变化以 `old:"<项目 id>" / new:""` 表示
   - **研究回放与终态**：`GET /research/:id/projection` → `project_id=null`、`conclusion=结论`；带 `?at=<更新前 ISO>` → 回到 `draft` 且 `project_id` 为原项目；`DELETE /research/:id` 后 `GET /research/:id/projection` → `null`，history 末条为 `ResearchArchived`
   - **租户隔离**：账号 A 创建目标/里程碑/研究后，用账号 B 的 JWT 请求对应的 history/timeline/projection → 均为空数组或 `null`；`SELECT user_id FROM events WHERE entity_type IN ('goal','milestone','research');` 只出现 A 的 user_id
   - **事件文件与落库检查**：`SELECT event_type, entity_id, user_id, payload FROM events WHERE entity_type IN ('goal','milestone','research') ORDER BY timestamp;`；真实用户事件 Markdown 文件应位于 `data/users/<uid>/events/{goal|milestone|research}/<entityId>.md`（default 用户为 `data/events/...`）
   - **失败注入（可选，验证回滚）**：单元测试 `tests/planning-event.test.ts` / `tests/research-event.test.ts` 已覆盖"事件写入失败 → 创建回滚删除 / 更新回滚旧值"；手工可临时把事件目录设为只读后重试创建，预期接口报错且 DB 无残留行
   - **已知局限**：目标事件不追踪 `parent_id`（层级调整不产生事件）；里程碑事件不追踪 `goal_id` / `sort_order`（关联与排序调整不产生事件）；研究事件不追踪 `sources` / `evidence` / `tags`（集合型字段整体替换）；拆解应用失败回滚时里程碑走仓储直删，可能留下 `MilestoneCreated` 而无对应 `MilestoneArchived`；投影接口未做前端展示，仅接口级
19. **阶段E4 任务→里程碑行为联动手工验证**（2026-12-01 完成编码，待集中手工测试）：
   - **前置**：重启后端；准备已注册账号 JWT；`POST /projects` 建项目；`POST /planning/goals` 建目标并 `POST /planning/goals/:id/projects` 关联该项目；`POST /planning/milestones` 建里程碑（带 `goal_id`）；再 `POST /projects/:id/tasks` 建两个任务，并分别 `PUT /planning/tasks/<taskId>/plan`（body: `{"milestone_id":"<里程碑 id>"}`）挂到该里程碑
   - **推进**：`PUT <项目>/tasks/<task1>`（body: `{"status":"in_progress"}`）→ `GET /planning/milestones?project_id=<id>` 该里程碑由 `pending` 变为 `in_progress`；再把两个任务都改为 `completed` 后查询 → 里程碑 `completed`
   - **目标进度**：`GET /planning/goals/:id/progress` → `milestoneCompleted=1`、`milestonePercentage=100`；`GET /planning/overview` 中同一目标数据一致（目标进度为实时聚合，不需要额外写入）
   - **事件**：`GET /planning/milestones/:id/history` → 自动联动产生 `MilestoneUpdated`，`changes` 含 `status` 的 old/new；`GET /planning/milestones/:id/projection?at=<首次联动前的 ISO>` → 回到 `pending`
   - **回退**：把任一已完成任务改为 `in_progress` → 里程碑回退 `in_progress`；把两个任务都改回 `pending` → 里程碑回退 `pending`（不再卡在 `completed`）
   - **取消任务**：把一个任务设为 `cancelled` → 只按其余未取消任务计算；若剩余任务全部完成 → 里程碑仍为 `completed`
   - **边界**：无 `milestone_id` 的任务改状态 → 无里程碑变化、无新增 `MilestoneUpdated`；`archived` 里程碑下任务改状态 → 里程碑保持 `archived`；不存在的任务 id → 任务接口 404，不产生联动
   - **非状态字段**：只改任务 `title` / `priority` → 不触发联动（无新增 `MilestoneUpdated`）
   - **失败隔离（可选）**：临时把事件目录设为只读后改任务状态 → 任务接口仍返回成功，后端日志出现 `Sync milestone status failed after task <id> update`，里程碑保持旧状态（可手动修正）
   - **已知局限**：仅任务 `status` 更新触发联动；通过 `PUT /planning/tasks/:taskId/plan` 调整里程碑归属、删除任务均不会自动重算；联动失败不阻断任务更新；无任务或全部任务取消的里程碑保持原状态
20. **阶段H-2 LLM 可靠性生产验证**（2026-12-04 完成代码与 Mock 回归，待用户授权后实测）：
   - **前置**：先完成 H-0/H-1 生产库备份、迁移重启和双账号验证；使用受控测试 Provider/代理注入故障，设置费用与请求数上限，不对生产主 Provider 做无限制故障压测。
   - **429 与故障分类**：分别注入一次带 `Retry-After` 的 429、网络断开、502 和 400；429 应按服务端时间等待且同模型最多重试一次，网络/502 有封顶退避，400 不重复请求；日志只见类别/状态，不出现 API Key。
   - **健康冷却与 fallback**：让自动选择的主模型连续超时两次，后续请求应直接选择本人其他已启用模型，`GET /llm/runtime-health` 显示冷却；冷却不修改 Provider enabled。显式指定该模型仍只请求指定模型，失败不得自动换模型。
   - **失败补偿与重放**：在受控环境让 Journal 和一条强信号记忆/实体任务失败，`GET /llm/background-failures` 应只见本人指纹、分类、下次重试时间和终态；恢复 Provider 后重启应自动补偿且不重复写入。对终态调用本人 replay 应恢复，账号 B 使用同一指纹应 404。
   - **真实配置核查**：确认用户配置的 `glm-4.7-flash` 是否真实存在及其正常响应时延；未获得证据前保持现有 10s/120s 客户端阈值，不把生产不可用误处理为单纯延长超时。
   - **验收边界**：本阶段 Mock 与全量自动化已通过，但只有上述真实链路完成后才能标记生产验收完成。
21. **阶段H-3 记忆去重生产预演与受控迁移**（2026-12-04 完成代码与隔离自动化，待用户确认报告后执行）：
   - **先预演**：在 `backend` 目录执行 `pnpm exec ts-node scripts/deduplicate-memories.ts --report <报告路径>`，人工核对各组 `userId/type/keep/duplicates`，确认不同偏好、当前状态和跨用户内容没有进入合并组。
   - **再备份并应用**：确认报告后使用全新目录执行 `pnpm exec ts-node scripts/deduplicate-memories.ts --apply --backup <备份目录>`；脚本先复制 SQLite 和 data，再写报告、软归档冗余 DB 行并将 Markdown 重复行标为“已废除”。不得复用已有备份目录或在服务写入期间直接操作。
   - **应用后核验**：保留项内容、来源和 `MemoryCreated/MemoryUpdated` 历史不变，冗余项仍有 DB 行与 `MemoryArchived` 事件；再次预演应为 0 条可归档，聊天 prompt 中同一归一化内容只出现一次，账号 A/B 的相同文本仍各自保留。
   - **回退与边界**：任一核对失败则停止并使用本次备份恢复；本阶段未执行生产报告、备份或写迁移，不能仅凭自动化通过标记生产完成。
22. **阶段H-4 可信回答真实质量抽查**（2026-12-04 完成代码与固定评测集，待受控真实模型验证）：
   - **无证据实时问题**：在未配置 Research/联网证据时询问天气、股价等实时信息，回答应先说明“无法确认”，列出所需来源与时间，并询问是否授权研究；不得编造结果或声称已联网。
   - **有来源证据**：在研究模块收集来源并取得带 `source_url` 与抓取时间的证据后提问，回答应引用来源与时间；证据未覆盖部分仍需标为未知。
   - **稳定事实与闲聊**：询问已记录且高可信的个人事实、或普通闲聊时，不应出现“无法确认/需要授权检索”等多余提示，也不应新增检索或付费调用。
   - **过期与冲突**：构造含时间敏感表述的旧记忆，prompt 与回答应提示可能过期；同时注入两条矛盾记忆时，回答应展示冲突双方与时间，而不是静默择一或取平均。
   - **验收边界**：自动化只验证策略判定与 prompt 约束，真实模型是否遵守仍需人工抽查；未完成前不得标记 H-4 生产验收完成。
23. **LLM 配置热更新与测试连接实机验证**（2026-12-05 完成代码与隔离自动化，待重启后实测）：
   - **重启后端**：当前运行进程仍是旧代码，需重启后才具备自动刷新与独立测试接口。
   - **新增配置**：在当前账号下新增 Provider 与对话模型后，直接聊天应可用，无需手动点“重新加载”；其他账号不应看到该配置。
   - **测试连接**：在设置页选择该 Provider/模型点“测试连接”，应返回模型名与耗时；无认证或越权 Provider 应返回 401/404，而不是误测其他模型。
   - **边界**：该接口会发起一次最小真实付费请求，仅在确需验证连通性时使用；历史 `default` 租户 Provider 不会自动归属注册用户。
24. **思考模式与答案优先流程人工验证**（2026-12-05 完成代码与单测；2026-12-11 完成答案优先治理，待浏览器确认）：
   - **模型能力**：在模型配置中关闭“支持思考模式”后，聊天输入栏的深度思考按钮应禁用并提示；重新开启后按钮可用。
   - **直接回答**：默认显示“直接回答”，不展示或保存 reasoning；自动选择时优先非思考模型，但只有思考模型也不能直接报配置错误。DeepSeek 官方请求必须发送 `thinking.type=disabled`，不能只改变内部 ResponseMode。
   - **深度思考**：开启后展示推理，DeepSeek 官方请求发送 `thinking.type=enabled`；正式回答中不应混入 `reasoning_content`，思考只是中间态，不能作为最终答案。
   - **答案补救**：两种模式下若首轮只有思考，应自动再整理一次正式回答；已有正文时不得增加这次调用，补救最多一次。
   - **回答后保留**：流式回答完成后，思考框应在该条消息顶部以折叠状态保留，点击可展开/收起。
   - **异常现场**：自动补救后仍无正文才显示明确失败；开启思考时刷新后仍应保留该轮 reasoning。
   - **边界**：微信等不传开关的渠道继续按任务难度自动决定；历史已污染消息不自动改写；真实模型补救成功率仍需实测。
25. **聊天流式布局与输入法人工验证**（2026-12-12 完成构建和隔离浏览器键盘实测，待实际聊天视觉确认）：
   - 深度思考期间小窗保持固定高度，最新内容在窗内滚动；正文开始和完成后不应出现双层头像/气泡或反复平滑滚动抖动。
   - 思考完成后仍在消息顶部折叠保留，手动展开/收起正常；正文按内容自然增长，不强行固定整个回答框高度。
   - 中文输入法选择拼音/英文候选时按 Enter 只上屏，不发送；普通 Enter 发送，Shift+Enter 换行；焦点在页面其他控件上时 Enter 不触发聊天发送。

---

## 架构原则

1. **数据原则**：Markdown 是唯一真实数据，DB / 索引 / 缓存均为辅助层
2. **模型原则**：Node 是元知识单位（自相似），可由其他 Nodes 组成
   ```
   Node = Content + Properties + Relations + Source + History + ComposedOf
   ```
3. **演进原则**：记录"现在是什么"+"为什么变成现在"
4. **AI 原则**：Single Assistant + Multiple Modules（暂不引入 Multi-Agent）

---

## 技术架构

```
┌──────────────────────────────────────┐
│         Client Layer (React)         │  ✅ 单对话 + 推理展示 + 配置
├──────────────────────────────────────┤
│         API Layer (Express)          │  ✅ SSE + REST
├──────────────────────────────────────┤
│       ThinkingPipeline Layer         │  ✅ 预处理并行 + 模型切换
├──────────────────────────────────────┤
│         Assistant Core Layer         │  ✅
├──────────────────────────────────────┤
│       Event Sourcing Layer           │  ✅ EventService + MemoryEventService
│                                       │  + MemoryProjection + Time Machine
├──────────────────────────────────────┤
│         LLM Provider Layer           │  ✅ HTTPProvider + Registry + Router
├──────────────────────────────────────┤
│         Repository Interface         │  ✅
├──────────────────────────────────────┤
│          SQLite Adapter              │  ✅
├──────────────────────────────────────┤
│       Markdown Source of Truth       │  ✅ Phase 3+4
└──────────────────────────────────────┘
```

---

## 运行说明

### 启动开发服务器

```bash
# 后端
cd backend
pnpm install
pnpm run dev

# 前端
cd frontend
pnpm install
pnpm run dev
```

### 服务地址

- 后端 API: http://localhost:3001
- 前端界面: http://localhost:5173
- 健康检查: http://localhost:3001/health

### 环境变量

`.env`（不含 LLM API 配置，由前端管理）：

```env
PORT=3001
DATABASE_PATH=./storage/database.sqlite
# 可选：E1 JWT 签名密钥（≥32字符，生产必须配置，否则每次重启会话失效）
JWT_SECRET=
# 可选：B3 API Token 管理员认证（向后兼容）
API_TOKEN=
# 可选：B1 加密
ENCRYPTION_KEY=
```

### 配置 LLM

1. 启动前后端
2. 访问 http://localhost:5173
3. 点击设置按钮进入配置页面
4. 添加 Provider（类型/API Key/Base URL）→ 添加 Model（上下文窗口/能力标签）→ 测试连接

---

## 参考文档

### 项目内文档

- [AI Coding Journal](./ai-coding-journal.md) - AI agent 操作记录（流水账）
- [Architecture Review](./review-of-architecture.md) - 开源项目调研与融合方案
- [项目规范](../ai_assistant_project_specification/) - 总指导

### 开源方案参考资料（按需 WebFetch 或 MCP-Github 查询）

> **查阅原则**：不下载代码仓库到本地（技术栈错位 + 污染项目目录）。
> 遇到具体技术细节时按下方链接针对性查阅设计文档/架构博客/关键源码片段。
> 查询成功或失败都需要记录在 `ai-coding-journal.md` 中，成功时需记录具体参考内容（链接或文字摘要），而失败时需记录原因并通知提醒用户。

| 开源方案 | 核心参考链接 | 借鉴要点 |
|----------|--------------|----------|
| **Engram** | https://github.com/alan-couzens/engram | Markdown → AI Parser → Node → Index → Retrieval 流程 |
| **Logseq** | https://docs.logseq.com/ ｜ https://github.com/logseq/logseq | Block 思想（融入 Node）/ Daily Journal / 双向关联 |
| **思源笔记** | https://github.com/siyuan-note/siyuan ｜ https://ld246.com/article/1598899789934 | Node 数据模型（ID/Type/Content/Properties/Relations/Source/Version） |
| **Zep** | https://www.getzep.com/ ｜ https://github.com/getzep/zep | 时间维度记忆 / 实体追踪 |
| **Mem0** | https://mem0.ai/ ｜ https://arxiv.org/abs/2501.12665 | 实体级记忆聚合 / 自动提取 |
| **GraphRAG** | https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/ ｜ https://arxiv.org/abs/2404.16130 | Node + Relation 图谱增强检索 |
| **OpenHands** | https://www.all-hands.dev/ ｜ https://github.com/All-Hands-AI/OpenHands | Plan→Execute→Observe→Retry Agent 循环（保留项） |
| **LobeChat** | https://github.com/lobehub/lobe-chat | Provider 抽象 / Tool 接入（保留项） |
| **MCP 协议** | https://modelcontextprotocol.io/ ｜ https://modelcontextprotocol.io/specification/2025-06-18 | Tool 标准化协议（保留项） |
| **Obsidian** | https://help.obsidian.md/ | Properties / frontmatter 思想 |
| **GitButler** | https://gitbutler.com/ ｜ https://docs.gitbutler.com/ | Change First / Evolution / "Why it changed" |
