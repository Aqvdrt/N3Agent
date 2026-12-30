# N3Agent 项目开发、构建、运行与更新流程

**状态**：[待确认]
**创建日期**：2026-12-30
**关联文档**：[progress.md](./progress.md) · [agent-app-workflow.md](./agent-app-workflow.md) · [ai-coding-journal.md](./ai-coding-journal.md)

> 本文记录 N3Agent（fork 自 CowAgent）作为**工程**的要点：目录与命名、运行时数据位置、本地开发、测试、构建打包、更新机制、品牌/协议标识约定与常见问题。Agent 运行时的内部工作链路见 [agent-app-workflow.md](./agent-app-workflow.md)。

---

## 一、项目组成

| 模块 | 位置 | 说明 |
|---|---|---|
| Python 后端 | 仓库根目录（`app.py`、`agent/`、`channel/`、`bridge/`、`cli/`） | web.py 框架；提供 Web 控制台、渠道接入、Agent 运行时 |
| Web 控制台 | `channel/web/` | 后端自带的静态页面与 JS，默认 `http://127.0.0.1:9899` |
| 桌面端 | `desktop/` | Electron 33 + React + Vite；安装包内通过 PyInstaller 打包 `n3agent-backend`，可独立运行 |
| 移动端 | `mobile/` | React Native（android / ios / harmony / web） |
| 迁移脚本 | `scripts/migration/` | `n3_export.ts`（Node 内置 `node:sqlite` 只读导出）→ `n3_import.py`（幂等导入） |
| CLI | `pyproject.toml` | 项目名 `n3agent`，命令 `n3-agent`（`cli.cli:main`） |
| 发布配置 | `.github/workflows/` | `release.yml`（桌面三端构建）、`release-android.yml`、镜像构建等 |

---

## 二、运行时目录与命名约定

### 1. 目录

| 项 | 路径 | 说明 |
|---|---|---|
| 数据目录 | `~/.n3-agent/` | `config.json`、`run.log`、`user_datas.pkl`、`device/`、`plugins/`、`browser_profile/`；可用 `N3AGENT_DATA_DIR` 覆盖 |
| Agent 工作区 | `~/n3-agent/` | `config.json` 的 `agent_workspace` 默认值；`MEMORY.md`、`knowledge/`、`memory/`、`scheduler/`、`agents/`、`skills/` 等 |
| 记忆索引库 | `~/n3-agent/memory/long-term/index.db` | SQLite + FTS5 + 向量列 |
| 旧项目目录 | `~/.cow/`、`~/cow/` | **保留不动**，仅旧的 `CowAgent.app` 使用；N3Agent 代码不再读写 |

> 禁止把新代码的数据写回 `~/.cow` 或 `~/cow`；旧数据迁移采用复制（`cp -a`），旧目录留给旧版 App 过渡。

### 2. 命名与标识约定

**已改为 N3Agent 的对外身份**：
- 环境变量前缀：`N3AGENT_*`（如 `N3AGENT_DATA_DIR`、`N3AGENT_DESKTOP`）
- 配置键：`n3agent_lang`；微信凭据文件 `weixin_n3agent_credentials.json`
- 桌面端：`productName: N3Agent`、`appId: com.n3agent.desktop`、包名 `n3agent-desktop`；PyInstaller 产物 `desktop/build/dist/n3agent-backend/`
- 展示品牌：Web 控制台标题 `N3Agent Console`、桌面/移动端展示文案、仓库链接 `https://github.com/Aqvdrt/N3Agent`

**协议标识（已改名，改动后需重新配对/登录）**：
- 请求头：`X-N3Agent-Desktop-Token`、`X-N3Agent-Local-Key`、`X-N3Agent-Device-Problem`、`X-N3Agent-Warning`（含 `HTTP_X_N3AGENT_*`）
- Cookie：`n3agent_auth_token`
- 设备令牌前缀：`n3d.`（`mobile/src/api/pairing.ts` 同步）
- Service Worker 作用域：`__n3agent_instance__`；实例标识 `n3agent-instance`
- 模板变量：`__N3AGENT_DEFAULT_THEME__` / `__N3AGENT_DEFAULT_LANG__`
- 拖拽 MIME：`application/x-n3agent-workspace-file`
- ~40 个 localStorage 键 `n3agent_*`；编辑框类 `.n3agent-edit-`
- Python 进程内 ContextVar 名（如 `cow_strict_url_guard`）未改，不对外。

**保留不改的外部服务 / 兼容标识**（改了会断联或破坏既有插件约定）：
- `cowagent_api_key` / `cowagent_api_base`、模型目录里的「CowAgent」provider、`COWAGENT_*` 上游服务环境变量
- `voice/cowagent`、`cowagent.cn` / `cowagent.ai` 官网与文档链接
- 插件目录/插件 id `cow_cli`、插件注册键 `COW_CLI`

