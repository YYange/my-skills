# 通讯录（Contact）详细参考

## 快捷命令

### +search-user — 搜索用户
```bash
# 按姓名搜索
lark-cli contact +search-user --query "张三"

# 按邮箱搜索
lark-cli contact +search-user --query "zhangsan@example.com"

# 按手机号搜索
lark-cli contact +search-user --query "13800138000"

# 格式化输出
lark-cli contact +search-user --query "张三" --format pretty
```

### +get-user — 获取用户信息
```bash
# 获取自己的信息
lark-cli contact +get-user

# 获取指定用户信息
lark-cli contact +get-user --user-id "ou_xxx"
```
