# 微信渠道接入技术笔记

> 记录如何把 AI 助理接入微信,让用户在微信里直接与 AI 对话。
> 包含方案选型、协议细节、实现架构、流程说明、排坑记录。

---

## 1. 概述

通过微信官方 iLink 协议接入,实现「扫码登录 → 长轮询收消息 → 调用项目 ThinkingPipeline 生成回复 → 发回微信」的完整闭环。

> **核心模型(2026-08-03 实测验证)**:微信 ClawBot 本质是「每个微信账号一条专属消息信道」——每个微信账号扫码确认后,微信服务器为其创建一个虚拟机器人(bot),并把该机器人绑定到这个微信账号上;后端拿 bot_token 主动长轮询微信服务器,收发该账号的消息。**机器人不是助理本身,也不是用户身份,而是两者之间的"信道"。** 详细验证见[第 13 节](#13-核心工作模型2026-08-03-实测验证)。

- **接入路径**:直接 iLink HTTP 协议(非 OpenClaw 插件)
- **二维码 = 一次性"绑定确认票据"**:一个码只能被一个微信账号确认成功一次,确认后作废(详见 [13.2](#132-二维码一次性绑定确认票据))
- **机器人 = 专属消息信道**:一个微信账号同一时刻只能有一个有效机器人;重复扫码 = 新机器人顶替旧机器人,旧机器人在微信服务器侧立即失效(详见 [13.3](#133-机器人专属消息信道不是助理不是用户))
- **多用户连接**:每个想用微信对话的账号各自扫码(各自产生独立 bot 信道),各自 `/bind` 绑定到各自系统账号,并非共享一个 bot(详见 [13.4](#134-多用户连接方式各自扫码各自信道))
- **连接方式**:后端用 bot_token 认证,主动长轮询微信服务器(hold 35s),微信服务器不主动推送(详见 [13.5](#135-连接建立方式后端主动轮询不是微信推送))
- **身份映射**:微信 `user_id` ↔ 系统 `ai_user_id`(邮箱注册生成)
- **对话连续性**:同一微信用户的所有消息复用一个 Conversation
- **凭证持久化**:扫码登录的 token 存 SQLite,重启免重扫

---

## 2. 接入方案选型

评估了两种路径,最终选择 **B(直接 iLink 协议)**:

| 路径 | 描述 | 取舍 |
|------|------|------|
| A. OpenClaw 插件 | 安装 `@tencent-weixin/openclaw-weixin` npm 包,走插件框架 | 引入额外运行时依赖,与现有 Express 架构耦合度低但学习成本高 |
| **B. 直接 iLink 协议** ✅ | 直接调用微信 iLink HTTP 接口 | **零额外依赖,完全融入现有 Express + TypeScript 架构,可控性强** |

选 B 的理由:项目 AGENTS.md 约定「默认仅使用 Node 内置模块,新增依赖需取得用户同意」。iLink 协议本质是 HTTP POST,用 Node 内置 `fetch` 即可实现。

---

## 3. 参考资源

| 资源 | 链接 | 实际帮助 |
|------|------|----------|
| 微信官方 npm 包 | https://www.npmjs.com/package/@tencent-weixin/openclaw-weixin | **帮助极大**。提供了 iLink 协议的官方定义:5 个核心接口、请求头格式(`AuthorizationType: ilink_bot_token`、`X-WECHAT-UIN`)、`WeixinMessage` 数据结构、二维码登录状态机(`wait/scaned/confirmed/expired`)。我们的 [WechatClient.ts](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/wechat/WechatClient.ts) 直接基于此实现 |
| 腾讯云开发者文章 | https://cloud.tencent.com/developer/article/2651968 | **提供接入思路参考**。帮助理解整体接入路径和第三方实战经验,但具体实现代码参考的是下方开源项目 |
| 开源参考实现 | https://github.com/co-pine/wx-robot-ilink | **实现细节参考**。`randomWechatUin`(Base64 编码 uint32)、长轮询游标 `get_updates_buf` 增量同步、`errcode=-14` session 失效处理等关键细节来自此项目 |
| Lucent 博客:iLink 协议完整逆向解析 | https://lucent.blog/?p=6SuUzFk5 | **协议底层原理权威参考(2026-08-03 补充)**。确认:每次扫码登录创建新账号条目、腾讯定位"纯管道"不存内容、`get_updates_buf` 游标机制、`context_token` 作用、媒体 AES-128-ECB 加密、10 条消息配额、《微信ClawBot功能使用条款》边界 |
| 腾讯云文章:ClawBot 协议原理 | https://cloud.tencent.com/developer/article/2646635 | **核心字段语义权威解释(2026-08-03 补充)**。确认:`ilink_bot_id` = 虚拟 AI 机器人身份(每次重新扫码都变);`ilink_user_id` = 微信账号标识(类似 openid,同一微信号不变);24h 内最多回复 10 条消息 |
| CSDN:龙虾接入微信原理与常见问题 | https://blog.csdn.net/xieyan0811/article/details/159798470 | **限制确认(2026-08-03 补充)**。确认"一个微信账号只能接一个机器人";手机端入口为「设置 → 插件 → 微信 ClawBot」 |

---

## 4. 技术架构

### 模块划分(遵循项目后端规范:Core/Repository/Adapter/Service)

```
backend/src/
├── wechat/                          # 微信渠道核心
│   ├── WechatClient.ts              # iLink HTTP 客户端(getUpdates + sendTextMessage)
│   ├── WechatAuthService.ts         # 扫码登录流程(状态机)
│   ├── WechatBot.ts                 # 消息处理主循环(长轮询 + 路由 + 回复)
│   ├── WechatChannel.ts             # 多 Bot 编排器(管理多个扫码登录的微信号)
│   └── index.ts                     # 统一导出
├── api/routes/wechat.ts             # 管理 API 路由(扫码触发/凭证/绑定管理)
├── repository/WechatRepository.ts   # 仓储接口(WechatBindingRepository + WechatCredentialsRepository)
├── adapter/sqlite/
│   ├── SQLiteWechatRepository.ts    # SQLite 实现
│   └── schema.sql                   # 表结构(wechat_bindings + wechat_credentials)
└── types/index.ts                   # 类型定义(WeixinMessage/WechatCredentials 等)
```

### 依赖关系

```
WechatChannel
  ├── WechatAuthService (扫码登录)
  │     └── WechatCredentialsRepository (凭证持久化)
  └── WechatBot[] (每个 active 凭证一个实例)
        ├── WechatClient (iLink HTTP 调用)
        ├── ThinkingPipeline (复用 web 端对话链路)
        ├── WechatBindingRepository (查/建绑定关系)
        └── WechatCredentialsRepository (session 失效时标记 expired)
```

---

## 5. iLink 协议核心

### 5.1 网关地址

- **扫码前固定**:`https://ilinkai.weixin.qq.com`
- **扫码确认后**:返回 `baseurl` 字段,后续 iLink API 用此地址(通常仍是同一域名,但每个 bot 可能不同)

### 5.2 通用请求头(每个请求都带)

| Header | 值 | 说明 |
|--------|-----|------|
| `Content-Type` | `application/json` | 标准 JSON |
| `AuthorizationType` | `ilink_bot_token` | 固定值,标识认证方式 |
| `Authorization` | `Bearer <bot_token>` | 扫码后获取的 token |
| `X-WECHAT-UIN` | `Base64(随机 uint32 字符串)` | 见下方实现细节 |
| `User-Agent` | 可选,`bot_agent` 字段 | 日志归因用,不影响路由 |

**`X-WECHAT-UIN` 生成细节**(参考 co-pine/wx-robot-ilink):
```typescript
const uint32 = crypto.randomBytes(4).readUInt32BE(0);
return Buffer.from(String(uint32), 'utf-8').toString('base64');
```
注意:协议要求先把 uint32 转字符串再 Base64,而非直接 Base64 字节。

### 5.3 核心接口(本项目实现了前 2 个,其余按需扩展)

| 接口 | 方法 | 用途 | 本项目状态 |
|------|------|------|-----------|
| `/ilink/bot/get_bot_qrcode` | GET | 获取登录二维码 | ✅ 在 [WechatAuthService](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/wechat/WechatAuthService.ts) 实现 |
| `/ilink/bot/get_qrcode_status` | GET | 轮询二维码扫码状态 | ✅ 同上 |
| `/ilink/bot/getupdates` | POST | 长轮询拉取新消息 | ✅ 在 [WechatClient](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/wechat/WechatClient.ts) 实现 |
| `/ilink/bot/sendmessage` | POST | 发送消息 | ✅ 同上 |
| `/ilink/bot/getuploadurl` | POST | 获取媒体上传地址 | ❌ 暂未实现(图片/语音输入留待后续) |

### 5.4 消息结构 `WeixinMessage`

定义在 [types/index.ts](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/types/index.ts):

```typescript
interface WeixinMessage {
  seq?: number;
  message_id?: number;
  client_id?: string;        // 发送时的幂等 ID
  from_user_id?: string;
  to_user_id?: string;
  create_time_ms?: number;
  session_id?: string;
  message_type?: number;     // 1=USER, 2=BOT
  message_state?: number;    // 0=NEW, 1=GENERATING, 2=FINISH
  item_list?: WeixinMessageItem[];
  context_token?: string;    // 会话上下文 token,回复时必须回传
}
```

### 5.5 二维码登录状态机

```
get_bot_qrcode
      │
      ▼
   ┌──────┐  超时    ┌────────┐  刷新次数<3  ┌──────────┐
   │ wait  │ ──────► │ expired │ ──────────► │ 重新取码  │ ──► wait
   └───┬──┘          └────────┘              └──────────┘
       │ 扫码                                  刷新≥3 → 抛错
       ▼
   ┌────────┐  手机确认   ┌───────────┐
   │ scaned │ ─────────► │ confirmed │ → 保存凭证到 SQLite
   └────────┘            └───────────┘
```

> **一次性确认制(2026-08-03 实测验证)**:二维码对应的是"一次绑定确认",不是项目本身,也不是某个用户。
> - **确认前**:多个微信账号都可以扫码(都停在 `scaned` 待确认状态),但只有**第一个确认的账号**会获得 bot
> - **确认后**:二维码立即作废,其他账号再扫显示"已过期",不会产生任何 bot
> - 每次扫码确认 = 创建一个**新的** bot 并绑定到"扫码确认的微信账号"上;同一微信账号重复扫码 = 新 bot **顶替**旧 bot(旧 bot 在微信服务器侧立即失效,见 13.3)

---

## 6. 数据库设计

两张表,定义在 [schema.sql](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/adapter/sqlite/schema.sql):

### 6.1 `wechat_bindings`(微信用户与系统用户绑定关系)

| 字段 | 类型 | 说明 |
|------|------|------|
| `id` | TEXT PK | UUID |
| `wechat_user_id` | TEXT UNIQUE | 微信侧 user_id,唯一约束 |
| `ai_user_id` | TEXT FK → users.id | 系统用户 ID |
| `wechat_account_id` | TEXT | 扫码登录的机器人 bot_id(区分多机器人) |
| `conversation_id` | TEXT | 持久化会话 ID,实现连续对话 |
| `nickname` | TEXT | 可选昵称 |
| `created_at` / `updated_at` | TEXT | 时间戳 |

### 6.2 `wechat_credentials`(扫码登录凭证)

| 字段 | 类型 | 说明 |
|------|------|------|
| `id` | TEXT PK | UUID |
| `ilink_bot_id` | TEXT UNIQUE | 机器人账号唯一 ID |
| `ilink_user_id` | TEXT | 机器人所属用户 ID |
| `bot_token` | TEXT | Bearer token(敏感) |
| `base_url` | TEXT | iLink API 地址 |
| `bot_agent` | TEXT | 可选 User-Agent |
| `status` | TEXT | `active` / `disabled` / `expired` |
| `logged_in_at` | TEXT | 登录时间 |

### 6.3 安全提示

- `bot_token` 当前**明文存储**。如需加密,配置 `ENCRYPTION_KEY` 环境变量后,走 [crypto.ts](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/utils/crypto.ts) 的 `encrypt`/`decrypt`(`aes-256-gcm`)。
- `/wechat/credentials` API 返回时 token 已脱敏(前 4 + `***` + 后 4)。

---

## 7. 扫码登录流程

实现在 [WechatAuthService](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/wechat/WechatAuthService.ts):

1. **检查已保存的 active 凭证** → 有则直接复用,跳过扫码(支持重启免重扫)
2. **调用 `get_bot_qrcode`** 获取二维码内容(`qrcode_img_content` 通常是 URL)
3. **通过回调通知上层展示二维码**(不引入 `qrcode-terminal` 依赖,上层决定渲染方式)
4. **轮询 `get_qrcode_status`**(1s 间隔,35s 单次超时)
   - `wait` → 继续轮询
   - `scaned` → 日志提示等待手机确认
   - `expired` → 刷新二维码(最多 3 次)
   - `confirmed` → 提取 `bot_token` / `ilink_bot_id` / `baseurl` 保存到 SQLite
5. **总超时 8 分钟**,防止无限轮询

管理 API 流程:
- `POST /wechat/login` → 异步触发扫码(立即返回 202)
  - 查询参数 `force=true` 时强制重新扫码,跳过 active 凭证复用检查
  - 场景:已有机器人在线但需要登录额外账号,或显式刷新凭证
- `GET /wechat/login/status` → 前端轮询此端点拿二维码内容,用任意二维码库渲染

> **多用户连接说明(2026-08-03 修正,原描述有误)**:~~"单个机器人在线后,多个微信用户均可向其发送 /bind 绑定到各自的系统账号,无需为每个新用户重新扫码登录机器人"~~ —— **此说法已被实测推翻**。
>
> **正确模型**:每个想用微信对话的微信账号都需要**各自扫一次码**(每次确认创建一个新 bot,绑定到该账号),然后在网页生成绑定码并各自发 `/bind <绑定码>` 绑定到各自的系统账号。一个 bot 只服务绑定它的那个微信账号;其他账号无法向别人的 bot 发消息(它们有自己的 ClawBot 聊天框)。详见 [13.4](#134-多用户连接方式各自扫码各自信道)。
>
> **那 `force=true` 什么时候用?** 场景有二:(1) 需要为**另一个新微信账号**扫码时(当前机器人已在线,复用检查会跳过扫码,必须 force 强制重新生成);(2) 同一账号显式刷新凭证(注意:同账号重复扫码会**顶替**旧 bot,旧 bot 立即失效,见 [13.7](#137-重复扫码的顶替机制实测数据))。

---

## 8. 消息处理流程

实现在 [WechatBot](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/wechat/WechatBot.ts):

```
while (running):
  1. getUpdates(get_updates_buf)  # 长轮询,服务端 hold 35s
  2. ret != 0?
       - errcode=-14 → 标记凭证 expired + stop
       - 其他错误 → 重试(连续 5 次后退避 30s)
  3. 更新游标 get_updates_buf(增量同步)
  4. 遍历 msgs:
       - 过滤非 USER 消息(message_type=1 才处理)
       - 缓存 context_token(回复时回传)
       - 提取文本(extractTextFromMessage)
       - 指令路由(/开头 → handleCommand,不进对话历史)
       - 查绑定关系(未绑定则提示去网页生成绑定码后发 /bind <绑定码>)
       - 找/建 Conversation(同一微信 user_id 永久复用一个会话)
       - addMessage 持久化用户消息
       - pipeline.process() 走与 web 端相同的对话链路
       - addMessage 持久化 AI 回复
       - sendTextMessage 回复
```

### 重试策略

- 连续失败 < 5 次:等 2s 重试
- 连续失败 ≥ 5 次:退避 30s(避免被限流)
- `errcode=-14`(session 失效):标记凭证 expired 并停止 Bot

> **⚠️ 已知问题(W-1,2026-08-03 发现,待修复)**:`errcode=-14` 的失效检测**实际上永远不会触发**。[WechatBot.ts](../../backend/src/wechat/WechatBot.ts) 主循环把 `errcode === -14` 检查放在 `resp.ret !== undefined && resp.ret !== 0` 外层条件之内,但微信服务器对 session 失效返回的是 `{"errcode":-14,"errmsg":"session timeout"}`(**没有 ret 字段**),外层条件为 false,错误分支整体被跳过。结果是:被顶替/失效的 bot 进程继续空转轮询,凭证在 DB 中一直保持 active,越积越多。修复方向见 [13.9](#139-已知问题已发现待修复)。

### context_token 机制

- 微信每条 USER 消息都带 `context_token`
- Bot 缓存到内存 `Map<from_user_id, context_token>`
- 回复时必须回传,微信用它标识会话上下文
- 重启后从下一条消息重新填充(无需持久化)

---

## 9. 管理 API

挂在 `/wechat` 路由,实现在 [wechat.ts](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/api/routes/wechat.ts):

| 端点 | 方法 | 用途 |
|------|------|------|
| `/wechat/status` | GET | 渠道总览(在线 Bot 数 / 登录状态) |
| `/wechat/login` | POST | 触发扫码登录(异步 202) |
| `/wechat/login/status` | GET | 查询扫码进度和二维码内容 |
| `/wechat/bots` | GET | 列出运行中的 Bot |
| `/wechat/credentials` | GET | 列出所有凭证(token 脱敏) |
| `/wechat/credentials/:id` | DELETE | 删除凭证(需重扫) |
| `/wechat/bindings` | GET | 列出所有绑定关系 |
| `/wechat/bindings/:wechatUserId` | DELETE | 解绑指定微信用户 |

绑定码相关端点挂在 `/users` 路由(需 JWT 登录,与个人中心一致):

| 端点 | 方法 | 用途 |
|------|------|------|
| `/users/me/wechat/bind-code` | POST | 生成一次性绑定码(8 位、10 分钟有效、一次性) |

**开关**:通过环境变量 `WECHAT_ENABLED=true` 启用,默认关闭。
**安全提示**:这些端点涉及扫码登录和凭证管理,生产部署应通过 `API_TOKEN` 或反代鉴权保护。

---

## 10. 微信端指令

用户在微信里给机器人发文本指令(以 `/` 开头),不进对话历史:

| 指令 | 作用 |
|------|------|
| `/bind <绑定码>` | 核销网页端生成的一次性绑定码,绑定微信 user_id 到其预关联的系统用户 |
| `/unbind` | 解绑当前微信 user_id |
| `/clear` | 重置对话上下文(创建新会话,旧会话保留) |
| `/help` | 显示帮助 |

绑定流程(E1-11 安全加固后):
1. 用户在网页注册/登录后,进入「个人中心 → 账号绑定」点「生成绑定码」
2. 后端生成 8 位随机绑定码,与当前用户预关联,10 分钟内有效、仅可使用一次
3. 用户在微信里发 `/bind <绑定码>`
4. Bot 核销绑定码(立即作废)后 upsert 绑定关系

> **✅ 安全缺陷 W-4 已修复(E1-11,2026-11-25)**:原 `/bind <ai_user_id>` 只校验 ai_user_id 是否存在、不校验发消息者身份,任何微信账号知悉他人固定 UUID 即可冒名绑定,以受害者身份读取记忆/知识并写入污染数据。
>
> 修复方式(方案 A):绑定凭据从"固定公开的 ai_user_id"改为"网页端生成的一次性绑定码"——随机/短期(10 分钟)/一次性/与生成者预关联,且 `/bind` 不再接受 ai_user_id。生成接口为 JWT 保护的 `POST /users/me/wechat/bind-code`,核销在 [WechatBot.ts handleCommand](../../backend/src/wechat/WechatBot.ts) 中完成。详见 [progress.md E1-11](../implementation/v0.1/progress.md)。

---

## 11. 排坑记录

### 11.1 TUN 代理切断长轮询(已解决)

**现象**:扫码登录成功(GET 短请求),但 `getUpdates` 长轮询(POST hold 35s)1 分钟后 `fetch failed`。

**诊断**:
- DNS 解析 `ilinkai.weixin.qq.com` → `198.18.0.12`(fake-ip,TUN 模式特征地址段 `198.18.0.0/15`)
- 系统在跑 Clash TUN 模式,直接在网络层劫持 DNS
- TUN 对长连接有超时切断

**根因**:TUN 模式对长轮询连接不稳定。

**解决方案**:在 Clash Verge 全局扩展覆写配置(merge)中加直连规则:
```yaml
prepend-rules:
  - DOMAIN,ilinkai.weixin.qq.com,DIRECT
  - DOMAIN-SUFFIX,liteapp.weixin.qq.com,DIRECT
```

**验证**:配置后 DNS 恢复真实 IP(腾讯云 `43.163.x.x`),长轮询稳定运行 70s+ 无 `fetch failed`。

**Clash Verge 配置正确路径**:左侧【订阅】→ 全局扩展覆写配置(merge)→ 右键 → 编辑 → 保存。

### 11.2 WeixinMessage 类型缺失 client_id(已解决)

`tsc --noEmit` 报错:`'client_id' does not exist in type 'WeixinMessage'`。

原因:`sendTextMessage` 构造消息体时用了 `client_id` 字段(幂等 ID),但 `WeixinMessage` 接口没定义。修复:在 [types/index.ts](file:///c:/Users/Admin/.trae-cn/worktrees/n3-ai-assistant/feat-integrate-wechat-ai-assistant-YKAWbf/backend/src/types/index.ts) 补充 `client_id?: string` 字段。

---

## 12. 后续优化方向(未实现)

- [ ] 媒体输入:`getuploadurl` 接口,支持图片/语音/视频
- [ ] 流式回复:`message_state=GENERATING` 多次发送,模拟打字效果(⚠️ 受 24h 10 条配额限制,每条气泡占 1 条配额,见 [13.8](#138-协议限制设计时必须考虑))
- [ ] 打字指示器:`sendTyping` 接口(需先 `getconfig` 拿 ticket,每 5-8s 重发)
- [ ] token 加密:配置 `ENCRYPTION_KEY` 走 `aes-256-gcm`
- [ ] 管理 API 鉴权:目前依赖 `API_TOKEN` 全局开关,可加细粒度管理员鉴权
- [ ] 多 Bot 负载均衡:当前每个 active 凭证独立 Bot,未来可加消息队列削峰
- [ ] 死凭证自动清理:修复 W-1(-14 检测)后,重复扫码产生的旧凭证应自动标记 expired,见 [13.9](#139-已知问题已发现待修复)

---

## 13. 核心工作模型（2026-08-03 实测验证）

> 本节内容全部来自 2026-08-03 对真实运行环境的现场验证（多账号扫码实验、重复扫码顶替实验、bot 存活探测）+ 官方/第三方协议文档交叉比对。
>
> **术语约定（全文统一）**：
> - **微信账号**：微信侧的用户身份,即 `wechat_user_id`(形如 `o9cq80x...@im.wechat`),是消息收发的最小单位
> - **机器人(bot)**：iLink 侧虚拟机器人身份,即 `ilink_bot_id`(形如 `3ef6e294de02@im.bot`),是后端与微信之间的消息信道
> - **凭证**：`wechat_credentials` 表中的一条记录 = 一次扫码登录的结果(含 bot_token)
> - **绑定**：`wechat_bindings` 表中的关系 = 微信账号(wechat_user_id) ↔ 系统用户(ai_user_id)

### 13.1 一句话模型

**微信 ClawBot 本质是「每个微信账号一条专属消息信道」**:每个微信账号扫码确认后,微信服务器为其创建一个虚拟机器人(bot),并把该机器人绑定到这个微信账号上;后端拿 bot_token 主动长轮询微信服务器,收发该账号的消息。**机器人不是助理本身,也不是用户身份,而是两者之间的"信道"。**

```
微信账号 (wechat_user_id)
   │ 拥有专属的"微信ClawBot"聊天框
   │ 聊天框底层 = 一条 bot 信道 (ilink_bot_id + bot_token)
   │
   ├─ 首次扫码确认 → 创建信道A,聊天框绑定A
   ├─ 再次扫码确认 → 创建信道B,聊天框改绑B,信道A 被微信服务器作废(session timeout)
   │
   ▼
后端:用有效信道 getUpdates 收该账号消息 → 按 from_user_id 查绑定 → 路由到 ai_user_id → AI 回复
```

### 13.2 二维码:一次性"绑定确认票据"

**二维码对应的是"一次绑定确认",不是项目本身,也不是某个用户。**

- 生成方式:`GET /ilink/bot/get_bot_qrcode?bot_type=3`,每个请求返回唯一的 `qrcode` 字符串 + 图片 URL
- 扫码 = 打开确认页;**确认** = 微信服务器创建一个新 bot 并绑定到"扫码确认的微信账号"上
- **一个二维码只能被一个微信账号确认成功一次**:确认后二维码即作废,其他账号再扫显示"已过期"

**正例**:账号 A 扫二维码 → 确认 → 系统创建一个 bot(绑定到 A),二维码作废。
**反例(易误解)**:不要认为二维码可以同时给多个用户扫出多个 bot。实测:第一个账号确认后,第二个账号扫同一个码提示"二维码已过期",不会产生任何 bot。
**边界情况**:在**无人确认前**,多个账号都可以扫码(都停在待确认状态),但只有**第一个确认的账号**会获得 bot,其余账号的扫码无效。

### 13.3 机器人:专属消息信道(不是助理,不是用户)

**一个微信账号同一时刻只能有一个有效机器人**;重复扫码 = 新机器人顶替旧机器人,旧机器人在微信服务器侧**立即失效**。

- 微信侧弹窗原文:"当前微信已连接一个OpenClaw,继续连接将解除原有的连接"
- 旧机器人失效表现:用旧 token 调 `getupdates` 返回 `{"errcode":-14,"errmsg":"session timeout"}`

**正例**:账号 A 08-01 扫码 → bot_1;08-02 再扫 → bot_2(bot_1 立即失效);08-03 再扫 → bot_3(bot_2 立即失效)。实测 4 次扫码产生 4 个 bot,只有最新的存活。
**反例(易误解)**:不要认为"一个账号可以有多个机器人同时在线",也不要在旧 bot 上继续做任何操作——它已被微信服务器作废,只是数据库里还标记 active(见 [13.9](#139-已知问题已发现待修复))。

### 13.4 多用户连接方式:各自扫码,各自信道

**想让 N 个不同微信账号连接到项目,需要 N 次扫码(每次产生一个新 bot),而不是共享一个 bot。**

流程:
1. 每个想用微信对话的账号,各自扫一次码(可复用前端"生成二维码"按钮,或 `force=true` 重新生成)
2. 各自确认 → 各自获得专属 bot 信道 + 自己的 ClawBot 聊天框
3. 各自在网页生成绑定码并发 `/bind <绑定码>` → 绑定到各自系统账号
4. 之后各自对话,会话和记忆完全隔离(路由按 from_user_id 查找绑定)

**正例**:账号 A 和账号 B 各扫一次 → 2 个 bot → 各自 /bind → 各自独立对话,互不干扰。
**反例(本项目早期文档的错误描述)**:~~"单个机器人在线后,多个微信用户均可向其发送 /bind"~~ —— 实测不成立。一个 bot 只服务绑定它的那个微信账号,其他账号无法向别人的 bot 发消息(它们有自己的 ClawBot 聊天框)。

### 13.5 连接建立方式:后端主动轮询,不是微信推送

**"连接"是后端用 bot_token 认证、主动长轮询微信服务器**(域名 `ilinkai.weixin.qq.com`),微信服务器**从不主动联系后端**(无需公网回调地址)。

- 收:`POST /ilink/bot/getupdates`(长轮询,服务器 hold 最长 35s,有新消息立即返回)
- 发:`POST /ilink/bot/sendmessage`(需带 to_user_id / context_token)
- 腾讯官方定位是"纯管道":只做信息收发中转,**不存储消息内容、不提供 AI 服务**

**正例**:后端 `while(running)` 循环里持续调用 getupdates,消息到达立即返回处理。
**反例(易误解)**:不要设想"微信服务器会把消息推送到我们的服务器"——不是 webhook 模式。

### 13.6 轮询机制与并发

- 每个机器人 = 一个 `while(running)` 长轮询循环
- **无消息时**:每 35s 一次请求(连接被服务器 hold 住,绝大部分时间静默挂起,不占 CPU)
- **有消息时**:服务器立即返回,处理完马上发起下一次(毫秒级间隙)
- **失败重试**:连续 <5 次等 2s,≥5 次退避 30s
- **N 个用户 = N 条并发长轮询连接**。每条连接大多数时间只占一个 socket + 少量内存。这是 Telegram Bot API 同款架构,Node.js 高并发空闲连接无压力
- **真正的瓶颈不是连接数,而是消息进来后的 LLM 调用**(每个用户独立计费)

### 13.7 重复扫码的顶替机制(实测数据)

2026-08-03 现场探测 5 个凭证的存活状态(用各自 bot_token 调 getupdates,5s 超时):

| bot | 归属微信账号 | 扫码时间 | 探测结果 |
|-----|------------|---------|---------|
| 60460ac75c78@im.bot | A | 08-01 | DEAD(`session timeout`)|
| a2ee07042c09@im.bot | A | 08-02 | DEAD(`session timeout`)|
| d886aa1612ae@im.bot | A | 08-03 15:24 | DEAD(`session timeout`)|
| 7272b6ac1020@im.bot | A | 08-03 16:00 | ALIVE(长轮询正常挂起)|
| 3ef6e294de02@im.bot | B | 08-02 | ALIVE(长轮询正常挂起)|

**结论**:同一微信账号(A)4 次扫码只保留最新 1 个有效 bot;不同账号(B)互不影响。**凭证管理的正确做法是:同一微信账号只保留最新的 active 凭证,旧的应删除/标记过期。**

### 13.8 协议限制(设计时必须考虑)

1. **24 小时 10 条消息配额**:用户发消息后 24h 内,机器人最多回复 10 条(含回复本身)。"流式回复"(拆成多个气泡)每条都占配额,谨慎使用
2. **context_token**:官方要求回复时回传(标识会话上下文);第三方实测不传也能送达,但建议按官方规范传
3. **"正在输入"**:需先 `getconfig` 拿 ticket,再 `sendtyping`(每 5-8 秒重发一次,否则自动消失)
4. **媒体收发**:图片/语音/视频走 CDN 预签名上传 + AES-128-ECB 加密(本项目未实现,`getuploadurl` 未接)
5. **腾讯可随时限速/终止服务**《微信ClawBot功能使用条款》7.2)——核心业务不能完全依赖
6. **一个微信账号只能连接一个机器人**:对应本项目"重复扫码 = 顶替旧 bot"(见 [13.3](#133-机器人专属消息信道不是助理不是用户))

### 13.9 已知问题(已发现)

| 编号 | 问题 | 影响 |
|------|------|------|
| W-1 | `errcode=-14` 失效检测永不触发([WechatBot.ts](../../backend/src/wechat/WechatBot.ts) 外层判断 `resp.ret !== undefined && resp.ret !== 0`,但微信对 session 失效只返回 `{"errcode":-14}` 无 ret 字段) | 死 bot 一直保持 active、进程空转、凭证越积越多 |
| W-2 | 重复扫码后旧凭证不自动清理 | 凭证表膨胀,僵尸进程多 |
| W-3 | 绑定表 `wechat_account_id` 不会随重复扫码更新(仍指向已失效的旧 bot) | 绑定记录信息失真(功能不受影响,路由按 from_user_id)|
| ~~W-4~~ | ~~`/bind <ai_user_id>` 无身份校验,知悉他人 ai_user_id 即可冒名绑定~~ | ✅ 已修复(E1-11):改为网页端生成的一次性绑定码核销,`/bind` 不再接受 ai_user_id,见第 10 节 |
