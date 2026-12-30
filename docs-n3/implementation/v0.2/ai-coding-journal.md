# v0.2 AI 编码日志

> 记录每次 AI 开发任务的具体操作、决策与验证结果。状态标注：[待确认] / [已确认]。

## 2026-12-30 按规划开发：Agent 工作流程文档 + 阶段 2 全量数据迁移 [待确认]

**任务来源**：`progress.md` Phase 0（先理清 Agent 工作流程写 `agent-workflow.md`，再按 `../v0.1/cowagent-migration.md` 开发）。

### 1. 产出

| 文件 | 说明 |
|---|---|
| `docs-n3/implementation/v0.2/agent-workflow.md` | N3Agent 工作流程梳理（启动、消息链路、记忆/知识库、自进化、调度、多 Agent、与 N3 对应关系） |
| `scripts/migration/n3_export.ts` | 旧项目 SQLite 只读导出（Node 内置 `node:sqlite`，无第三方依赖），输出 `memory.json` / `relations.json` / `journal.json` / `events.json` / `markdown/` / manifest |
| `scripts/migration/n3_import.py` | 中间格式 → N3Agent 工作区导入适配（Python 标准库，幂等标记块） |
| `.gitignore` | 追加 `migration-data/`（含个人数据，不提交） |

导出中间数据目录：`migration-data/n3-export/`（默认，已被 gitignore）。

### 2. 迁移映射决策

| 旧数据 | 落点 | 处理 |
|---|---|---|
| `memory_nodes`（identity/preference/fact，活跃） | `~/n3-agent/MEMORY.md` 迁移标记块（身份与背景 / 偏好与相处方式 / 目标与记录） | 51 条 |
| `memory_nodes`（entity_*，活跃） | `~/n3-agent/knowledge/entities/<类型>/<名>.md` | 73 页，含 properties.summaryJson 摘要 |
| `memory_relations` | 实体页「关联」中的 `[[双链]]` / 记忆内容引用；两端均为普通记忆则写 `MEMORY.md`「记忆关联」 | 渲染 200 条，52 条因端点已归档/属测试用户跳过 |
| `conversation_journals` | `~/n3-agent/memory/YYYY-MM-DD.md`（按 start_time 本地时区归并，含关键决定/洞察） | 53 条 → 5 个日期文件 |
| `markdown_files`（type=memory） | `~/n3-agent/knowledge/sources/n3-memory/{profile,preferences}.md` | 目标用户 2 篇（其余 66 条表记录在磁盘已不存在，导出 manifest 标 `exists=false`） |
| `events` / `conversations` / `messages` | 仅归档在导出目录，不导入 | — |
| `memory_conflicts` | 不导入，作质量自查清单 | 保留在旧库 |

**关键取舍（请确认）**：
1. **主用户按"节点最多"自动识别**（未硬编码 userId），实际为 `be8fae5c-…`（160 节点）；另 2 个测试账号（共 5 节点：`用户身份：用户`、`王明` 等）不迁移，仅在报告列出。
2. **`archived=1` 的 36 条不写入活跃记忆**（视为用户显式废弃），但仍保留在 `memory.json` 导出中。
3. **journal 的 `user_id='default'`（48 条）合并迁移**（旧版无租户时期的同一用户日志），`--legacy-journal-user` 可关闭。
4. 旧库活跃节点里含明显测试残留（`child-A`、`child-B`、`D-P1 ??:???????`）以及若干重复偏好，已原样迁入，未静默清洗。

### 3. 验证结果

