# 即时通讯（IM）详细参考

## 快捷命令

### +messages-send — 发送消息
```bash
# 文本消息
lark-cli im +messages-send --chat-id "oc_xxx" --text "消息内容"

# Markdown 消息
lark-cli im +messages-send --chat-id "oc_xxx" --markdown "**标题**\n正文内容"

# 卡片消息
lark-cli im +messages-send --chat-id "oc_xxx" --post '{"zh_cn":{"title":"标题","content":[[{"tag":"text","text":"内容"}]]}}'

# 发送给个人（通过 user-id）
lark-cli im +messages-send --user-id "ou_xxx" --text "私信内容"

# 幂等发送（防止重复）
lark-cli im +messages-send --chat-id "oc_xxx" --text "内容" --idempotency-key "unique_key_123"
```

### +messages-reply — 回复消息
```bash
# 回复消息
lark-cli im +messages-reply --message-id "om_xxx" --text "回复内容"

# 在话题内回复
lark-cli im +messages-reply --message-id "om_xxx" --text "话题回复" --reply-in-thread
```

### +chat-search — 搜索群聊
```bash
lark-cli im +chat-search --query "群名关键词"
lark-cli im +chat-search --query "群名" --format pretty
```

### +chat-messages-list — 查看聊天记录
```bash
lark-cli im +chat-messages-list --chat-id "oc_xxx"
lark-cli im +chat-messages-list --chat-id "oc_xxx" --format pretty
```

### +chat-create — 创建群聊
```bash
lark-cli im +chat-create --name "群名" --user-ids "ou_xxx,ou_yyy"
```

### +chat-update — 更新群信息
```bash
lark-cli im +chat-update --chat-id "oc_xxx" --name "新群名"
lark-cli im +chat-update --chat-id "oc_xxx" --description "新描述"
```

### +messages-search — 搜索消息
```bash
lark-cli im +messages-search --query "关键词"
lark-cli im +messages-search --query "关键词" --chat-id "oc_xxx"
```

### +messages-resources-download — 下载消息中的文件
```bash
lark-cli im +messages-resources-download --message-id "om_xxx" --file-key "file_xxx" -o output.png
```

### +threads-messages-list — 查看话题消息
```bash
lark-cli im +threads-messages-list --thread-id "omt_xxx"
```

## 身份切换

```bash
# 以机器人身份发送
lark-cli im +messages-send --as bot --chat-id "oc_xxx" --text "机器人消息"

# 以用户身份发送（默认）
lark-cli im +messages-send --as user --chat-id "oc_xxx" --text "用户消息"
```
