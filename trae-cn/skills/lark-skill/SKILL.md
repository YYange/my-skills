---
name: lark
description: 飞书（Lark/Feishu）全功能集成技能。通过 lark-cli 操作飞书日历、文档、即时通讯、任务、电子表格、多维表格、云空间、通讯录、邮箱、知识库等 12 大业务域。当用户需要创建文档、安排日程、发送消息、管理任务、操作表格、搜索联系人、收发邮件等飞书相关操作时使用此技能。
version: 1.0.0
author: Yu Yang
license: MIT
tags: [Lark, Feishu, Calendar, Document, IM, Task, Spreadsheet, Base, Email, Wiki, CLI]
dependencies: [@larksuite/cli>=1.0.3]
---

# 飞书（Lark/Feishu）全功能技能

通过 `lark-cli` 命令行工具操作飞书开放平台，覆盖 12 大业务域、200+ 命令。

## Quick Start

```bash
# 检查认证状态
lark-cli auth status

# 查看今日日程
lark-cli calendar +agenda

# 创建文档
lark-cli docs +create --title "标题" --markdown "# 内容"

# 发送消息
lark-cli im +messages-send --chat-id "oc_xxx" --text "Hello"
```

## 前置检查

每次使用前先验证认证状态：
```bash
lark-cli auth status
```
- `tokenStatus: "valid"` → 正常使用
- `tokenStatus` 非 valid → 执行 `lark-cli auth login --recommend` 重新授权

## 功能映射表

根据用户需求，选择对应业务域：

| 用户需求 | 业务域 | 快捷命令 |
|---------|--------|---------|
| 查看日程 / 安排会议 / 忙闲查询 | 📅 日历 | `lark-cli calendar` |
| 创建/编辑/搜索文档 | 📄 文档 | `lark-cli docs` |
| 发送/回复消息 / 群聊管理 | 💬 即时通讯 | `lark-cli im` |
| 创建/管理任务 | ✅ 任务 | `lark-cli task` |
| 操作电子表格 | 📈 电子表格 | `lark-cli sheets` |
| 操作多维表格 | 📊 多维表格 | `lark-cli base` |
| 上传/下载文件 / 导入导出 | 📁 云空间 | `lark-cli drive` |
| 搜索联系人 | 👤 通讯录 | `lark-cli contact` |
| 收发邮件 | 📧 邮箱 | `lark-cli mail` |
| 管理知识库 | 📚 知识库 | `lark-cli wiki` |

## 常用工作流

### 工作流 1：创建飞书文档

```
- [ ] 1. 确认文档标题和内容
- [ ] 2. 使用 lark-cli docs +create 创建
- [ ] 3. 验证创建结果
```

```bash
# 创建文档（支持飞书风味 Markdown）
lark-cli docs +create --title "周报" --markdown "# 本周进展\n- 完成了 X\n- 推进了 Y"

# 创建到指定文件夹
lark-cli docs +create --title "报告" --markdown "# 内容" --folder-token "fld_xxx"

# 创建到知识库
lark-cli docs +create --title "文档" --markdown "# 内容" --wiki-space "my_library"
```

### 工作流 2：安排日程

```
- [ ] 1. 确认时间、标题、参与者
- [ ] 2. dry-run 预览
- [ ] 3. 创建日程
```

```bash
# 预览
lark-cli calendar +create --summary "会议" --start "2026-04-05T14:00:00+08:00" --end "2026-04-05T15:00:00+08:00" --dry-run

# 创建
lark-cli calendar +create --summary "会议" --start "2026-04-05T14:00:00+08:00" --end "2026-04-05T15:00:00+08:00" --description "会议描述"

# 邀请参与者
lark-cli calendar +create --summary "团队会议" --start "2026-04-05T14:00:00+08:00" --end "2026-04-05T15:00:00+08:00" --attendee-ids "ou_xxx,ou_yyy"

# 查看今日日程
lark-cli calendar +agenda

# 查看指定日期日程
lark-cli calendar +agenda --start "2026-04-05" --end "2026-04-05"

# 查询忙闲
lark-cli calendar +freebusy --user-ids "ou_xxx" --start "2026-04-05T00:00:00+08:00" --end "2026-04-05T23:59:59+08:00"

# 智能推荐空闲时间
lark-cli calendar +suggestion --attendee-ids "ou_xxx,ou_yyy" --duration 60
```

### 工作流 3：发送消息

```
- [ ] 1. 确认目标（群聊/个人）和内容
- [ ] 2. 发送消息
```

