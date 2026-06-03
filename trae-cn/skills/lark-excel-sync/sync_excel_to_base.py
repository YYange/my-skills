#!/usr/bin/env python3
"""
Excel to Lark Base Sync Script
同步本地 Excel 文件到飞书多维表格（Recent Papers sheet）
"""
import argparse
import json
import subprocess
import sys
import math
from openpyxl import load_workbook


def run_lark_cli(args):
    cmd = ["lark-cli"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        sys.exit(1)
    return json.loads(result.stdout)


def format_value(val):
    if val is None:
        return None
    if isinstance(val, float) and math.isnan(val):
        return None
    if hasattr(val, 'strftime'):
        return val.strftime('%Y-%m-%d %H:%M:%S')
    if isinstance(val, str):
        s = val.strip()
        return None if s == '' or s.lower() == 'nan' else s
    if isinstance(val, float) and val == int(val):
        return int(val)
    return val


def sync_excel_to_base(excel_path, sheet_name, base_token, table_name):
    print(f"Reading Excel: {excel_path}, Sheet: {sheet_name}")
    wb = load_workbook(excel_path, data_only=True)

    if sheet_name not in wb.sheetnames:
        print(f"Sheet '{sheet_name}' not found. Available: {wb.sheetnames}")
        sys.exit(1)

    ws = wb[sheet_name]
    print(f"Excel loaded: {ws.max_row} rows x {ws.max_column} cols")

    # Read headers from row 4
    headers = []
    for col in range(1, ws.max_column + 1):
        val = ws.cell(row=4, column=col).value
        headers.append(val if val else f"Column_{col}")

    # Delete existing records
    print("Fetching existing records...")
    existing = run_lark_cli([
        "base", "+record-list", "--base-token", base_token,
        "--table-id", table_name, "--as", "user"
    ])
    records = existing.get("data", {}).get("records", [])
    if records:
        print(f"Deleting {len(records)} records...")
        for r in records:
            run_lark_cli([
                "base", "+record-delete", "--base-token", base_token,
                "--table-id", table_name, "--record-id", r["record_id"],
                "--yes", "--as", "user"
            ])

    # Prepare data (rows 5+)
    rows = []
    for row_idx in range(5, ws.max_row + 1):
        row_data = [format_value(ws.cell(row=row_idx, column=c).value) for c in range(1, len(headers) + 1)]
        if any(v is not None for v in row_data):
            rows.append(row_data)

    if not rows:
        print("No data found")
        return

    # Batch upload (max 200 per batch)
    for i in range(0, len(rows), 200):
        batch = rows[i:i+200]
        batch_file = f"/tmp/batch_sync_{i}.json"
        with open(batch_file, "w", encoding="utf-8") as f:
            json.dump({"fields": headers, "rows": batch}, f, ensure_ascii=False)
        result = run_lark_cli([
            "base", "+record-batch-create", "--base-token", base_token,
            "--table-id", table_name, "--json", f"@{batch_file}", "--as", "user"
        ])
        print(f"  Batch {i//200+1}: {len(result.get('data',{}).get('record_id_list',[]))} records")

    print(f"Done: {len(rows)} records synced")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--excel-path", required=True)
    parser.add_argument("--sheet-name", required=True)
    parser.add_argument("--base-token", required=True)
    parser.add_argument("--table-name", required=True)
    args = parser.parse_args()
    sync_excel_to_base(args.excel_path, args.sheet_name, args.base_token, args.table_name)