> 改名影响：旧设备 token 与旧 cookie 失效，桌面端/手机端需重新登录或重新配对；旧 localStorage 偏好会回默认一次。

---

## 三、环境准备

- **Python**：推荐 3.12（本机 `/opt/homebrew/bin/python3.12`）。系统 `python3` 为 3.15，仅用于执行 `python3 -m venv` 等脚本；运行后端需完整依赖。安装后注册 `n3-agent` 命令：
  ```bash
  cd /Users/dengyu/projects/N3Agent
  /opt/homebrew/bin/python3.12 -m venv .venv
  .venv/bin/pip install -r requirements.txt
  .venv/bin/pip install pytest              # 跑测试需要
  .venv/bin/pip install -e . --no-deps      # 注册 n3-agent CLI（editable）
  mkdir -p ~/.local/bin
  ln -sf "$PWD/.venv/bin/n3-agent" ~/.local/bin/n3-agent
  n3-agent version                            # 应输出 n3-agent 2.3.2
  ```
  若终端找不到 `n3-agent`，确认 `~/.local/bin` 在 `PATH` 中并执行 `hash -r`。
- **Node**：桌面端建议 Node 20+（CI 使用 Node 20）；可用 `pnpm` 或 `pnpm`（仓库为 `desktop/package.json`、`mobile/package.json`，脚本里混用 `pnpm run` 是正常的）。
- **桌面端依赖**：`cd desktop && pnpm install`（或 `pnpm install`；仓库不带 `node_modules`，未安装前无法跑 `tsc` / `vite`）。
- **移动端**：React Native 原生环境（Android Studio / Xcode / Harmony 工具链），脚本见 `mobile/package.json`：`android`、`ios`、`harmony`、`web`、`typecheck`、`lint`；Android 打包步骤见「六、构建与打包 → 3. 移动端」。

---

## 四、本地开发运行

### 1. 源码运行后端 + Web 控制台

```bash
cd /Users/dengyu/projects/N3Agent
.venv/bin/python app.py          # 前台运行，Ctrl+C 停止

# 或使用 CLI 后台守护（需先按「三、环境准备」注册 n3-agent）
n3-agent start                   # 后台启动，PID 文件在项目根 .n3-agent.pid
n3-agent status                  # 运行状态（应显示 N3Agent）
n3-agent logs                    # 查看日志（~/.n3-agent/nohup.out）
n3-agent stop / restart          # 停止 / 重启
```
- 监听 `127.0.0.1:9899`（只监听本机；公网访问需在配置里设 `web_host: 0.0.0.0` 并配置 `web_password`）。
- 配置文件读取 `~/.n3-agent/config.json`（不存在时用仓库内 `config-template.json`）。
- **启动前严格校验 `config.json`**：JSON 非法时 `n3-agent start` 会打印出错行列并退出，不会自动修复或回退模板；修复后重新启动。
- 本机现有配置 `channel_type` 为 `web,weixin`，启动时会同时拉起微信渠道（未登录时打印二维码链接）。
- 另有运维脚本 `run.sh`（macOS/Linux 安装与管理引导）、`scripts/run.ps1`（Windows），安装目录为 `N3Agent`，CLI 为 `n3-agent`。

### 2. 桌面端开发模式

```bash
cd /Users/dengyu/projects/N3Agent/desktop
pnpm install
pnpm run dev        # = pnpm run build && electron .
# 或热更新：npm run dev:hot（vite + tsc watch + electron）
```
- 开发模式（`!app.isPackaged`）下主进程从**仓库根目录**拉起 Python 后端：`getBackendPath()` 返回仓库根，`PythonBackend` 依次尝试 `repo/.venv/bin/python`（Windows `.venv\Scripts\python.exe`）、`python3`/`python`，执行 `app.py`，工作目录为仓库根。
- 桌面端后端优先端口 **9876**（避开 Web 控制台 9899），被占用时回退到 `19876`/`29876`/`39876`/`49876`/`55876`。
- 源码运行 `python app.py` 与桌面 dev 不要同时抢占同一套配置/端口；桌面 dev 会自行管理后端进程。

### 3. 移动端开发

```bash
cd mobile
pnpm install
pnpm run android   # 或 ios / harmony
pnpm run web       # 浏览器调试
pnpm run typecheck
```

---

## 五、测试与验证

