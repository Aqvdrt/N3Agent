# AI 编码日志

> 记录每次 AI 开发对话的具体操作、改动、决策与验证结果。总进度与阶段规划见 [progress.md](./progress.md)。

---

## 2026-12-30 [待确认] 底层策略变更：Fork CowAgent 作为主干底座

### 一、背景与讨论

- 起因：怀疑项目在重复造轮子，先做同类开源项目调研，得到名单：CowAgent、Rowboat、Khoj、Hindsight、OpenClaw、Hermes Agent、AIRI。
- 需求收敛：目标不是"更强的 Agent"，而是"类人助手"—— 第二大脑 + 独立判断 + 共同成长。工具执行类能力不必自研。
- 实际试用结论：CowAgent 简洁易用、贴合使用习惯；Hermes Agent 能力更强但过复杂、用户不友好。
- 交叉口碑：公开渠道几乎没有"同时深度使用 CowAgent 与 Hermes"的对比样本（两者社区语言与生态不重叠）；Hermes 侧大样本讨论集中在其 vs OpenClaw，正向理由是记忆更好、安装更容易，负向是自我评估不可靠。

### 二、决策

1. 停止自研 Agent 底座，Fork CowAgent（MIT）作为主干新仓库。
2. 本仓库不合并进 CowAgent，转为 **规格说明 + 数据源 + 参考实现**。
3. 核心差异能力先不改架构：全量数据迁移 → 真实使用验证 → 再决定扩展方式。
4. 存量数据全量迁移。

### 三、技术核验（只读，未修改任何数据）

- 技术栈对比：本仓库 Node + TypeScript（Express + sql.js，30 张表）；CowAgent Python（`pyproject.toml` / `app.py` / `agent/` / `plugins/` / `skills/`）。跨语言，代码不可合并。
- 数据统计：`events` 576、`memory_nodes` 165、`memory_relations` 252、`conversations` 92、`messages` 1152、`conversation_journals` 53、`markdown_files` 78、`memory_conflicts` 47、`users` 5、`llm_providers` 5、`llm_models` 9。
- 空表发现：`projects` / `tasks` / `decisions` / `knowledge_items` / `knowledge_versions` / `project_events` / `journal_entries` / `planning_goals` / `review_records` / `research_records` / `relationships` 均为 0 行。
- 记忆类型分布：identity 61、entity_concept 28、entity_place 25、entity_person 9、fact 7、entity_event 6、entity_organization 6、entity_other 1。

### 四、产出

- 新增 [cowagent-migration.md](./cowagent-migration.md)：决策记录、能力对照表、缺口分级（P0/P1/P2）、数据表逐项迁移映射、风险应对、待确认事项。
- 更新 [progress.md](./progress.md)：新增「底层开发策略变更（2026-12-30）」章节，并更新最后更新日期。

### 五、未执行 / 下一步

- 未执行 GitHub Fork、未部署 CowAgent、未安装 Python 依赖、未做任何数据写入或迁移。
- 下一步：用户侧完成 Fork 与本地跑通；随后编写 TS 只读导出脚本与 Python 导入适配。
- `cowagent-migration.md` 中三项待确认：新仓库命名与归属、N3 是否保留为只读归档、迁移后是否仍需多用户隔离。

未执行 Git 提交。

---

## 2026-12-12 [待确认] 聊天流式布局稳定性与中文输入法 Enter 防误发送

### 一、问题定位

- 流式回复外层已有头像和气泡，却又渲染完整 `ChatMessage`，形成双层头像/气泡；完成后换成单层历史消息，尺寸和结构发生跳变。
- 思考区使用 `max-h-64`，内容增加时持续撑高；每个正文 chunk 都重新触发 `scrollIntoView({ behavior: 'smooth' })`，滚动动画互相打断。
- `InputBar` 在 `document` 上监听 Enter，未检查 `KeyboardEvent.isComposing`，中文输入法确认候选时会误触发发送，也可能在页面其他控件上误发送。

### 二、修复

- [ChatMessage.tsx](../../frontend/src/components/ChatMessage.tsx) 抽出并复用 `MessageContent`，历史与流式正文共用同一 Markdown 渲染和尺寸规则；[Chat.tsx](../../frontend/src/components/Chat.tsx) 不再嵌套完整消息组件。
- 流式思考区固定 `h-32` 并内部滚动，保留完成后按需展开/收起；自动跟随底部改为 `requestAnimationFrame` 每帧最多一次直接定位，覆盖 reasoning 与正文更新，不再逐 chunk 启动 smooth 动画。
- [InputBar.tsx](../../frontend/src/components/InputBar.tsx) 将键盘监听收回到 textarea；`isComposing` 或 `keyCode=229` 时 Enter 只确认候选，Shift+Enter 继续换行，普通 Enter 才发送。

### 三、验证

- 使用 UICraft harden/arrange/interaction 规范检查；Chrome DevTools 在本地页面临时挂载实际 `InputBar`，不登录、不请求聊天 API：组合 Enter 提交 0 次且文字保留，Shift+Enter 提交 0 次，普通 Enter 提交 1 次并清空。
- `pnpm run build`、前端 `tsc --noEmit`、`InputBar` ESLint、`git diff --check` 通过；生产 bundle 构建成功。
- 内置浏览器与 Chrome 均无登录态，未发送真实模型请求，因此完整流式视觉仍需用户在实际聊天中确认。三文件联合 ESLint 仍有 [Chat.tsx:586](../../frontend/src/components/Chat.tsx) 原有 `no-explicit-any`，与本次改动无关，未顺手修改。

---

## 2026-12-12 [待确认] 修复 DeepSeek 直接回答仍默认思考导致自动补救失败