- 导出条数与旧库一致：`memory_nodes` 165（identity 61 / preference 22 / fact 7 / entity_* 75）、`relations` 252、`journals` 53、`events` 576、`markdown` 234 个 md。
- 导入报告：目标用户 160 节点 → 活跃 124（普通 51 + 实体 73）、归档跳过 36、关系渲染 200、journal 53（5 天）、画像文档 2。
- 幂等复跑：`MEMORY.md` diff 为空，迁移标记块不重复。
- 索引重建（`~/.venv/bin/python -m agent.memory.rebuild_index`）：`removed=1, chunks=93, files=83`（embedding `cowagent/text-embedding-3-small`）。
- 抽样检索命中：
  - 「现在的工作地点」→ `knowledge/entities/place/…1437房.md`、`knowledge/sources/n3-memory/profile.md`
  - 「王者荣耀还玩吗」→ `knowledge/entities/concept/王者荣耀.md`、`knowledge/sources/n3-memory/preferences.md`
  - 「妈妈姓名 陆珺」→ `knowledge/sources/n3-memory/profile.md`（0.98）、`knowledge/entities/person/陆珺.md`、`memory/2026-08-01.md`

### 4. 运行备注

- 系统 `python3`（3.15）缺 `requests`，重建索引/运行 N3Agent 需用 `~/.venv/bin/python`。
- 重建索引命令（必须从仓库根目录执行，且会调用 embedding API）：
  `cd /Users/dengyu/projects/N3Agent && ~/.venv/bin/python -m agent.memory.rebuild_index`
- 导入脚本写入 `~/n3-agent`，属于工作区外部路径；重跑导入命令：
  `python3 scripts/migration/n3_import.py --workspace ~/n3-agent`

### 5. 下一步（未完成）

- 阶段 1 剩余：`~/n3-agent` 实际启动 + 真实对话验证（模型/渠道配置已存在，未在本次任务内启动服务）。
- 阶段 3：真实使用观察（记忆召回准确度、主动提醒价值、历史检索、导出可迁移性）。
- 决定是否清理测试残留 fact 与重复偏好（需用户确认）。


## 2026-12-30 新项目独立化：N3Agent 品牌与数据目录 [待确认]

**背景**：作为新项目，不能继续写入上游 CowAgent 的目录（`~/.cow`、`~/cow`、安装目录 `CowAgent`），一切对外身份改为 `N3Agent` / `n3-agent`。

### 1. 改动范围

- **运行时目录**：默认数据目录 `~/.cow` → `~/.n3-agent`；默认工作区 `~/cow` → `~/n3-agent`；微信凭据文件名 `weixin_cow_credentials.json` → `weixin_n3agent_credentials.json`。涉及 `config.py`、`cli/data_root.py`、桌面端主进程、测试与脚本。
- **环境变量**：代码/脚本/CI/Docker 中 `COW_*` 前缀全部改为 `N3AGENT_*`（如 `N3AGENT_DATA_DIR`、`N3AGENT_DESKTOP`）。第三方模型服务相关的 `COWAGENT_API_KEY`、`cowagent_api_key` 保留不动（属外部服务标识）。
- **CLI**：`pyproject.toml` 项目名 `n3agent`，命令 `cow` → `n3-agent`；`cli/**` 提示文案与 `run.sh` / `scripts/run.ps1` 中的命令引用、安装目录、clone 地址（指向 `Aqvdrt/N3Agent`）同步更新。
- **桌面端**：`productName: N3Agent`、`appId: com.n3agent.desktop`、包名 `n3agent-desktop`；PyInstaller 后端产物 `cowagent-backend` → `n3agent-backend`（spec 重命名为 `desktop/build/n3agent-backend.spec`，`build-backend.sh`、`electron-builder*.js`、`.github/workflows`、测试引用同步）。
- **展示品牌**：`channel/web`、`desktop/src`、`mobile/src`、`agent/assets` 中展示用 `CowAgent` → `N3Agent`（含前端变量名）；仓库链接指向 `Aqvdrt/N3Agent`。
- **数据迁移复制**：`~/.cow` → `~/.n3-agent`、`~/cow` → `~/n3-agent`（含配置、记忆、知识库、索引）；旧目录保留给仍在本机运行的旧版 `CowAgent.app`，本项目代码不再读写旧目录。

### 2. 验证

- `~/.venv/bin/python -m py_compile` 通过；`load_config()` 打印默认工作区为 `/Users/dengyu/n3-agent`。
- `get_data_root()` 逻辑确认落到 `~/.n3-agent`；`n3_import.py --workspace` 默认已是 `~/n3-agent`。
- 复制后的 `~/n3-agent/memory/long-term/index.db` 完整性 ok（chunks 93 / files 83）。

