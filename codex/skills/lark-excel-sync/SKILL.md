---
name: lark-excel-sync
version: 1.0.0
description: "同步本地 Excel 文件到飞书多维表格。当用户需要把 Excel 数据自动同步到飞书 Base、定期更新多维表格、或创建 Excel-to-Base 同步任务时使用。"
metadata:
  requires:
    bins: ["lark-cli", "python3"]
---

# lark-excel-sync

> **前置条件：** 先阅读 [`../lark-shared/SKILL.md`](../lark-shared/SKILL.md)。

将本地 Excel 文件的指定 sheet 同步到飞书多维表格，支持全量覆盖更新。

## 使用场景

- 定期将桌面/本地 Excel 同步到飞书多维表格
- 自动化数据导入流程
- 保持 Excel 和飞书表格数据一致

## 同步命令

```bash
python3 /Users/yuyang/.codex/skills/lark-excel-sync/sync_excel_to_base.py \
  --excel-path "/Users/yuyang/Desktop/academic-journal-subscription-tracker.xlsx" \
  --sheet-name "Recent Papers" \
  --base-token "<LARK_BASE_TOKEN>" \
  --table-name "Recent Papers"
```

## 字段映射

| Excel 数据 | 飞书字段类型 | 处理方式 |
|------------|--------------|----------|
| 日期 (YYYY-MM-DD) | datetime | 转为 `YYYY-MM-DD 00:00:00` |
| 整数/小数 | number | 直接写入 |
| 文本 | text | 直接写入 |
| 选项值 | select | 单选字符串 |
| 空值 | - | 转为 `null` |

## 定时任务（crontab）

```bash
crontab -e
```

添加：
```
50 9 * * * /usr/bin/python3 /Users/yuyang/.codex/skills/lark-excel-sync/sync_excel_to_base.py --excel-path "/Users/yuyang/Desktop/academic-journal-subscription-tracker.xlsx" --sheet-name "Recent Papers" --base-token "<LARK_BASE_TOKEN>" --table-name "Recent Papers" >> /tmp/sync.log 2>&1
```

## 权限

| 操作 | 所需 scope |
|------|-----------|
| 读取 Base | `base:base:read` |
| 写入记录 | `base:record:write` |
| 删除记录 | `base:record:write` |