```bash
# 常用核心测试（改名/配对/控制台资产/配置）
.venv/bin/python -m pytest -q \
  tests/test_data_root.py tests/test_cli_workspace_dir.py tests/test_web_device_pairing.py \
  tests/test_web_console_assets.py tests/test_web_themes.py tests/test_config_env_key_registry.py \
  tests/test_cli_env_workspace.py tests/test_cow_cli_config_atomic_write.py

# OpenAI 兼容层与模型目录
.venv/bin/python -m pytest -q tests/test_openai_chat_api.py tests/test_model_catalog_api.py
```
- 前端 JS 语法检查：对改动的 `channel/web/**/*.js` 执行 `node --check <file>`。
- 打包前桌面端 `pnpm run build` 会跑 `vite build` + `tsc -p tsconfig.main.json` 类型检查。
- 记忆索引重建（需 embedding provider，读取 `~/.n3-agent` 配置）：
  ```bash
  cd /Users/dengyu/projects/N3Agent
  .venv/bin/python -m agent.memory.rebuild_index
  ```

---

## 六、构建与打包

### 1. 桌面端 macOS 本机打包

```bash
# 第 1 步：PyInstaller 打包 Python 后端（onedir）
cd /Users/dengyu/projects/N3Agent
PYTHON=/opt/homebrew/bin/python3.12 bash desktop/build/build-backend.sh
# 产物：desktop/build/dist/n3agent-backend/
# 脚本在 desktop/build/.venv-build 建隔离构建环境；优先自动寻找 python3.11 → 3.12 → 3.10 → python3

# 第 2 步：打 Electron 安装包（需要 desktop/node_modules）
cd desktop
pnpm install
CSC_IDENTITY_AUTO_DISCOVERY=false pnpm run dist:mac
# 产物：desktop/release/N3Agent-<version>-<arch>.dmg / .zip
```
- 无 Apple 开发者证书时用 `CSC_IDENTITY_AUTO_DISCOVERY=false`；否则签名阶段可能报错。
- 快速验证可不打 dmg：`pnpm run build && npx electron-builder --mac --dir`，产物 `desktop/release/mac-arm64/N3Agent.app`。
- 运行：`open desktop/release/mac-arm64/N3Agent.app`；首次被 Gatekeeper 拦截可右键 → 打开，或 `xattr -dr com.apple.quarantine <path>/N3Agent.app`。
- 打包产物中后端位于 `Contents/Resources/backend/n3agent-backend`，`resources/app-config.json`、`themes/`、`icon` 作为额外资源打入。
- 只改图标/前端时不需要重跑第 1 步；只改后端时才重跑第 1 步。先执行桌面端构建（`pnpm run build`）确认 `vite build` 与 `tsc` 均通过。
- 已验证：上述流程可在 Apple Silicon Mac 上生成 `desktop/release/N3Agent-2.3.2-arm64.dmg`、`.zip` 和 `release/mac-arm64/N3Agent.app`。`desktop/package.json` 的 `build.publish` 为 `[]` 且脚本带 `--publish never`，用于关闭 electron-builder 自动发布/更新元数据。

### 2. Windows 打包

- `pnpm run dist:win` 需要在 **Windows 主机**执行（PyInstaller 后端必须在 Windows 上构建，不能从 macOS 交叉打完整安装包）。
- 仓库 CI `.github/workflows/release.yml` 提供矩阵：macOS arm64、macOS x64、Windows x64（Python 3.11 + Node 20，`stamp-backend-version.sh` 写入版本，`pnpm ci && pnpm run build`，`electron-builder` 产出并上传产物）。

### 3. 移动端（Android 打包）

前置环境（macOS 本机，构建配置见 `mobile/android/build.gradle`）：

- JDK 17
- Android SDK：`compileSdk/targetSdk 36`、`build-tools 36.0.0`、`ndk 27.1.12297006`、`minSdk 24`（Android Studio 的 SDK Manager 中安装；默认路径 `~/Library/Android/sdk`）
- Python 3.13（Chaquopy 内核要求；`mobile/android/app/build.gradle` 默认查找 `python3.13`）

```bash
brew install openjdk@17 python@3.13
export JAVA_HOME=/opt/homebrew/opt/openjdk@17
export PATH="$JAVA_HOME/bin:/opt/homebrew/opt/python@3.13/bin:$PATH"
# 若 Android SDK 不在默认位置，写入 mobile/android/local.properties：
# sdk.dir=/Users/<你>/Library/Android/sdk
```

**打测试包（debug APK）**