### 3. 保留项（未改名，避免破坏外部兼容/协议）

- 外部服务/模型目录标识：`cowagent_api_key`、模型目录 provider「CowAgent」、`cowagent.cn` 文档/更新地址、`voice/cowagent`。
- 内部协议标识：请求头 `X-Cow-Desktop-Token`、`X-Cow-Local-Key`、`X-Cow-Device-Problem`、`X-CowAgent-Warning`；localStorage 键 `cow_theme` / `cow_local_device`；Service Worker `/__cow_instance__`；配置键 `cow_lang`。
- 上游自动更新地址（`cowagent.ai`）尚未改造，打包发行前需替换/关闭，避免把 N3Agent 更新成上游版本。
- 桌面端/mobile 尚未重新打包验证；旧版 `CowAgent.app` 仍指向旧目录，已另案提醒重启清理 malformed 日志。

### 4. 说明更正（桌面端运行方式）

桌面 App 是**独立运行**的：安装包内自带 PyInstaller 打包的 Python 后端，Electron 启动时由主进程在本地拉起（桌面版监听 `9876`），只需配置 LLM 模型与 API Key 即可对话与执行，不依赖外部服务器。此前表述"桌面端只要连后端"有误——那是仅针对 `npm run dev` 开发模式（从父目录源码拉起后端）与浏览器/手机远程连接场景。

### 5. 下一步

- 重新打包桌面版（`build-backend.sh` + `npm run dist:mac`）验证 N3Agent 命名与独立运行。
- 替换/关闭上游自动更新源；决定是否同步改内部协议头与配置键。


## 2026-12-30 更新源关闭 + 内部协议标识改名 [待确认]

**任务来源**：品牌独立化后的收尾——不能连接上游更新源；确认外部服务标识不动；能安全改的协议标识改掉。

### 1. 自动更新（已关闭上游源）

- 原机制：`desktop/src/main/updater.ts` 用 `electron-updater` generic provider，双源 `cowagent.ai`（R2）/`cowagent.cn`（CN 镜像），读取 `latest*.yml`，失败换源重试；可用 `resources/app-config.json` 的 `updateFeedUrl` 覆盖。
- 改动：`desktop/package.json` 删除 `publish` 块（不再生成上游 `app-update.yml`）；`updater.ts` 中 `FEED_HOSTS=[]`，`initUpdater` 与 `checkForUpdates` 在未配置 `updateFeedUrl` 时直接返回/`not-available`，`applyFeedUrl` 无 URL 仅记录日志；移除未使用的 `isLegacyWindows` 与 `os` 导入。
- 未来启用自有源：在打包的 `resources/app-config.json` 填 `{"updateFeedUrl": "https://<自有域名>/update/"}`，按 electron-builder 产物结构上传 `latest*.yml` + 安装包即可，无需改代码。

### 2. 外部服务标识（保留不改）

`cowagent_api_key` / `cowagent_api_base`、模型目录中的「CowAgent」provider、`COWAGENT_*` 上游服务环境变量、`voice/cowagent`、`cowagent.cn`/`cowagent.ai` 文档与官网链接、插件 id `cow_cli` 与注册键 `COW_CLI`——这些指向 CowAgent 外部服务或已有插件约定，改名会断联，保持不动。

### 3. 协议标识（已改）

- 请求头：`X-Cow-Desktop-Token`→`X-N3Agent-Desktop-Token`、`X-Cow-Local-Key`→`X-N3Agent-Local-Key`、`X-Cow-Device-Problem`→`X-N3Agent-Device-Problem`、`X-CowAgent-Warning`→`X-N3Agent-Warning`（含 `HTTP_X_*` 映射）。
- Cookie：`cow_auth_token`→`n3agent_auth_token`；设备令牌前缀 `cowd.`→`n3d.`（`mobile/src/api/pairing.ts` 同步）；Service Worker 作用域 `__cow_instance__`→`__n3agent_instance__`；`cow-instance`→`n3agent-instance`；`__COW_DEFAULT_THEME__/__COW_DEFAULT_LANG__`→`__N3AGENT_DEFAULT_*`；拖拽 MIME `application/x-cow-workspace-file`→`application/x-n3agent-workspace-file`；配置键 `cow_lang`→`n3agent_lang`（`~/.n3-agent/config.json` 已迁移）；~40 个 localStorage `cow_*` 键 → `n3agent_*`；编辑框类 `.cow-edit-`→`.n3agent-edit-`。Python 内部 ContextVar 名未改（进程内变量，不对外）。
- 影响：旧设备 token 与新 cookie 均失效，桌面端/手机端需重新登录或重新配对；旧的 localStorage 偏好（主题等）会回到默认一次。