### 一、现场与根因

- 2026-12-12 01:55:19 的提问使用 DeepSeek / deepseek-flash、`ResponseMode=fast`；首轮约 2.3 秒、补救约 2.2 秒，两次均只有 reasoning，没有 content。
- 当前 Provider 为 DeepSeek 官方 `https://api.deepseek.com`，`apiType=openai`；旧代码只对智谱发送 `thinking.type`，因此界面切换“直接回答”只改变内部模式，没有关闭 DeepSeek 服务商侧思考。
- DeepSeek 官方文档明确：思考模式默认开启，OpenAI 兼容参数为 `thinking: { type: "enabled/disabled" }`。因此同一模型的自动补救虽改成 BALANCED，仍默认思考并再次失败；与先开启再关闭按钮的操作顺序无关。

### 二、修复

- [HTTPProvider.ts](../../backend/src/llm/providers/HTTPProvider.ts) 新增 DeepSeek 官方域名校验，与智谱共用显式思考参数逻辑：FAST/BALANCED 发送 `disabled`，仅 DEEP_REASONING 发送 `enabled`。
- 只对 `api.deepseek.com` 发送该厂商扩展，不向普通第三方 OpenAI 兼容接口擅自加字段。
- 深度思考需要补救时，BALANCED 补救请求也会真正关闭 DeepSeek 思考，不再只是文字要求“只输出最终答案”。

### 三、验证

- 新增 [provider-thinking.test.ts](../../backend/tests/provider-thinking.test.ts)：Mock SSE 请求体验证 FAST/BALANCED=disabled、DEEP=enabled、非官方兼容接口无 thinking 字段；修复前 3 个参数场景均失败，修复后通过。
- 全量 Jest：**38 套件 / 333 用例全部通过**；前后端 `tsc --noEmit` 通过。
- 未请求真实付费模型；重启后端后需分别实测直接回答与深度思考。

---

## 2026-12-11 [待确认] 思考流程升级为“答案优先”：直接回答 / 深度思考 + 一次自动补救

### 一、产品修正

上一轮只修复了“有思考无正文”的报错文案，却仍让用户承担模型内部异常，产品闭环不完整。新语义：

1. **直接回答（默认）**：不展示或保存 reasoning，自动路由优先选择非思考模型；只有思考模型时仍可使用。
2. **深度思考**：展示推理过程，但推理只是中间态，不能代替最终回答。
3. **答案保证**：任何模式下首轮没有正文，都自动追加一次“只输出最终答案”的补救请求；正常已有正文时不增加调用。
4. **失败边界**：补救最多一次，仍无正文才提示失败；不无限重试，不把思考冒充答案。

### 二、实现

- [ThinkingPipeline.ts](../../backend/src/pipeline/ThinkingPipeline.ts) 统一普通/深度模式的首轮与补救流程，补救复用当前模型并注入 response-only system instruction，保持思考与正文字段分离。
- [ModelRouter.ts](../../backend/src/llm/ModelRouter.ts) 在显式关闭思考时对 `supportsThinking` 模型降权而非硬过滤，兼顾直接回答与可用性。
- [InputBar.tsx](../../frontend/src/components/InputBar.tsx) 将状态改为“直接回答 / 深度思考”， tooltip 明确当前模式与切换结果。
- [chat.ts](../../backend/src/api/routes/chat.ts) 同步更新最终失败的准确提示。

### 三、验证

- [thinking-stream.test.ts](../../backend/tests/thinking-stream.test.ts) 新增：直接回答模式首轮仅思考时自动恢复正文、补救后仍仅思考才报错；断言补救仅一次、使用 BALANCED、携带“只输出最终答案”指令且不泄露隐藏推理。
- 全量 Jest：**37 套件 / 329 用例全部通过**；前后端 `tsc --noEmit` 通过。
- 未请求真实模型；自动补救只在无正文时增加一次调用，真实 DeepSeek 恢复成功率仍需重启后人工验证。

---

## 2026-12-11 [待确认] 修复思考开关失效、思考串入正文与“有思考无正文”误报

### 一、定位证据

- 用户反馈无论开关状态都展示思考、正文混入思考，以及 2026-12-11 02:13:14 有思考却提示“LLM 未返回任何内容”。
- 只读核验日志与数据库：该轮实际为 `ResponseMode=fast`，使用 DeepSeek / deepseek-flash；`Stream completed: 89 chunks, 0 chars`，即模型只返回 `reasoning_content`，没有 `content`。旧错误分支未保存 reasoning，因此刷新后只剩错误的笼统提示。
- 深度模式旧实现第一阶段把所有 chunk 标为思考、第二阶段把所有 chunk 标为正文，破坏了 Provider 已分离的 `reasoning_content/content` 语义；前端还存在“正文为空就把思考当正文”的兜底。

### 二、修复

- [ThinkingPipeline.ts](../../backend/src/pipeline/ThinkingPipeline.ts) 保留每个 chunk 的原始 `isReasoning`：推理只进思考框，正文只进回答区。
- 聊天显式关闭思考时过滤 reasoning 展示与持久化，不把它解释成“浅思考”；输入栏开关明确标为“深度思考开/关”。
- 深度模式优先单次调用：同次响应已有正文时不再重复请求；只有第一阶段完全没有正文才保留第二次普通调用，避免重复付费和重复回答。
- 只有推理没有正文时返回准确错误“模型只返回了思考过程，未生成正式回答”；[chat.ts](../../backend/src/api/routes/chat.ts) 在失败消息中同步保存 reasoning 与实际模型信息。
- [Chat.tsx](../../frontend/src/components/Chat.tsx) 删除把 accumulatedReasoning 当作 finalContent 的错误兜底。