```bash
cd /Users/dengyu/projects/N3Agent/mobile
pnpm install
cd android
./gradlew assembleDebug
# 如果 python3.13 不在 PATH，追加参数：
# ./gradlew assembleDebug -Pn3agentPython=/opt/homebrew/opt/python@3.13/bin/python3.13
```
- 产物：`mobile/android/app/build/outputs/apk/debug/app-debug.apk`
- 安装：`adb install -r app/build/outputs/apk/debug/app-debug.apk`
- 首次构建会下载 Gradle 9.0.0、Android 依赖与 Chaquopy Python 包（`mobile/kernel/requirements.txt`），需要网络和较长时间。
- 移动端可以用 pnpm：已在 `mobile/pnpm-workspace.yaml` 配置 `nodeLinker: hoisted`（pnpm 12 不再读取 `.npmrc` 的 `node-linker`），并直接声明 `@react-native/gradle-plugin` devDependency。若改了 `package.json` 需 `pnpm install --no-frozen-lockfile` 更新 `pnpm-lock.yaml`。`allowBuilds` 已放行 `dooboolab-welcome`、`hyochan-welcome`。改完依赖需 `rm -rf mobile/node_modules && pnpm install --no-frozen-lockfile` 让 hoisted 布局完整重建。

**打正式签名包（release APK）**

先生成一次 keystore（之后一直复用）：

```bash
keytool -genkeypair -v \
  -keystore ~/n3agent-release.keystore \
  -alias n3agent -keyalg RSA -keysize 2048 -validity 10000
```

在 `~/.gradle/gradle.properties` 写入（也可用同名环境变量）：

```properties
N3AGENT_RELEASE_STORE_FILE=/Users/<你>/n3agent-release.keystore
N3AGENT_RELEASE_STORE_PASSWORD=<keystore密码>
N3AGENT_RELEASE_KEY_ALIAS=n3agent
N3AGENT_RELEASE_KEY_PASSWORD=<key密码>
```

- `<keystore密码>` 是 keystore 文件密码（`STORE_PASSWORD`）；`<key密码>` 是该 alias 对应私钥的密码（`KEY_PASSWORD`）。用上面 `keytool` 命令生成时，如果提示“Enter key password”直接回车，**两者就是同一个密码**，填一样的值即可。
- 只是打测试包（`assembleDebug`）不需要配置以上任何签名变量，只有打正式包 `assembleRelease` 才需要。

```bash
cd /Users/dengyu/projects/N3Agent/mobile/android
./gradlew assembleRelease
# 若 python3.13 不在 PATH，同样加 -Pn3agentPython=...
```

- 产物：`mobile/android/app/build/outputs/apk/release/app-release.apk`
- 没有 `N3AGENT_RELEASE_STORE_FILE` 时 release 构建会直接报错（可先用 `assembleDebug` 测试）；正式包必须始终用同一 keystore 签名，否则无法覆盖升级且会丢数据。
- 实时调试可用 `cd mobile && pnpm run android`（需模拟器/真机在线）；iOS / Harmony 分别用 `pnpm run ios` / `pnpm run harmony`（见 `mobile/package.json` 与 `.github/workflows/release-android.yml`）。
- 修改配对令牌前缀或协议标识时，需同步 `mobile/src/api/pairing.ts` 与后端 `channel/web` 实现。

### 4. 桌面端独立运行说明

- 打包后的桌面 App **内嵌 Python 后端，可独立运行**：Electron 主进程启动后拉起 `resources/backend/n3agent-backend`，数据目录固定 `~/.n3-agent`，不依赖外部服务器；只需配置 LLM 模型与 API Key 即可对话和执行。
- 此前"桌面端只要连后端"的表述仅适用于 `pnpm run dev` 开发模式（从父目录源码拉起后端）或浏览器/手机远程连接场景。

---

## 七、服务器部署

### 1. 方式一：先跑 `run.sh` 脚本（推荐）

服务器（Linux，Python 3.10+、git 可用、能访问 GitHub）上直接执行仓库里的安装脚本，效果与手动安装一致且更省事：

```bash
# A. 仓库公开时：一行安装
bash <(curl -fsSL https://raw.githubusercontent.com/Aqvdrt/N3Agent/master/run.sh)

# B. 仓库私有 / 已提前 clone 时：进入项目目录直接跑本地脚本
git clone git@github.com:Aqvdrt/N3Agent.git   # 或 HTTPS + PAT
cd N3Agent
bash run.sh
```

脚本会自动完成：检查 Python → `git clone` 到 `N3Agent/`（已有项目目录则跳过；若在旧 `CowAgent` 目录或 `~/.n3-agent` 内执行会自动纠正）→ 自动停止/卸载旧 `cowagent` 包并清理残留 `cli` 模块 → 安装 `requirements.txt` 并 `pip install -e .` 注册 `n3-agent` → 交互选择模型/渠道并生成 `~/.n3-agent/config.json` → 以后台 daemon 方式启动服务（PID 文件 `.n3-agent.pid`，日志 `~/.n3-agent/nohup.out`）。