### 4. 验证

- `pytest`：`test_openai_chat_api.py` / `test_model_catalog_api.py` 修复品牌文案期望后 97 passed；核心协议/改名测试 114 passed。
- 改动过的 `channel/web/**/*.js` 全部 `node --check` 通过。
- 启动 `app.py` 验证首页标题为 `N3Agent Console`（9899 端口正常监听后已关闭）。
- 桌面端未重新打包；`desktop/node_modules` 不存在，未运行 `tsc` 类型检查。


## 2026-12-30 文档整理：开发流程与 Agent 工作流拆分 [待确认]

- 新增 `project-dev-workflow.md`：项目组成、运行时目录/命名与协议标识约定、环境准备、本地开发运行（源码/桌面/移动）、测试、构建打包（macOS/Windows/CI）、自动更新机制（已关闭上游源 + `updateFeedUrl` 自有源启用方式）、常见问题排查。
- `agent-app-workflow.md`：移出原「运行形态与配置文件」到开发流程文档，仅保留消息链路、记忆知识库、自进化、任务调度、旧项目映射；顶部增加运行时数据位置速查与文档互链。
- `progress.md`：修正 `agent-workflow.md` 引用为 `agent-app-workflow.md`，新增 Phase 0-1b 行。


## 2026-12-30 服务器部署与一行安装支持 [待确认]

- README Quick Start 改为 N3Agent 自己的 raw 一行安装地址（Linux/macOS `run.sh`、Windows `scripts/run.ps1`），CLI 示例 `cow` → `n3-agent`；Docker 改为本地 `docker/Dockerfile.latest` 构建，不再引用上游镜像。
- `cli/update_service.py` 的 `GITHUB_REPO` 从 `zhayujie/CowAgent` 改为 `Aqvdrt/N3Agent`，避免 `n3-agent update`/控制台更新拉到上游代码。
- `docker/docker-compose.yml` 改为 `build` 本地镜像 `n3agent:latest`，卷名 `n3-agent`/`n3-agent-data`。
- `project-dev-workflow.md` 新增「服务器部署」（systemd、CLI daemon、Docker、数据备份）与「一行安装」两节。
- 验证：`tests/test_update_service_timeouts.py` 5 passed；当前环境无法直连 GitHub（curl 返回 000），一行安装的远端可达性需在部署环境验证。


## 2026-12-31 移动端运行与构建变量统一 N3AGENT_ 前缀 [待确认]

**背景**：手机端原生壳仍沿用上游 `COW_*` 环境变量、`~/.cow` 数据目录与 Android 签名/构建属性，导致与后端已改名的 `N3AGENT_*` 脱节，且 CI 的 `N3AGENT_RELEASE_*` 与 Gradle 期望的 `COW_RELEASE_*` 不一致。

### 改动

- Android `CowKernel.kt`、iOS `CowKernel.m`、HarmonyOS `CowKernelModule.ets`：启动内嵌内核时环境变量改为 `N3AGENT_DEPLOYMENT`、`N3AGENT_DATA_DIR`、`N3AGENT_WEB_PORT`、`N3AGENT_LANG`；数据目录与首次配置判断由 `~/.cow` 改为 `~/.n3-agent`，注释同步。
- Android `app/build.gradle`：签名属性改为 `N3AGENT_RELEASE_STORE_FILE/STORE_PASSWORD/KEY_ALIAS/KEY_PASSWORD`；构建参数改为 `-Pn3agentPython`、`-Pn3agentAppControl`、`-Pn3agentAppVersion`。
- 同步 `.github/workflows/release-android.yml` 的 Gradle 参数、`mobile/ios/Podfile` 的 `N3AGENT_PYTHON`、`mobile/README.md` 与 `project-dev-workflow.md` 的签名/参数说明。