### 三、验证

- 新增 [thinking-stream.test.ts](../../backend/tests/thinking-stream.test.ts)：覆盖关闭不展示思考、深度模式字段分离、已有正文不重复调用、两阶段不串流、只有思考准确报错；修复前 4 个场景均失败，修复后通过。
- 全量 Jest：**37 套件 / 328 用例全部通过**；前后端 `tsc --noEmit`、`git diff --check` 通过。
- 未请求真实模型，未修改历史错误消息；后端需重启后生效，真实 Provider 行为仍需浏览器人工确认。

---

## 2026-12-05 [待确认] 思考模式开关与思考记录保留

### 一、需求与现状

- 需求：聊天界面可手动开关思考模式；模型配置可声明是否支持思考；回答完成后思考内容保留在顶部，可折叠/展开。
- 现状核查：模型配置已有“支持深度思考”开关（`supportsThinking`）；后端按任务难度自动决定 `fast/balanced/deep_reasoning`，聊天请求没有开关参数，因此复杂问题总会进入深度思考。
- 前端流式结束时只清空 `streamingReasoning`，最终消息没有写入 `reasoning`，导致思考框在回答完成后消失。

### 二、实现

- 新增 [responseMode.ts](../../backend/src/pipeline/responseMode.ts)：纯函数 `resolveThinkingAwareMode(difficulty, enableThinking)`：
  - `true` → 强制 `deep_reasoning`；`false` → 复杂任务降为 `balanced`；省略 → 保持按难度自动决定（兼容微信等无开关渠道）。
- [ThinkingPipeline.ts](../../backend/src/pipeline/ThinkingPipeline.ts) 流式入口按开关解析模式；若开启思考但实际路由到的模型未声明 `supportsThinking`，自动降级为 `balanced`，避免无思考输出却重复付费。
- [types/index.ts](../../backend/src/types/index.ts)、[chat.ts](../../backend/src/api/routes/chat.ts)：新增 `enable_thinking` 请求字段并透传到任务上下文。
- 前端 [InputBar.tsx](../../frontend/src/components/InputBar.tsx) 增加“思考开/关”按钮；当前模型不支持思考时禁用并提示。 [Chat.tsx](../../frontend/src/components/Chat.tsx) 默认关闭，模型不支持时自动关闭，流式请求携带开关。
- 回答完成时把累计 `reasoning` 写入最终消息；[ChatMessage.tsx](../../frontend/src/components/ChatMessage.tsx) 已有顶部折叠展示逻辑，因此思考框保留在消息顶部，用户可自行展开/收起。
- [LLMConfig.tsx](../../frontend/src/components/LLMConfig.tsx) 模型开关文案改为“支持思考模式（聊天中可手动开关）”。

### 三、验证

- 新增 [thinking-mode.test.ts](../../backend/tests/thinking-mode.test.ts)：覆盖省略开关、强制开启、关闭降级、fast/balanced 不受影响。
- 全量 Jest：**36 套件 / 324 用例全部通过**；前后端 `tsc --noEmit` 通过。
- 未请求真实模型；前端开关与折叠交互需在浏览器人工确认。

### 四、边界

- 该开关仅影响流式聊天（聊天界面路径）；微信等渠道不传字段，继续按难度自动决定。
- 开启思考但模型未声明支持时不会报错，而是静默降级为普通回答；模型配置中的开关是唯一能力来源。

---

## 2026-12-05 [待确认] 修复：新增 LLM 配置后聊天误报“没有可用模型”与测试连接失败

### 一、问题现象与定位

- 用户新增 1 个 DeepSeek Provider 与 2 个对话模型后：设置页“测试连接”失败；聊天提示“当前账号没有可用的 LLM 配置”。
- 只读核验生产库：`llm_providers` 中 DeepSeek 的 `owner_user_id` 为当前登录用户，2 个模型 `enabled=1, function_type=chat`，数据本身正确。
- 运行日志显示服务启动时只装载了 3 个 default 租户 Provider，Provider 创建后没有再次 `Reloaded`；运行时 Registry 只在启动或手动 reload 时装载。
- 前端“测试连接”直接 `fetch('/api/chat')`，未携带 Authorization；在配置 API_TOKEN/JWT 后会被认证中间件拒绝，且测试会落到聊天链路而不是当前选中的 Provider。

### 二、修复内容

- 新增 [ProviderRuntime.ts](../../backend/src/services/ProviderRuntime.ts)，把启动装载与配置变更共用的 Provider 转换/租户过滤逻辑从 `server.ts` 提取为单一实现。
- [llm.ts](../../backend/src/api/routes/llm.ts) 在 Provider/模型的创建、修改、删除后自动调用 `reloadProviders(..., userId)` 并刷新后台 LLM 依赖服务；只替换当前租户，不影响其他用户，不再依赖手动“重新加载”。
- 新增 `POST /llm/providers/:id/test`：校验租户归属与启用模型后，直接对选中 Provider 发起一次最小 `chat("ping")`（15s 上限，16 tokens），不写会话、不触发记忆/实体抽取；`server.ts` 注入 Registry 供路由使用。
- 前端 [client.ts](../../frontend/src/api/client.ts) 新增 `testLLMProvider`，[LLMConfig.tsx](../../frontend/src/components/LLMConfig.tsx) 改用带认证的 API，并优先测试当前选中的模型，返回模型名与实际耗时。

### 三、测试与验证