> 启动前会严格校验 `~/.n3-agent/config.json`；JSON 损坏时会直接打印出错行列并退出，**不会自动修复或回退模板**。修好后重新执行脚本或 `n3-agent start`。

**脚本装完后，服务器还需手动补两步（脚本不会改这两项）**：

```bash
# 1) 对外访问配置（推荐保持 127.0.0.1 只让 Nginx/Caddy 反代；直接暴露则改 0.0.0.0）
#    编辑 ~/.n3-agent/config.json：
#    "web_host": "0.0.0.0"（或 127.0.0.1 + 反代）
#    "web_password": "<强密码>"
# 2) 重启生效 + 放行防火墙/安全组 9899
n3-agent restart
n3-agent status
```

> 与手动 systemd 的差别：`run.sh` 启动的是普通后台进程，**不会开机自启、崩溃后不会自动拉起**。若需要长期无人值守，建议在脚本装完后按下面的「方式二」补一个 systemd 服务（先 `n3-agent stop`，再由 systemd 接管）。

### 1.1 把本机数据迁移到新服务器（可选）

本地与服务器是**两个独立实例**，代码不会自动同步记忆/配置/设备。需要让服务器沿用本地数据时，先停本地服务再打包（避免 SQLite / git 仓库复制到一半损坏）：

```bash
# 本机执行
n3-agent stop
tar czf /tmp/n3-agent-data.tar.gz \
  -C ~ \
  --exclude='.n3-agent/browser_profile' \
  --exclude='n3-agent/system/assets/repo.git' \
  .n3-agent n3-agent
scp /tmp/n3-agent-data.tar.gz root@<服务器IP>:/tmp/
```

```bash
# 服务器执行（先停服务，再覆盖）
n3-agent stop
tar xzf /tmp/n3-agent-data.tar.gz -C /root
rm -rf /root/n3-agent/system/assets/repo.git     # 让它启动后自动重建
chown -R root:root /root/.n3-agent /root/n3-agent
find /root/.n3-agent /root/n3-agent -name '._*' -delete
n3-agent start
```

- 迁移后建议在会话执行 `/memory rebuild-index` 重建记忆索引；需要浏览器工具时在服务器执行 `n3-agent install-browser`。
- **数据同步令牌按项目真实路径哈希分目录存放**：本地 `~/.n3-agent/device/N3Agent-<本地hash>/assets_sync.json` 不会匹配服务器 `N3Agent-<服务器hash>`。迁移后应在服务器 Web 控制台（`http://<服务器IP>:9899`）重新填写一次「配置管理 → 数据同步」的仓库和令牌；或在本地/服务器确认后把令牌复制到服务器当前实例目录（见「十、常见问题排查」）。
- 迁移后的配置若在服务器改成 `web_host: 0.0.0.0`，记得同步网络安全组放行 `9899`。

### 2. 方式二：systemd 常驻（手动部署 / 长期运行推荐）

以 Ubuntu/Debian 云服务器为例（需要 Python 3.10+，推荐 3.12、git）：

```bash
# 1. 拉代码（目录可自定，下面以 /opt/N3Agent 为例）
sudo mkdir -p /opt/N3Agent && sudo chown "$USER" /opt/N3Agent
git clone https://github.com/Aqvdrt/N3Agent.git /opt/N3Agent
cd /opt/N3Agent

# 2. 安装依赖（独立 venv，避免污染系统 Python）
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install -e .        # 注册 n3-agent 命令

# 3. 准备配置
mkdir -p ~/.n3-agent
cp config-template.json ~/.n3-agent/config.json
# 编辑 ~/.n3-agent/config.json：
#   "web_host": "0.0.0.0"      对外监听（仅反向代理访问时可保持 127.0.0.1）
#   "web_password": "<强密码>"  公网访问必须设置
#   "agent_workspace": "/home/<user>/n3-agent"（默认即此）
# 模型与 API Key 推荐启动后在 Web 控制台配置

# 4. 注册 systemd 服务
sudo tee /etc/systemd/system/n3agent.service >/dev/null <<EOF
[Unit]
Description=N3Agent
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=/opt/N3Agent
ExecStart=/opt/N3Agent/.venv/bin/python /opt/N3Agent/app.py
Restart=always
RestartSec=3
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now n3agent
sudo systemctl status n3agent
journalctl -u n3agent -f           # 查看日志
```

- 放行防火墙/安全组端口 `9899`（如云厂商安全组）。
- 生产环境建议用 Nginx/Caddy 做 HTTPS 反向代理到 `127.0.0.1:9899`，而不是直接暴露明文端口；并将 `web_host` 保持 `127.0.0.1`。
- 升级：`cd /opt/N3Agent && git pull && .venv/bin/pip install -r requirements.txt && sudo systemctl restart n3agent`。

### 3. 方式三：CLI 后台守护

