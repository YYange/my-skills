# 电子表格（Sheets）详细参考

## 快捷命令

### +create — 创建表格
```bash
# 基本创建
lark-cli sheets +create --title "数据表"

# 带表头和初始数据
lark-cli sheets +create --title "成绩表" \
  --headers '["姓名","分数","等级"]' \
  --data '[["张三",90,"A"],["李四",85,"B"]]'

# 创建到指定文件夹
lark-cli sheets +create --title "数据表" --folder-token "fld_xxx"
```

### +read — 读取表格
```bash
# 通过 URL 读取
lark-cli sheets +read --url "https://xxx.feishu.cn/sheets/xxx" --range "A1:D10"

# 通过 token 读取
lark-cli sheets +read --spreadsheet-token "token_xxx" --sheet-id "sheet_xxx" --range "A1:D10"

# 读取单个单元格
lark-cli sheets +read --url "https://xxx.feishu.cn/sheets/xxx" --range "C2"

# 格式化输出
lark-cli sheets +read --url "https://xxx.feishu.cn/sheets/xxx" --range "A1:D10" --format table
```

### +write — 写入表格
```bash
lark-cli sheets +write --url "https://xxx.feishu.cn/sheets/xxx" --range "A1" --data '[["新数据"]]'
```

### +append — 追加数据
```bash
lark-cli sheets +append --url "https://xxx.feishu.cn/sheets/xxx" --data '[["王五",88,"B"]]'
```

### +find — 查找单元格
```bash
lark-cli sheets +find --url "https://xxx.feishu.cn/sheets/xxx" --find "关键词"
```

### +info — 查看表格信息
```bash
lark-cli sheets +info --url "https://xxx.feishu.cn/sheets/xxx"
```

### +export — 导出表格
```bash
lark-cli sheets +export --url "https://xxx.feishu.cn/sheets/xxx" -o output.xlsx
```

## 范围格式

- `A1:D10` — 指定区域
- `A:A` — 整列
- `1:5` — 整行
- `C2` — 单个单元格
- `<sheetId>!A1:D10` — 指定工作表区域