- [llmTenantIsolation.test.ts](../../backend/tests/llmTenantIsolation.test.ts) 更新为注入 Registry，新增“新增 Provider/模型后自动刷新当前租户运行时”“删除模型后运行时同步移除”断言。
- 全量 Jest：**35 套件 / 320 用例全部通过**；后端与前端 `tsc --noEmit` 通过。
- 未请求真实付费模型，未执行生产重启或部署；新逻辑需重启后端后生效。

### 四、遗留说明

1. 历史存量 Provider 仍归属 `default` 租户，按 H-0.2 设计不会自动共享给注册用户；注册用户需在自己的账号下重新配置。
2. 真实连通性仍需重启后在设置页用“测试连接”验证（会发一次最小付费请求）。

---

## 2026-12-04 [待确认] 阶段H-4：可信回答与主动求知

### 一、目标与边界

依据 [progress.md](./progress.md) 的 H-4 规划（来源 Issue 01），把“判断为真”落地为**有依据、知时效、能表达不确定性**，而不是每次回答额外增加一次 LLM 自评调用。

本次只使用确定性规则、隔离测试与既有 prompt 断言；不请求真实 LLM，不新增检索或模型调用，不接入生产 Research 链路，未执行 Git 提交、推送或部署。

### 二、确定性证据与时效策略

- 新增 [AnswerEvidencePolicy.ts](../../backend/src/services/AnswerEvidencePolicy.ts)，全部为纯函数，不访问网络、不调用模型、不读写存储。
- 实时需求判定采用“实时时间词 + 外部事实名词”双命中，避免把“当前代码/项目进度”误判为联网问题；普通聊天、稳定个人事实和确定性转换保持 `direct`，不触发额外检索。
- 三类判定固定为：`direct`（可直接回答）、`needs_authorization`（依赖最新信息但无新鲜证据）、`fresh_evidence`（有带来源且在有效期内的证据）。
- 外部证据有效期默认 30 天；短期/会话记忆超过 30 天、含时间敏感表述的记忆超过 180 天标记为“可能过期”，与 Research 默认复审周期保持一致。
- 记忆可信度统一分类：用户亲述、已纠正、LLM 推断、**来源未标注**。无 trust 的旧数据归为 `unverified`，不再默认等同高可信；`sourceType=inferred` 即使没有 trust 也按 LLM 推断处理。

### 三、Prompt 修正与链路接入

- [prompt/index.ts](../../backend/src/prompt/index.ts) 的人格 prompt 新增“真实性与时效”规则：区分已证实事实 / 合理推断 / 未知；当前输入优先于历史记忆；用户纠正优先于旧值；实时问题必须有来源和时间；冲突时展示双方与时效，不静默择一或取平均。
- 记忆行尾统一改为 `[可信度 · 记录于日期 · 可能过期]`；`buildMemoryPrompt` 同步修正“所有记忆都是可靠事实”的笼统表述。
- 新增 `buildEvidenceAppendix`：`needs_authorization` 时要求先明确“无法确认”、列出所需信息并询问是否授权研究；`fresh_evidence` 时要求引用来源与获取时间；`direct` 不追加任何约束。
- [ThinkingPipeline.ts](../../backend/src/pipeline/ThinkingPipeline.ts) 的非流式与流式入口均在构建 system prompt 时调用确定性判定，仅复用本轮已加载的记忆，不增加数据库查询、检索或 LLM 调用。

### 四、固定评测集与验证

- 新增 [answer-evidence-policy.test.ts](../../backend/tests/answer-evidence-policy.test.ts)，固定覆盖六类场景：稳定个人事实、过期记忆、矛盾信息、无网络实时问题、有来源研究、无需检索闲聊。
- 评测断言：判定结果、过期记忆 ID、新鲜证据引用、prompt 是否包含“无法确认/授权/来源与时间”、冲突双方是否同时注入、无 trust 是否降级为“需确认”。
- 同步更新 [d-p7-c-node-unification.test.ts](../../backend/tests/d-p7-c-node-unification.test.ts) 中 4 条旧断言，使其匹配 H-4 的新可信度语义（无 trust 不再高可信）。
- 全量 Jest：**35 套件 / 319 用例全部通过**；后端 `tsc --noEmit` 与 `git diff --check` 通过。

### 五、遗留与生产验证

1. 评测集当前验证“策略判定与 prompt 约束”，不验证真实模型最终措辞；需在受控真实模型下人工抽查是否按要求表达不确定性与引用来源。
2. 聊天链路尚未装配外部证据，实时问题默认进入“无法确认 + 请求授权研究”；H-5 接入 Research 后再传入带来源与时间的证据。
3. 未覆盖真实联网、付费模型和生产数据；未执行 Git 提交、推送或部署。

---

## 2026-12-04 [待确认] 阶段H-3：记忆去重与安全合并

### 一、目标与边界

依据 [progress.md](./progress.md) 的 H-3 规划，治理“写入已有精确去重、检索只按 ID 去重、存量重复缺少安全迁移”的缺口。

本次只使用隔离 SQLite、Markdown 测试目录和既有 Mock 测试；未请求真实 LLM，未对生产数据生成报告、备份或执行写迁移，未增加启动时自动清理。

### 二、统一内容键与在线去重

- 新增 [MemoryDeduplicationService.ts](../../backend/src/services/MemoryDeduplicationService.ts)，集中维护原 `normalizeMemoryContent` 逻辑；[MemoryExtractor.ts](../../backend/src/services/MemoryExtractor.ts) 保留再导出，现有冲突检测、同步和测试调用方无需改接口。
- 内容键固定包含 `userId + type + normalizedContent`；空内容不参与自动合并。写入旧调用未传 `userId` 时显式查询/创建在 `default` 池，避免全库扫描导致其他用户同名记忆抑制当前写入。
- [ThinkingPipeline.ts](../../backend/src/pipeline/ThinkingPipeline.ts) 在检索结果截断前按内容去重，防止重复 ID 挤占 15 条上限；[prompt/index.ts](../../backend/src/prompt/index.ts) 在普通检索与 links 记忆合并后再次去重，覆盖最终 system prompt。
- 去重只选择保留项，不改写其 content/source/properties/links/composedOf；不同偏好、长期偏好与当前状态、矛盾值、不同类型和不同租户均保留。

