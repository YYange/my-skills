# 任务（Task）详细参考

## 快捷命令

### +create — 创建任务
```bash
# 基本创建
lark-cli task +create --summary "任务标题" --description "任务描述"

# 带截止日期
lark-cli task +create --summary "完成报告" --due "2026-04-10"
lark-cli task +create --summary "完成报告" --due "+3d"     # 相对日期
lark-cli task +create --summary "完成报告" --due "date:2026-04-10"  # 日期格式

# 分配给他人
lark-cli task +create --summary "审核文档" --assignee "ou_xxx" --due "+3d"

# 指定任务清单
lark-cli task +create --summary "子任务" --tasklist-id "tasklist_xxx"
```

### +get-my-tasks — 查看我的任务
```bash
lark-cli task +get-my-tasks
lark-cli task +get-my-tasks --format pretty
```

### +complete — 完成任务
```bash
lark-cli task +complete --task-id "task_xxx"
```

### +reopen — 重新打开任务
```bash
lark-cli task +reopen --task-id "task_xxx"
```

### +update — 更新任务
```bash
lark-cli task +update --task-id "task_xxx" --summary "新标题"
lark-cli task +update --task-id "task_xxx" --description "新描述"
lark-cli task +update --task-id "task_xxx" --due "2026-04-15"
```

### +assign — 分配任务
```bash
lark-cli task +assign --task-id "task_xxx" --member-open-ids "ou_xxx,ou_yyy"
```

### +comment — 添加评论
```bash
lark-cli task +comment --task-id "task_xxx" --comment "评论内容"
```

### +reminder — 管理提醒
```bash
lark-cli task +reminder --task-id "task_xxx" --due "2026-04-10T09:00:00+08:00"
```

### +tasklist-create — 创建任务清单
```bash
lark-cli task +tasklist-create --name "项目任务"
```

### +tasklist-task-add — 向清单添加任务
```bash
lark-cli task +tasklist-task-add --tasklist-id "tasklist_xxx" --task-ids "task_a,task_b"
```

## 截止日期格式

- ISO 8601: `2026-04-10T09:00:00+08:00`
- 日期: `date:2026-04-10`
- 相对: `+3d`（3天后）、`+1w`（1周后）
- 毫秒时间戳