### 保留

- `mobile/harmony/...` 中的内部宏 `COW_ARKTS_METHOD`、`COW_KERNEL_PYTHON` 与模块常量 `COW_*_MODULE` 属原生代码内部标识，未对外暴露，暂不改名。
- 外部服务标识继续保留。

### 验证

- 全量检索 `mobile/`、CI 与 v0.2 文档，运行/构建相关的旧 `COW_*` / `cowPython` / `cowApp*` 已清理；`git diff --check` 通过。

### 追加：Android 正式包打包成功

- 失败原因：`mobile/src/components` 中仍保留 `CowAgentSignIn.tsx` / `CowAgentServicePanel.tsx` 文件名，但 `ProviderSheet.tsx` / `OnboardingGuide.tsx` 已改为导入 `./N3AgentSignIn` / `./N3AgentServicePanel`，Metro 打包 release JS 时报模块不存在。
- 处理：将两个文件重命名为 `N3AgentSignIn.tsx`、`N3AgentServicePanel.tsx`（内部导出已是 `useN3AgentSignIn`、`N3AgentServicePanel`），`pnpm run typecheck` 通过。
- 配置 `JAVA_HOME=/opt/homebrew/opt/openjdk@17` 与 Python 3.13 PATH 后执行 `./gradlew assembleRelease`，`BUILD SUCCESSFUL`，产出 `mobile/android/app/build/outputs/apk/release/app-release.apk`（约 93M，已用 `N3AGENT_RELEASE_*` 正式签名）。


## 2026-12-31 全项目 Logo 替换为 n3_logo_fold.png [待确认]

- 以 `desktop/resources/n3_logo_fold.png` 为源，重新生成全端图标：桌面端 `resources/icon.png/.ico/.icns`、渲染端 `assets/logo.png` / `n3_logo.png`；Web 与文档 `logo.jpg`、`favicon.ico`、`guest/launcher.jpg`；Android `mipmap-*` 启动图标与 `drawable-*` 自适应前景；iOS `AppIcon.appiconset`、`LaunchLogo` 及 `AppIcon.icon/Assets/logo.svg`；HarmonyOS `app_icon.png`、`startIcon.png`；移动端内嵌 `mobile/src/assets/logo-mark.png`。
- 不透明图标统一以白色为底合成，Android 自适应前景保留透明背景并维持 2/3 安全区；`icon.icns` 已通过 `iconutil` 解包校验，ICO 各尺寸已校验。


## 2026-12-31 全项目图标改用 n3_logo_fold.svg 并保留透明背景 [待确认]

- 以 `desktop/resources/n3_logo_fold.svg` 为源，用 `sips` 直接矢量栅格化，重新生成全端透明 RGBA 图标：桌面端 `icon.png/.ico/.icns`、渲染端 `logo.png`、`n3_logo.png`；Android mipmap 与自适应前景（2/3 安全区）；iOS AppIcon/LaunchLogo 与 Icon Composer `logo.svg`；HarmonyOS `app_icon.png`、`startIcon.png`；移动端 `logo-mark.png`；Web/文档 `favicon.ico`。
- 因 JPEG 不支持透明，Web 与文档 logo 改为 PNG：新增 `channel/web/static/logo.png`、`channel/web/static/guest/launcher.png`、`docs/images/logo.png`，删除对应 `.jpg`，同步更新 Web 模板/JS、桌面端引用、访客分享默认图 MIME 与 `docs/docs.json`；更新 `tests/test_guest_share.py` 断言为 `image/png`。
- 验证：所有 PNG/ICO/ICNS 角点 alpha=0；`node --check` 通过；`tests/test_guest_share.py`、`test_web_console_assets.py`、`test_web_themes.py` 共 103 passed, 1 skipped。
