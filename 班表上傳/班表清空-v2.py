# -*- coding: utf-8 -*-
from pathlib import Path

base = Path(__file__).resolve().parent
folders = sorted([p for p in base.iterdir() if p.is_dir()])

print("即將清空以下資料夾裡面的照片（資料夾留著）：")
for f in folders:
    print(" -", f.name)
print()

ans = input("確定要清嗎？打 Y 再按 Enter：").strip().lower()
if ans != "y":
    print("取消，沒有刪除任何東西")
    input("按 Enter 關閉")
    raise SystemExit

total = 0
for f in folders:
    count = 0
    for item in f.iterdir():
        if item.is_file():
            item.unlink()
            count += 1
    total += count
    print(f.name, "清掉", count, "個檔案")

print()
print("清好了，總共", total, "個檔案")
input("按 Enter 關閉")