### 三、存量报告、备份与安全归档

- `MemoryDeduplicationService.createReport()` 只读列出重复组、最新保留项和冗余项；排序按 `updated_at → version → created_at → ID`，保证保留最新有效内容且结果稳定。
- `apply()` 每轮重新扫描，只软归档完全重复项，通过 `MemoryEventService.archive` 保留原 DB 行、来源和 `MemoryArchived` 事件，reason 记录保留项 ID；第二轮无重复时不新增事件。
- 新增 [deduplicate-memories.ts](../../backend/scripts/deduplicate-memories.ts)：默认仅写 JSON 报告；`--apply` 强制要求全新 `--backup` 目录，先复制 SQLite 与 data，再生成报告并应用。Markdown 重复有效行转为既有“已废除”格式，不物理删除原文。
- 语义相同但措辞不同的记忆继续复用现有显式 `replace → updateContent`：同 ID 演化并写 `MemoryUpdated`，不新增相似度猜测或逐条 LLM 调用。歧义项不进入本次自动存量归档。

### 四、测试与验证

- 新增 [memory-deduplication.test.ts](../../backend/tests/memory-deduplication.test.ts) 5 项：不同 ID 归一化重复只注入一次；冲突/时间状态/跨租户不合并；最新内容和来源保留；归档事件及二次执行幂等；同义措辞同 ID 演化可追踪。
- 专项记忆回归：**5 套件 / 46 用例**通过；全量 Jest：**34 套件 / 305 用例全部通过**。
- 后端 `pnpm run typecheck`、前端 `pnpm run typecheck`、脚本独立 `tsc --noEmit` 和 `git diff --check` 均通过。

### 五、遗留与生产验证

1. 尚未运行生产预演；必须先人工核对报告，再使用全新备份目录显式应用，步骤见 progress「验证待办」第 21 条。
2. 脚本只处理归一化完全重复，不会自动裁决语义歧义；真实聊天、links 联动和双用户相同文本仍需生产受控验证。
3. 未执行 Git 提交、推送或部署。

---

## 2026-12-04 [待确认] 阶段H-2：LLM 调用可靠性与成本治理

### 一、本次目标与边界

依据 [progress.md](./progress.md) 的 H-2 规划，在 H-0.2 租户隔离之上完成故障分类、有限重试、按凭据限流、连续超时冷却，以及记忆/实体/Journal 失败补偿。

本次只使用 Mock Provider 和隔离临时文件；未请求真实付费模型，未核查 `glm-4.7-flash` 的生产可用性，未执行生产写迁移或真实微信链路。保留记忆任务 10s、流式聊天 120s 等既有客户端阈值，没有盲目延长超时。

---

### 二、统一 LLM 调用与健康状态

- [BaseProvider.ts](../../backend/src/llm/BaseProvider.ts) 新增结构化 `LLMProviderError` 和固定错误类别；[HTTPProvider.ts](../../backend/src/llm/providers/HTTPProvider.ts) 保留 HTTP 状态码、解析 `Retry-After`，并在 fetch 成功/失败后都清理内部计时器。
- [LLMCall.ts](../../backend/src/utils/LLMCall.ts) 统一分类 429、超时 abort、网络错误、5xx、不可重试 4xx 和主动取消；同一模型最多首次 + 一次重试，429 优先使用服务端等待时间，其余可恢复错误使用 250ms 起始、2s 封顶的指数退避 + jitter。
- 按“userId + Provider ID + 凭据不可逆指纹”建立内存限流桶，同桶并发为 1、请求最小间隔 100ms；不同租户不互相阻塞，API Key 不进入日志或状态接口。
- 连续两次模型超时后进入 30s 起步、5 分钟封顶的冷却；[ModelRouter.ts](../../backend/src/llm/ModelRouter.ts) 只在自动路由中跳过冷却模型，不修改 enabled 配置。显式 Provider/Model 仍严格使用指定模型且禁止 fallback。
- [ThinkingPipeline.ts](../../backend/src/pipeline/ThinkingPipeline.ts) 的非流式与流式聊天均接入统一限流/超时/健康状态；非流式使用同租户自动 fallback。流式输出首个 chunk 后不再重试或切换模型，避免拼接不同模型的内容。
- Memory / Entity / Relation / Journal / Research / Planning 调用均携带 owner 和任务类型；移除 MemoryExtractor 原先叠加在公共调用外的一整轮重复重试。

---

### 三、失败任务终态、恢复与人工重放