```bash
# 发送文本消息到群聊
lark-cli im +messages-send --chat-id "oc_xxx" --text "消息内容"

# 发送 Markdown 消息
lark-cli im +messages-send --chat-id "oc_xxx" --markdown "**标题**\n内容"

# 发送卡片消息
lark-cli im +messages-send --chat-id "oc_xxx" --post '{"zh_cn":{"title":"标题","content":[[{"tag":"text","text":"内容"}]]}}'

# 搜索群聊
lark-cli im +chat-search --query "群名"

# 查看聊天记录
lark-cli im +chat-messages-list --chat-id "oc_xxx"
```

### 工作流 4：任务管理

```
- [ ] 1. 创建任务
- [ ] 2. 分配负责人和截止日期
- [ ] 3. 跟踪完成状态
```

```bash
# 创建任务
lark-cli task +create --summary "完成报告" --due "2026-04-10" --description "详细描述"

# 创建任务并分配
lark-cli task +create --summary "审核文档" --assignee "ou_xxx" --due "+3d"

# 查看我的任务
lark-cli task +get-my-tasks

# 完成任务
lark-cli task +complete --task-id "task_xxx"

# 重新打开任务
lark-cli task +reopen --task-id "task_xxx"
```

### 工作流 5：电子表格操作

```
- [ ] 1. 创建或打开表格
- [ ] 2. 读取/写入数据
- [ ] 3. 导出（如需要）
```

```bash
# 创建表格
lark-cli sheets +create --title "数据表" --headers '["姓名","分数"]' --data '[["张三",90],["李四",85]]'

# 读取表格
lark-cli sheets +read --url "https://xxx.feishu.cn/sheets/xxx" --range "A1:D10"

# 追加数据
lark-cli sheets +append --url "https://xxx.feishu.cn/sheets/xxx" --data '[["王五",88]]'

# 导出表格
lark-cli sheets +export --url "https://xxx.feishu.cn/sheets/xxx" -o output.xlsx
```

### 工作流 6：搜索文档

```bash
# 搜索文档、知识库、表格
lark-cli docs +search --query "关键词"

# 获取文档内容
lark-cli docs +fetch --doc "https://xxx.feishu.cn/docx/xxx"

# 更新文档（追加内容）
lark-cli docs +update --doc "https://xxx.feishu.cn/docx/xxx" --mode append --markdown "\n## 新增章节\n内容"
```

### 工作流 7：邮件管理

```bash
# 查看邮件列表
lark-cli mail +triage

# 搜索邮件
lark-cli mail +triage --query "关键词"

# 读取邮件
lark-cli mail +message --message-id "msg_xxx"

# 发送邮件（保存草稿）
lark-cli mail +send --to "user@example.com" --subject "主题" --body "正文"

# 发送邮件（直接发送）
lark-cli mail +send --to "user@example.com" --subject "主题" --body "正文" --confirm-send

# 回复邮件
lark-cli mail +reply --message-id "msg_xxx" --body "回复内容"
```

## 通用参数

所有命令均支持以下参数：

| 参数 | 说明 |
|------|------|
| `--dry-run` | 预览请求，不实际执行（写操作前务必使用） |
| `--format json\|pretty\|table\|csv` | 输出格式 |
| `--as user\|bot` | 以用户或机器人身份执行 |
| `--jq <expr>` | 用 jq 表达式过滤 JSON 输出 |
| `--page-all` | 自动翻页获取全部数据 |

## 常见问题

**认证过期**：执行 `lark-cli auth login --recommend` 重新授权。

**不知道 chat-id**：用 `lark-cli im +chat-search --query "群名"` 搜索。

**不知道 user-id**：用 `lark-cli contact +search-user --query "姓名"` 搜索。

**写操作不确定**：先加 `--dry-run` 预览，确认无误后去掉再执行。

## 详细参考

各业务域的完整命令参考：
- **日历详细命令**: [references/calendar.md](references/calendar.md)
- **文档详细命令**: [references/docs.md](references/docs.md)
- **即时通讯详细命令**: [references/im.md](references/im.md)
- **任务详细命令**: [references/task.md](references/task.md)
- **电子表格详细命令**: [references/sheets.md](references/sheets.md)
- **多维表格详细命令**: [references/base.md](references/base.md)
- **云空间详细命令**: [references/drive.md](references/drive.md)
- **通讯录详细命令**: [references/contact.md](references/contact.md)
- **邮箱详细命令**: [references/mail.md](references/mail.md)
- **知识库详细命令**: [references/wiki.md](references/wiki.md)

## 何时使用 vs 替代方案

**使用此技能**：用户明确提到飞书、Lark、日程、文档（飞书文档）、消息、任务等飞书相关操作。

**使用本地工具**：用户需要生成本地文件（docx/xlsx/pptx）且不需要同步到飞书时，使用对应的 docx/xlsx/pptx 技能。
