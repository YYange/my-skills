# 云空间（Drive）详细参考

## 快捷命令

### +upload — 上传文件
```bash
lark-cli drive +upload --file "/path/to/local/file.pdf" --folder-token "fld_xxx"
lark-cli drive +upload --file "/path/to/file.pdf"    # 上传到根目录
```

### +download — 下载文件
```bash
lark-cli drive +download --token "file_xxx" -o "/path/to/save/file.pdf"
```

### +import — 导入为云文档
```bash
# 导入为 docx
lark-cli drive +import --file "/path/to/local.docx" --type docx --folder-token "fld_xxx"

# 导入为 sheet
lark-cli drive +import --file "/path/to/local.xlsx" --type sheet

# 导入为 bitable
lark-cli drive +import --file "/path/to/local.csv" --type bitable
```

### +export — 导出云文档
```bash
lark-cli drive +export --token "docx_xxx" --type pdf -o output.pdf
lark-cli drive +export --token "docx_xxx" --type docx -o output.docx
```

### +add-comment — 添加评论
```bash
# 全文评论
lark-cli drive +add-comment --token "docx_xxx" --comment "评论内容"

# 针对选中文本评论
lark-cli drive +add-comment --token "docx_xxx" --comment "这段需要修改" --selection "选中的文本"
```

### +move — 移动文件
```bash
lark-cli drive +move --token "file_xxx" --folder-token "fld_xxx"
```

## API 命令

```bash
# 文件操作
lark-cli drive files list --params '{"folder_token":"fld_xxx"}'
lark-cli drive files get --params '{"file_token":"file_xxx"}'

# 权限管理
lark-cli drive permission.members create --params '{"file_token":"file_xxx","member_type":"openid","member_id":"ou_xxx","perm":"full_access"}'

# 文件统计
lark-cli drive file.statistics get --params '{"file_token":"file_xxx"}'
```