- [PendingQueue.ts](../../backend/src/utils/PendingQueue.ts) 为记录补充 `userId`、SHA-256 `inputFingerprint`、`errorCategory`、`nextRetryAt` 和 `terminalState`；按稳定输入指纹去重，未到期和其他租户记录不消费。
- 自动重试超限后保留 `exhausted` 终态，不可重试错误保留 `non_retryable` 终态，不再物理删除后仅写一条日志。兼容字段 `dropped` 现在表示“本轮进入终态条数”，`remaining` 包含终态记录。
- 队列读写/重写失败显式上抛；重写改为临时文件 + rename，损坏 JSON 行不再被跳过后覆盖原文件。提供本人状态查询与按指纹人工重放，重放会重置自动重试预算。
- MemoryExtractor / EntityExtractor 保留“强信号才进入补偿”的既有限成本策略，不把所有闲聊失败扩展成付费重试；其加强 prompt 的二次调用失败也不能绕过补偿。
- [JournalService.ts](../../backend/src/services/JournalService.ts) 接入统一超时与同租户 fallback，生成失败写入 `pending-journal.jsonl`；[ServiceFactory.ts](../../backend/src/services/ServiceFactory.ts) 启动恢复新增 Journal，并按消息范围查重，恢复成功不会重复写 Journal。
- [llm.ts](../../backend/src/api/routes/llm.ts) 新增本人运行时状态接口：`GET /llm/runtime-health`、`GET /llm/background-failures`、`POST /llm/background-failures/:taskType/:inputFingerprint/replay`。状态不包含对话正文或凭据，跨租户指纹不可重放。

---

### 四、测试与验证

- 新增 [llm-reliability.test.ts](../../backend/tests/llm-reliability.test.ts)：Mock HTTP 429/Retry-After、网络/5xx 有限重试、4xx 停止、超时 abort + 冷却、按租户限流、流式首个 chunk 前后边界和主动取消。
- 新增 [background-compensation.test.ts](../../backend/tests/background-compensation.test.ts)：输入指纹、错误分类、终态保留与重放、跨租户过滤、Journal fallback、重启恢复与幂等写入。
- 更新 [memory-extract-pending-fallback.test.ts](../../backend/tests/memory-extract-pending-fallback.test.ts)：原“超限丢弃”用例改为验证终态仍保留，测试意图与 H-2 新约束一致。
- 专项回归：4 套件 / 27 用例通过；全量 Jest：**33 套件 / 300 用例全部通过**。
- 后端 `pnpm run typecheck`、前端 `pnpm run typecheck`、`git diff --check` 均通过。

---

### 五、遗留与生产验证

1. 真实 `glm-4.7-flash` 是否可用、生产 429 的 `Retry-After` 形态和实际响应时延仍未验证；需要在用户授权的生产验证中观察，不在代码里写死模型或继续延长超时。
2. 需在生产受控故障下验证 429 不出现请求风暴、连续超时后自动切换、冷却状态可见，以及 Journal/记忆/实体终态可查询和人工重放。
3. 未执行 Git 提交或生产部署。

---

## 2026-12-04 [待确认] 阶段H-1：微信所有权与 Bot 生命周期闭环

### 一、本次目标

依据 [progress.md](./progress.md) 的 H-1 规划，在 H-0.2 租户隔离基础上完成：

- 扫码消息信道 Bot 与 AI 用户绑定分离，凭证、二维码、扫码进度和运行状态按 owner 隔离。
- 普通用户恢复管理本人微信资源，不再依赖临时管理员限制。
- 删除凭证时停止并等待 Bot 完全退出，消除数据库已删但长轮询仍运行的幽灵 Bot。

未执行生产写迁移、真实微信请求或付费模型调用。

---

### 二、数据模型与 Repository

- [types/index.ts](../../backend/src/types/index.ts)：`WechatCredentials` 新增必填 `owner_user_id`。
- [schema.sql](../../backend/src/adapter/sqlite/schema.sql) / [database.ts](../../backend/src/adapter/sqlite/database.ts)：`wechat_credentials` 新增 owner 列与索引；增量迁移将存量记录归 `default`，不自动共享给注册用户。
- [WechatRepository.ts](../../backend/src/repository/WechatRepository.ts)：凭证按 ID/Bot ID 查询、列表、状态更新、删除均要求 owner；启动恢复使用独立 `findAllActiveForBootstrap()`，禁止请求路径读取全量。
- [SQLiteWechatRepository.ts](../../backend/src/adapter/sqlite/SQLiteWechatRepository.ts)：所有 SQL 增加 owner 条件；保存时不允许修改既有凭证归属，同一 active 微信账号不能被另一用户扫码接管；绑定列表按 AI 用户过滤。

---

### 三、扫码会话、API 与生命周期

[WechatChannel.ts](../../backend/src/wechat/WechatChannel.ts)：

- 全局 `ongoingLogin` 改为 `Map<ownerUserId, LoginState>`，不同用户可并发扫码，同一用户重复触发会被拒绝。
- active 凭证复用和重复扫码旧 Bot 清理只读取当前 owner；启动恢复仍对同微信账号做全局去重，确保只运行最新 Bot。
- 新增 `deleteCredential(id, ownerUserId)` 统一入口：归属校验 → stop → 等待主循环 → Map 清理 → 删除数据库记录；越权和不存在返回 false，由 API 统一返回 404。
- `retireBot` 在重复扫码/启动去重时先等待旧 Bot 退出，再标记 `expired`；`stopAll` 等待全部 Bot 退出但保留 active 凭证供重启恢复。
- Bot 列表按 owner 过滤，不再暴露其他租户运行状态。

[WechatBot.ts](../../backend/src/wechat/WechatBot.ts) / [WechatClient.ts](../../backend/src/wechat/WechatClient.ts)：

- Bot 持有 `AbortController`，停止时中止当前 getUpdates 和 2s/30s 重试退避。
- `stop()` 清理 context token 与游标；主动 abort 作为正常退出，不记轮询异常、不进入重试。
- Channel 保存 Bot 主循环 Promise，删除/顶替必须等待消息处理和长轮询完全退出。
- session `errcode=-14` 的既有修复保留，状态更新增加 owner 约束。

[wechat.ts](../../backend/src/api/routes/wechat.ts)：