在服务器上也可以不写 systemd，直接用 `n3-agent` 管理：

```bash
cd /opt/N3Agent
n3-agent start        # 后台 daemon 启动，PID 文件 .n3-agent.pid，日志 ~/.n3-agent/nohup.out
n3-agent status       # 运行状态
n3-agent logs         # 查看日志
n3-agent restart      # 重启
n3-agent stop         # 停止
```
> daemon 模式下进程不随 systemd 自启；服务器长期运行仍推荐方式一装完补 systemd，或直接方式二。

### 4. 方式四：Docker 部署

Docker 镜像需从本项目源码自行构建（**不要**使用上游 `zhayujie/cowagent` 镜像）：

```bash
git clone https://github.com/Aqvdrt/N3Agent.git && cd N3Agent
docker compose -f docker/docker-compose.yml up -d --build
```

- 构建文件：`docker/Dockerfile.latest`（Python 3.10-slim，安装依赖与 Playwright headless，可选 `INSTALL_BROWSER=false` / `INSTALL_NODE=false` 缩小镜像）。
- 数据卷：`docker/n3-agent` → 容器 `/home/agent/n3-agent`（工作区）、`docker/n3-agent-data` → `/home/agent/.n3-agent`（配置/日志/凭据）。
- 对外访问：在 `docker/docker-compose.yml` 的 environment 里设置 `WEB_HOST: '0.0.0.0'`、`WEB_PASSWORD: '<强密码>'`（以及模型 API Key），再 `docker compose -f docker/docker-compose.yml up -d`。
- 更新镜像：`git pull && docker compose -f docker/docker-compose.yml up -d --build`。

### 5. 数据备份

服务器迁移/备份只需打包两个目录：`~/.n3-agent`（配置、设备、日志）与 `~/n3-agent`（记忆、知识库、索引、调度、技能）。**打包前先 `n3-agent stop`**，并排除 `~/.n3-agent/browser_profile`（体积大）和 `~/n3-agent/system/assets/repo.git`（启动会自动重建）；索引 `memory/long-term/index.db` 可重建（`.venv/bin/python -m agent.memory.rebuild_index`）。

---

## 八、一行安装（Linux / macOS / Windows）

README 的「Source Install」一行安装依赖仓库中的 `run.sh`（Bash）与 `scripts/run.ps1`（PowerShell），执行流程：

1. `curl/irm` 拉取脚本并执行（不落盘依赖本地文件）；
2. 脚本自动 `git clone https://github.com/Aqvdrt/N3Agent.git` 到当前目录的 `N3Agent/`（已存在会备份）；
3. 检查 Python（>=3.7，推荐 3.11/3.12）并安装 `requirements.txt`、`pip install -e .` 注册 `n3-agent`；
4. 交互式选择模型/渠道，生成 `~/.n3-agent/config.json`；
5. 启动服务，Web 控制台监听 `9899`。

**新项目启用方式**：

```bash
# Linux / macOS
bash <(curl -fsSL https://raw.githubusercontent.com/Aqvdrt/N3Agent/master/run.sh)

# Windows PowerShell
irm https://raw.githubusercontent.com/Aqvdrt/N3Agent/master/scripts/run.ps1 | iex
```

- 仓库已确认公开，raw 链接可直接访问（已验证 `run.sh` 返回 200）；脚本内的 clone 地址是 `https://github.com/Aqvdrt/N3Agent.git`，不再指向 CowAgent。
- 若服务器/国内网络访问不了 `raw.githubusercontent.com`：把 `run.sh` / `scripts/run.ps1` 上传到自己的 CDN 或静态站点（如 `https://你的域名/n3agent/run.sh`），把一行命令里的 URL 替换即可。若要完全离线/内网分发，也可把仓库地址改成自己的 Git 服务。
- Windows 下 `scripts/run.ps1` 的 ripgrep 安装优先从 GitHub 官方 release 下载，失败时回退到旧 CDN 镜像（仅二进制兜底，不影响主流程）。
- `n3-agent check-update` 检查是否有更新（优先 GitHub Release，无新 Release 时比较当前 HEAD 与 `master` 最新提交），`n3-agent update` 拉取代码、重装依赖/CLI 并重启；Web 控制台版本行的「检查更新」走同一套逻辑。仓库固定为 `Aqvdrt/N3Agent`，不会拉取 CowAgent。
- `n3-agent update` 在 Ubuntu/Debian 系统 Python（PEP 668 `externally-managed-environment`）下会自动带 `--break-system-packages` 重试；依赖或 CLI 重装失败会报错并以非零退出，不再忽略继续启动。

### 私有仓库说明

