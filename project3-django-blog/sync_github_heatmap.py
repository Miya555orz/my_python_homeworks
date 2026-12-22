# *************************************************************************
# 文件名称: sync_github_heatmap.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 拉取 Miya555orz 2026 年 GitHub 贡献日历活跃等级，并保存为
#           JSON 数据文件供前端热力图读取。
# 修改记录:
#   2026-12-14 郑心而 1.0 完成 GitHub 贡献日历抓取脚本
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释与 80 字符折行
# *************************************************************************

import json
import re
import urllib.request
from pathlib import Path

# GitHub 2026 年度贡献日历 SVG 接口地址
CONTRIBUTIONS_URL = (
    "https://github.com/users/Miya555orz/contributions"
    "?from=2026-01-01&to=2026-12-31"
)

# 发起 HTTP 请求获取贡献日历页面 HTML
request = urllib.request.Request(
    CONTRIBUTIONS_URL,
    headers={"User-Agent": "Mozilla/5.0"},
)
with urllib.request.urlopen(request, timeout=15) as response:
    html_text = response.read().decode("utf-8", errors="ignore")

# 解析日期与活跃等级属性（兼容两种 HTML 属性排列顺序）
matches = re.findall(
    r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"',
    html_text,
)
if not matches:
    reverse_matches = re.findall(
        r'data-level="(\d)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"',
        html_text,
    )
    matches = [(date_str, level_str) for level_str, date_str in reverse_matches]

# 仅保留非零贡献日期，缩小前端数据体积
active_levels = {
    date_str: int(level_str)
    for date_str, level_str in matches
    if int(level_str) > 0
}
print(f"Total days parsed: {len(matches)}, Non-zero days: {len(active_levels)}")

# 确保输出目录存在并写入格式化 JSON 文件
output_path = (
    Path(__file__).resolve().parent
    / "blogs"
    / "data"
    / "github_2026_levels.json"
)
output_path.parent.mkdir(parents=True, exist_ok=True)
output_text = json.dumps(active_levels, indent=2, sort_keys=True) + "\n"
output_path.write_text(output_text, encoding="utf-8")
print("Saved to:", output_path)