- 移除 H-0.2 临时管理员中间件，所有端点使用 `resolveUserId(req)` 管理本人资源。
- 凭证删除改走 Channel 统一生命周期路径；绑定解绑先校验 `ai_user_id`，越权与不存在统一 404。
- 移除 AuthService 直接删库的旧 `logout` 旁路，避免绕过 Bot 停止流程。

---

### 四、前端

[SettingsPage.tsx](../../frontend/src/components/SettingsPage.tsx) 仅调整现有绑定流程文案：

- 第 1 步明确为“登录我的消息信道 Bot”，第 2-3 步为绑定当前 AI 用户，二者作用不再混淆。
- 在线提示改为“我的 Bot 已在线”，明确只反映当前账号，其他账号 Bot 不会阻止本人扫码。
- 强制扫码按钮明确作用于当前账号。

未增加新依赖或额外 UI 功能。

---

### 五、测试与验证

- 扩展 [wechat-lifecycle.test.ts](../../backend/tests/wechat-lifecycle.test.ts) 至 6 项：`-14`、启动去重、重复扫码、双用户并发扫码与二维码隔离、删除等待退出与跨用户删除拒绝、stop 主动 abort。
- 新增 [wechat-tenant-isolation.test.ts](../../backend/tests/wechat-tenant-isolation.test.ts) 4 项：真实 SQLite owner CRUD、active 微信账号接管拒绝、普通用户凭证/二维码 API 隔离、扫码 owner 传递与绑定列表/解绑隔离。
- 更新 [llmTenantIsolation.test.ts](../../backend/tests/llmTenantIsolation.test.ts)：微信临时管理员边界改为 H-1 本人资源边界。
- `pnpm exec jest --runInBand`：**31 套件 / 287 用例全部通过**。
- 后端 `pnpm run typecheck`、前端 `pnpm run typecheck`、`git diff --check` 均通过。

---

### 六、遗留与下一步

1. **生产验证未执行**：备份生产库并重启应用迁移后，确认存量微信凭证归 `default`；再人工验证两个真实账号并发扫码、`/bind`、断连、删除、重绑和服务重启。
2. **下一开发项为 H-2**：Mock 429/超时/5xx，统一限流、退避、健康冷却与 Journal/记忆/实体失败补偿，继续复用 owner 边界。

未执行 Git 提交。

---

## 2026-12-03 [待确认] 阶段H-0：密码核验 + 多租户隔离收口

### 一、本次目标

依据 [issues.md](./issues.md) 中 Issue 03（用户资源隔离）、Issue 08（密码存储）的核查结论，先完成 H-0 前置治理：

- H-0.1：核验密码存储现状，补齐密码专项回归测试。
- H-0.2：为 LLM 配置引入所有者，收口聊天、显式选型、fallback 与后台任务的租户边界。

原则：只做阻断越权和凭据风险的最小改动，不重复发明已有加密方案，不写死模型名。

---

### 二、H-0.1 密码核验（Issue 08）

#### 只读生产核查

用 sql.js 只读打开 `backend/storage/database.sqlite`，仅统计格式，不输出密码、盐或哈希原文：

- `users.password_hash` 共 5 条，全部符合 `^[0-9a-f]{32}:[0-9a-f]{128}$`（scrypt + 随机盐）；
- 无明文、无空值、无畸形值；
- `storage` 下未发现历史备份文件；
- 现有 app/error 日志中未检索到 `password` 字段输出。

结论：无需执行历史明文迁移。

#### 新增测试

新增 [password.test.ts](../../backend/tests/password.test.ts)，10 个用例：

- 同密码两次哈希不同（随机盐生效），且哈希中不含明文；
- 正确密码通过，错误密码、空密码拒绝；
- 明文、空值、缺分隔符、缺哈希、畸形十六进制一律拒绝；
- 哈希被篡改后校验失败；
- 注册 / 登录 / 改密 / `me` 全链路响应体不含 `password` 与原始密码。

说明：改密接口实际为 `POST /users/me/password`，首次编写时误用 `PUT` 导致 404，已按路由定义修正。

---

### 三、H-0.2 租户隔离收口（Issue 03）

#### 1. 数据模型与迁移

- `llm_providers` 新增 `owner_user_id TEXT NOT NULL DEFAULT 'default'`，并建 `idx_llm_providers_owner_user_id`。
- [database.ts](../../backend/src/adapter/sqlite/database.ts) 增加增量迁移，存量记录统一落入 `default` 单用户池。
- `llm_models` 不新增 owner 列：Model 通过 `provider_id` 继承归属，避免两处归属信息不一致。

存量清单（只读统计）：4 个 Provider / 7 个 Model，全部归 `default` 组，不自动共享给注册用户。

#### 2. Repository 层

[LLMProviderRepository.ts](../../backend/src/repository/LLMProviderRepository.ts)：

- `getAllProviders(userId)`：按 owner 过滤；
- 新增 `getAllProvidersForBootstrap()`：仅供启动装载，禁止用于请求处理；
- `getProviderById / updateProvider / deleteProvider` 全部带 `userId`；
- Model 的增删改通过 `INNER JOIN llm_providers` 或子查询校验 owner；
- `createModel` 先校验 Provider 归属，避免挂到他人 Provider 下。

实现细节：`updateProvider` 排除 `ownerUserId` 字段，调用方无法通过更新接口改归属。

#### 3. Core 与 API 层

- [AssistantCore.ts](../../backend/src/core/AssistantCore.ts)：所有 LLM 配置方法强制首个参数或显式参数携带 `userId`。
- [llm.ts](../../backend/src/api/routes/llm.ts)：全部改用 `resolveUserId(req)`；新增 `respondLLMError`，越权与不存在统一返回 **404**，其余异常返回 500 且不泄露内部细节。