- **一行 `curl/raw.githubusercontent` 安装**要求仓库公开（私有仓库的 raw 链接匿名访问会 404），且脚本中的 clone 地址是 HTTPS 公开地址。私有仓库有三种做法：
  1. 改为公开仓库（最省事，一行安装与版本检查都可用）；
  2. 保持私有：把 `run.sh` / `scripts/run.ps1` 托管到自己的静态站点或服务器，并把脚本里的 clone 地址改成带凭据的 HTTPS 或 SSH 地址；
  3. 不用远程脚本：服务器上先 `git clone`（SSH key / PAT）再在项目目录跑 `bash run.sh`（脚本会跳过 clone、直接装依赖配置启动）。
- **自动更新**：`n3-agent update` / 控制台更新本质是 `git pull`，私有仓库只要本地 remote 配好 SSH key、deploy key 或 PAT 即可正常工作，不要求仓库公开；但版本检查请求 `api.github.com/repos/Aqvdrt/N3Agent/releases` 在私有仓库下需要环境变量 `GITHUB_TOKEN`（或 `GH_TOKEN`）才不会被拒（代码已支持该请求头），否则仅更新检查失败、手动 `git pull` 不受影响。桌面端自动更新保持关闭，与仓库可见性无关。

---

### 常见坑：服务器上仍显示旧 CowAgent / 路径 `/root/CowAgent`

原因：旧 CowAgent 与 N3Agent 都提供顶层 `cli` 包，若旧 `cowagent` 以 editable 方式残留，Python 可能优先导入旧包，导致 `n3-agent` 实际运行旧代码；同时旧服务可能仍占用端口。

```bash
cow stop 2>/dev/null || true
python3 -m pip uninstall -y cowagent n3agent
cd ~/N3Agent            # 或你的安装目录
python3 -m pip install -e .
hash -r
which -a n3-agent cow   # 只剩新的 n3-agent
cd /tmp && python3 -c "import cli; print(cli.__file__)"   # 应指向 ~/N3Agent/cli/__init__.py
n3-agent status
n3-agent start
```

`run.sh` 现已自动检测并卸载旧 `cowagent` 包、校验 `cli` 导入路径；若脚本报导入路径不符会中止并提示手动清理。

---

## 九、自动更新机制

### 1. 上游机制（已关闭）

- 原实现位于 `desktop/src/main/updater.ts`，使用 `electron-updater` 的 generic provider：
  - 双源：`https://cowagent.ai`（R2）和 `https://cowagent.cn`（CN 镜像），中文界面优先 CN 镜像，失败换源重试一次。
  - 读取 feed 的 `latest*.yml` 比较版本，用户确认后下载安装；日志写入 `userData/logs/updater.log`。
  - 支持 `resources/app-config.json` 的 `updateFeedUrl` 覆盖源地址，以及额外的 query 参数。
- **N3Agent 现状**：已彻底关闭上游更新，避免被更新回 CowAgent：
  - `desktop/package.json` 已删除 `publish` 块（打包不再生成指向上游的 `app-update.yml`）。
  - `updater.ts`：`FEED_HOSTS = []`；未配置 `updateFeedUrl` 时 `initUpdater` 直接返回、`checkForUpdates` 返回 `not-available`、`applyFeedUrl` 仅记录日志；已移除未使用的 `isLegacyWindows()` 与 `os` 导入。

### 2. 未来启用自有更新源

在打包资源 `resources/app-config.json` 中写：

```json
{
  "updateFeedUrl": "https://<自有域名>/update/"
}
```

随后按 electron-builder 产物结构把 `latest*.yml` 与对应安装包上传到该地址即可，**无需改代码**。多镜像可在 `updater.ts` 的 `FEED_HOSTS` 扩展。

---

## 十、常见问题排查

