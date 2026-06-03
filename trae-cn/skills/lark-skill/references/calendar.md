# 日历（Calendar）详细参考

## 快捷命令

### +agenda — 查看日程
```bash
lark-cli calendar +agenda                          # 今日日程
lark-cli calendar +agenda --start "2026-04-05" --end "2026-04-05"  # 指定日期
lark-cli calendar +agenda --format pretty           # 人性化输出
```

### +create — 创建日程
```bash
lark-cli calendar +create \
  --summary "会议标题" \
  --start "2026-04-05T14:00:00+08:00" \
  --end "2026-04-05T15:00:00+08:00" \
  --description "会议描述" \
  --attendee-ids "ou_xxx,ou_yyy" \
  --calendar-id "primary"      # 默认主日历
```

### +freebusy — 忙闲查询
```bash
lark-cli calendar +freebusy \
  --user-ids "ou_xxx,ou_yyy" \
  --start "2026-04-05T00:00:00+08:00" \
  --end "2026-04-05T23:59:59+08:00"
```

### +suggestion — 时间建议
```bash
lark-cli calendar +suggestion \
  --attendee-ids "ou_xxx,ou_yyy" \
  --duration 60                # 会议时长（分钟）
```

### +rsvp — 回复日程邀请
```bash
lark-cli calendar +rsvp --event-id "xxx" --action accept    # 接受
lark-cli calendar +rsvp --event-id "xxx" --action decline   # 拒绝
lark-cli calendar +rsvp --event-id "xxx" --action tentative # 待定
```

## API 命令

```bash
lark-cli calendar calendars list                    # 列出日历
lark-cli calendar events list --params '{"calendar_id":"primary"}'  # 列出事件
lark-cli calendar events instance_view --params '{"calendar_id":"primary","start_time":"1700000000","end_time":"1700086400"}'
lark-cli calendar freebusys query --params '...'    # 查询忙闲
```

## 通用 API 调用

```bash
lark-cli api GET /open-apis/calendar/v4/calendars
lark-cli api POST /open-apis/calendar/v4/calendars/<calendar_id>/events --body '{...}'
```

## 时间格式

- ISO 8601: `2026-04-05T14:00:00+08:00`
- Unix 时间戳: `"timestamp": "1700000000"`（字符串形式，秒级）
