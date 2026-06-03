# 邮箱（Mail）详细参考

## 快捷命令

### +triage — 查看邮件列表
```bash
lark-cli mail +triage                          # 最近邮件
lark-cli mail +triage --query "关键词"          # 搜索邮件
lark-cli mail +triage --filter "from=zhangsan@example.com"  # 按发件人筛选
lark-cli mail +triage --format pretty
```

### +message — 读取单封邮件
```bash
lark-cli mail +message --message-id "msg_xxx"
```

### +messages — 批量读取邮件
```bash
lark-cli mail +messages --message-ids "msg_a,msg_b,msg_c"
```

### +thread — 查看邮件线程
```bash
lark-cli mail +thread --thread-id "thread_xxx"
```

### +send — 发送新邮件
```bash
# 保存为草稿（默认）
lark-cli mail +send --to "user@example.com" --subject "主题" --body "正文"

# 直接发送
lark-cli mail +send --to "user@example.com" --subject "主题" --body "正文" --confirm-send

# 带抄送
lark-cli mail +send --to "user@example.com" --cc "cc@example.com" --subject "主题" --body "正文"

# HTML 正文
lark-cli mail +send --to "user@example.com" --subject "主题" --html-body "<h1>标题</h1><p>正文</p>"
```

### +reply — 回复邮件
```bash
# 回复发件人
lark-cli mail +reply --message-id "msg_xxx" --body "回复内容"

# 回复全部
lark-cli mail +reply-all --message-id "msg_xxx" --body "回复内容"

# 直接发送回复
lark-cli mail +reply --message-id "msg_xxx" --body "回复内容" --confirm-send
```

### +forward — 转发邮件
```bash
lark-cli mail +forward --message-id "msg_xxx" --to "forward@example.com"
lark-cli mail +forward --message-id "msg_xxx" --to "forward@example.com" --confirm-send
```

### +draft-create — 创建草稿
```bash
lark-cli mail +draft-create --to "user@example.com" --subject "主题" --body "正文"
```

### +draft-edit — 编辑草稿
```bash
lark-cli mail +draft-edit --draft-id "draft_xxx" --body "修改后的正文"
```

### +watch — 监听新邮件
```bash
lark-cli mail +watch    # WebSocket 实时监听
```