| 现象 | 原因 | 处理 |
|---|---|---|
| `ImportError: No module named 'web'` / 缺 `requests` | 用了系统 `python3`（3.15）而非项目 `.venv` | 用 `.venv/bin/python app.py`；重建 `.venv` 并 `pip install -r requirements.txt` |
| 桌面端 `pnpm run build` 报找不到 `tsc`/`vite` | 未安装 `desktop/node_modules` | 在 `desktop/` 下 `pnpm install` |
| 桌面打包后签名报错 | 本机无 Developer ID 证书 | `CSC_IDENTITY_AUTO_DISCOVERY=false pnpm run dist:mac` |
| 迁移重建索引时出现 `database disk image is malformed` | 旧版 `CowAgent.app` 未退出，迁移期间仍在写 `index.db` | 退出旧 App 后重开；`index.db` 完整性已核对 ok |
| 端口冲突 | Web 控制台占 9899、桌面端占 9876 | 关闭占用进程，或让桌面端自动回退端口；不要同时跑源码 `app.py` 与桌面 dev |
| 改协议标识后旧设备/网页掉登录 | 旧 token 前缀 `cowd.`、cookie `cow_auth_token`、localStorage 键失效 | 重新配对/登录一次 |
| 测试断言旧品牌文案失败 | 测试仍期望 `CowAgent failed...` | 更新测试期望为 `N3Agent ...`（本轮已修复 2 处） |
| 数据写到了 `~/.cow` | 使用了旧版代码或旧 App | 用本项目代码并确认数据目录为 `~/.n3-agent`；旧目录仅留给旧 App |
| `n3-agent: command not found` | 未执行 editable 安装或 `~/.local/bin` 不在 PATH | 按「三、环境准备」执行 `pip install -e . --no-deps` 并建软链；`hash -r` |
| 服务器 `n3-agent status` 仍显示 CowAgent / `/root/CowAgent` | 旧 `cowagent` 包、残留 `cli` 目录或旧进程/旧端口占用 | 重新运行最新 `run.sh`（会自动 stop 旧服务、卸载 `cowagent`/`n3agent`、清理 site-packages 残留 `.pth`/`cli` 并校验导入路径）；或手动按「常见坑」清理 |
| `JSONDecodeError` 导致启动失败 | `~/.n3-agent/config.json` 语法错误（如缺逗号） | 新版启动前严格校验并打印出错行/列；修复该行后再 `n3-agent start`（不会自动改写配置） |
| 数据同步提示“访问令牌无效/没有仓库权限” | 实例目录按项目真实路径哈希生成，迁移或改路径后旧设备目录里的 `assets_sync.json` 不会被当前实例读取 | 到**服务器** `http://<IP>:9899` 的「配置管理 → 数据同步」重新填仓库和令牌；或把有效 `assets_sync.json` 复制到 `~/.n3-agent/device/<当前实例目录>/`，`chmod 600` 后重启 |
| `/api/assets/status` 500、日志 `unpack requires a buffer of 4 bytes` | `~/n3-agent/system/assets/repo.git` 复制时损坏（打包时未停服务） | `n3-agent stop && rm -rf ~/n3-agent/system/assets/repo.git && n3-agent start`，会自动重建仓库 |
| Web 控制台图标仍是旧的 | 浏览器强缓存 favicon/图片 | 服务器确认 `channel/web/static/favicon.ico`、`logo.png` 为新版后，硬刷新 `Cmd+Shift+R` / 无痕窗口；反代/CDN 时清缓存 |
| 桌面后端构建报 `Target module "wheel" already imported as ExcludedModule` | PyInstaller 新版 setuptools hook 与 spec 中 `excludes` 的 `wheel` 冲突 | 已从 `desktop/build/n3agent-backend.spec` 移除 `'wheel'`；确认 `.gitignore` 白名单是 `!desktop/build/n3agent-backend.spec` 且文件已提交 |
| 桌面 Vite 报 `Could not resolve "./N3AgentSignIn"` | 改名误改组件引用，实际文件是 `CowAgentSignIn.tsx` | 引用统一为 `CowAgentSignIn`（已修复）；执行 `cd desktop && pnpm run build` 验证 |
| Android 构建找不到 Python 3.13 / SDK / NDK | 未安装 Chaquopy 需要的 Python 3.13 或 Android SDK 组件 | 按「六、3」安装 JDK17、API36、Build-Tools 36.0.0、NDK 27.1.12297006、Python 3.13，必要时加 `-Pn3agentPython=...` |
| `n3-agent update` 在 Ubuntu 报 `externally-managed-environment` | 系统 Python 的 PEP 668 限制 | 已在新版 update 中自动重试 `--break-system-packages`；拉取修复后重新执行 |
| `electron-builder` 报 `Cannot read properties of null (reading 'channel')` / 尝试发布 | 删除 `publish` 配置后 electron-builder 仍尝试生成更新信息 | `desktop/package.json` 保留 `"publish": []`，脚本使用 `--publish never`（已修复） |

---

## 十一、开发与提交约定（摘要）

- 每次开发任务完成后增量更新 [ai-coding-journal.md](./ai-coding-journal.md) 与 [progress.md](./progress.md)，用户确认前标 `[待确认]`。
- 只改必要模块；新增配置/参数同步更新类型定义；注释用简体中文；枚举/常量用 `UPPER_SNAKE_CASE` + `as const`。
- 不硬编码用户特定信息（偏好、称呼等），从配置/记忆系统读取。
- 依赖默认只用 Node 内置 / 项目已有依赖，新增依赖需用户同意。
- 迁移与阶段规划以 [progress.md](./progress.md) 和 [../v0.1/cowagent-migration.md](../v0.1/cowagent-migration.md) 为准。
