# 文档（Docs）详细参考

## 快捷命令

### +create — 创建文档
```bash
# 基本创建
lark-cli docs +create --title "标题" --markdown "# 内容"

# 创建到指定文件夹
lark-cli docs +create --title "报告" --markdown "# 内容" --folder-token "fld_xxx"

# 创建到知识库
lark-cli docs +create --title "文档" --markdown "# 内容" --wiki-space "my_library"
lark-cli docs +create --title "文档" --markdown "# 内容" --wiki-space "space_xxx" --wiki-node "node_xxx"
```

### +fetch — 获取文档内容
```bash
lark-cli docs +fetch --doc "https://xxx.feishu.cn/docx/xxx"
lark-cli docs +fetch --doc "docx_xxx"              # 直接用 token
lark-cli docs +fetch --doc "url_or_token" --format pretty
```

### +update — 更新文档
```bash
# 追加内容
lark-cli docs +update --doc "url_or_token" --mode append --markdown "\n## 新章节\n内容"

# 覆盖全部内容
lark-cli docs +update --doc "url_or_token" --mode overwrite --markdown "# 全新内容"

# 替换指定标题下的内容
lark-cli docs +update --doc "url_or_token" --mode replace_range --selection-by-title "## 旧标题" --markdown "## 新标题\n新内容"

# 替换指定文本范围
lark-cli docs +update --doc "url_or_token" --mode replace_range --selection-with-ellipsis "开始文本...结束文本" --markdown "替换内容"

# 在指定标题前插入
lark-cli docs +update --doc "url_or_token" --mode insert_before --selection-by-title "## 目标标题" --markdown "插入的内容"

# 在指定标题后插入
lark-cli docs +update --doc "url_or_token" --mode insert_after --selection-by-title "## 目标标题" --markdown "插入的内容"

# 同时更新标题
lark-cli docs +update --doc "url_or_token" --new-title "新标题" --mode append --markdown "新内容"
```

### +search — 搜索文档
```bash
lark-cli docs +search --query "关键词"
lark-cli docs +search --query "关键词" --format pretty
lark-cli docs +search --query "关键词" --page-size 20
```

### +media-insert — 插入图片/文件
```bash
lark-cli docs +media-insert --doc "url_or_token" --file "/path/to/image.png"
```

### +media-download — 下载媒体
```bash
lark-cli docs +media-download --doc "url_or_token" --file-key "file_xxx" -o output.png
```

### +whiteboard-update — 更新画板
```bash
echo '<whiteboard type="blank"></whiteboard>' | lark-cli docs +whiteboard-update --doc "url_or_token"
```

## 飞书 Markdown 风格

飞书文档支持标准 Markdown 语法，包括：
- 标题（# ~ ######）
- 列表（- / * / 1.）
- 粗体（**text**）、斜体（*text*）
- 代码块（```）
- 表格
- 引用（>）
- 分割线（---）