取舍：越权返回 404 而非 403，避免通过状态码探测他人资源是否存在。

#### 4. ProviderRegistry 与 ModelRouter

[ProviderRegistry.ts](../../backend/src/llm/ProviderRegistry.ts)：

- 新增 `providerOwners: Map<providerId, ownerUserId>`；
- `get / getAll / getEnabled / getAvailable / getModelsByIntent / hasProvider` 全部要求 `userId`；
- `reloadFromConfigs(configs, userId?)`：启动时全量装载，请求内只替换当前用户，**不清空其他租户**；
- 新增 `getOwnerUserIds()`，供启动时按租户恢复后台任务。

[ModelRouter.ts](../../backend/src/llm/ModelRouter.ts)：

- 显式 `providerOverride` / `modelOverride` 属于严格约束：不属于当前用户、已禁用或不存在时**直接抛错**，不再静默 fallback；
- 显式选择时 `fallbackProviders` 返回空数组，防止 fallback 越过用户指定；
- 自动路由与 `selectModelForProvider` 排除 `enabled === false` 与 `functionType === 'embedding'`；
- 原来找不到模型时兜底 `'unknown'` 的逻辑改为明确报错。

此外，`TaskContext` 新增必填 `userId`，由 ThinkingPipeline 在入口统一归一化为 `'default'`，避免下游出现 `undefined` 候选集。

#### 5. 后台服务按用户实例化

[ServiceFactory.ts](../../backend/src/services/ServiceFactory.ts)：

- 删除写死 `glm-4.7-flash / glm-4-plus / glm-4-flash` 的 `selectBestModelForBackgroundTasks` 与 `buildBackgroundFallbackChain`；
- 新增 `buildBackgroundModelChain(providers)`：按当前用户已启用模型的能力评分排序（`analysis` / `expert` / `reasoning` / `supportsThinking` / `speedTier`），Provider priority 与声明顺序作为同分次序；
- 记忆、实体、关系、Journal、知识、研究、规划服务改为 `Map<userId, UserLLMServices>` 懒加载；
- `getMemoryExtractor(userId)` 等全部入口增加 `userId`；配置变更时清空缓存，避免持有失效凭据；
- 启动恢复改为按 `registry.getOwnerUserIds()` **串行**执行，避免共享 JSONL 文件锁导致后续租户本轮被跳过。

#### 6. pending 队列租户隔离

[PendingQueue.ts](../../backend/src/utils/PendingQueue.ts)：

- `processAll` / `scheduleRetry` 增加 `shouldProcess` 过滤谓词，未命中项原样保留，不消费、不增加重试次数；
- 新增进程内 `filesInFlight` 集合，防止多个用户实例并发重写同一 JSONL。

MemoryExtractor / EntityExtractor：

- 构造函数增加 `ownerUserId`；
- `shouldProcessPendingItem` 判定归属，历史无 `userId` 的记录归 `default`。

#### 7. 其他资源边界

- **审计日志**：[data.ts](../../backend/src/api/routes/data.ts) 的 `GET /data/audit-logs` 普通用户只看本人，`scope === 'admin'` 才返回全量。
- **微信**：[wechat.ts](../../backend/src/api/routes/wechat.ts) 现有扫码会话、凭证、Bot 均为全局资源，在用户所有权落地前**临时仅管理员可访问**（H-1 完成后应恢复普通用户访问本人资源，而非永久管理员）。
- **Markdown**：[MarkdownWriter.ts](../../backend/src/storage/markdown/MarkdownWriter.ts) / [MarkdownReader.ts](../../backend/src/storage/markdown/MarkdownReader.ts) 的 `withUserScope` 增加 `path.normalize` + 越界校验，拒绝 `../` 穿越；此前只去掉开头斜杠，实际未阻止穿越。
- **移除模拟回复**：ThinkingPipeline 在无可用 Provider 时不再返回 `generateMockResponse` 的演示文本，改为明确错误提示，避免掩盖配置缺失。

---

### 四、测试与验证

新增 [llmTenantIsolation.test.ts](../../backend/tests/llmTenantIsolation.test.ts)，7 个用例：

1. Repository：A 不能读写删 B 的 Provider / Model，越权操作抛 `not found`；
2. 管理 API：跨用户 CRUD 返回 404，B 的资源保持原值；
3. Registry / ModelRouter：override、自动路由、后台链均只使用当前用户模型，且排除 embedding / 禁用模型；
4. 全局边界：普通用户访问微信接口 403、管理员 200；
5. 全局边界：普通用户只见本人审计日志，管理员可见全量；
6. Markdown：A/B 文件分离，`../` 穿越写入与读取均被拒绝；
7. pending：A 的重试不消费 B 任务，B 的 `retryCount` 不变。

验证结果：

- `pnpm run typecheck` 通过；
- `git diff --check` 通过；
- 全量 Jest：**30 套件 / 280 用例全部通过**（本次新增 7 个租户用例 + 10 个密码用例）。

---

### 五、遗留与下一步

1. **生产迁移未执行**：生产库当前尚无 `owner_user_id` 列。需先备份，再重启服务应用增量迁移，确认存量 4 Provider / 7 Model 归 `default`、注册用户不可见，然后验证真实登录、聊天与后台链路。
2. **H-1 微信所有权**：当前管理员限制只是止血，需按 owner 实现扫码会话、状态查询与凭证生命周期，再放开本人资源访问。
3. **H-2 / H-3 / H-4**：LLM 调用可靠性、记忆去重、可信回答仍按 [progress.md](./progress.md) 规划待执行。

未执行 Git 提交。
