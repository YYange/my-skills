# 知识库（Wiki）详细参考

## API 命令

### 知识空间（Spaces）
```bash
# 列出知识空间
lark-cli wiki spaces list

# 获取知识空间信息
lark-cli wiki spaces get --params '{"space_id":"space_xxx"}'
```

### 知识节点（Nodes）
```bash
# 列出知识库节点
lark-cli wiki nodes list --params '{"space_id":"space_xxx"}'

# 获取节点信息
lark-cli wiki nodes get --params '{"token":"node_xxx"}'

# 创建知识节点
lark-cli wiki nodes create --params '{"space_id":"space_xxx","node_token":"parent_node_xxx","obj_type":"docx","title":"文档标题"}'
```

## 与文档命令配合使用

知识库中的文档可以直接用 `lark-cli docs` 操作：

```bash
# 在知识库中创建文档
lark-cli docs +create --title "文档" --markdown "# 内容" --wiki-space "space_xxx"

# 获取知识库文档内容
lark-cli docs +fetch --doc "https://xxx.feishu.cn/wiki/wiki_xxx"

# 搜索知识库文档
lark-cli docs +search --query "关键词"
```
