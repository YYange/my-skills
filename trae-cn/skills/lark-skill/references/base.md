# 多维表格（Base）详细参考

## 快捷命令

### 基础操作
```bash
# 创建 Base
lark-cli base +base-create --name "项目数据"

# 获取 Base 信息
lark-cli base +base-get --app-token "basc_xxx"

# 复制 Base
lark-cli base +base-copy --app-token "basc_xxx"
```

### 表（Table）操作
```bash
# 创建表
lark-cli base +table-create --app-token "basc_xxx" --name "用户表"

# 列出表
lark-cli base +table-list --app-token "basc_xxx"

# 获取表信息
lark-cli base +table-get --app-token "basc_xxx" --table "表名或ID"

# 重命名表
lark-cli base +table-update --app-token "basc_xxx" --table "旧名" --name "新名"

# 删除表
lark-cli base +table-delete --app-token "basc_xxx" --table "表名或ID"
```

### 字段（Field）操作
```bash
# 创建字段
lark-cli base +field-create --app-token "basc_xxx" --table "表名" --name "字段名" --type "1"

# 列出字段
lark-cli base +field-list --app-token "basc_xxx" --table "表名"

# 更新字段
lark-cli base +field-update --app-token "basc_xxx" --table "表名" --field "字段名或ID" --name "新名称"

# 删除字段
lark-cli base +field-delete --app-token "basc_xxx" --table "表名" --field "字段名或ID"
```

### 记录（Record）操作
```bash
# 列出记录
lark-cli base +record-list --app-token "basc_xxx" --table "表名"

# 获取单条记录
lark-cli base +record-get --app-token "basc_xxx" --table "表名" --record "record_xxx"

# 创建或更新记录
lark-cli base +record-upsert --app-token "basc_xxx" --table "表名" --data '{"fields":{"字段名":"值"}}'

# 删除记录
lark-cli base +record-delete --app-token "basc_xxx" --table "表名" --record "record_xxx"

# 查看变更历史
lark-cli base +record-history-list --app-token "basc_xxx" --table "表名" --record "record_xxx"
```

### 数据查询与分析
```bash
# JSON DSL 查询（支持聚合、过滤、排序）
lark-cli base +data-query --app-token "basc_xxx" --table "表名" --dsl '{"filters":[...],"sorts":[...]}'
```

### 视图（View）操作
```bash
lark-cli base +view-list --app-token "basc_xxx" --table "表名"
lark-cli base +view-create --app-token "basc_xxx" --table "表名" --name "视图名"
lark-cli base +view-set-filter --app-token "basc_xxx" --table "表名" --view "视图名" --filter '{...}'
lark-cli base +view-set-sort --app-token "basc_xxx" --table "表名" --view "视图名" --sort '{...}'
```

### 仪表盘（Dashboard）操作
```bash
lark-cli base +dashboard-list --app-token "basc_xxx"
lark-cli base +dashboard-create --app-token "basc_xxx" --name "仪表盘"
lark-cli base +dashboard-block-create --app-token "basc_xxx" --dashboard "dashboard_xxx" --block-type "chart"
```

### 自动化流程（Workflow）操作
```bash
lark-cli base +workflow-list --app-token "basc_xxx"
lark-cli base +workflow-create --app-token "basc_xxx" --title "流程名"
lark-cli base +workflow-enable --app-token "basc_xxx" --workflow "workflow_xxx"
lark-cli base +workflow-disable --app-token "basc_xxx" --workflow "workflow_xxx"
```

### 表单（Form）操作
```bash
lark-cli base +form-list --app-token "basc_xxx" --table "表名"
lark-cli base +form-create --app-token "basc_xxx" --table "表名" --name "表单名"
lark-cli base +form-questions-list --app-token "basc_xxx" --table "表名" --form "form_xxx"
```
