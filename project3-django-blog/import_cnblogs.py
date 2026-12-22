# *************************************************************************
# 文件名称: import_cnblogs.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 抓取博客园 Miya555 公开博文正文并同步写入 Django 数据库与 JSON。
# 运行方式: python import_cnblogs.py
# 修改记录:
#   2026-12-14 郑心而 1.0 完成博文正文抓取与入库脚本
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充标准中文文件头
# *************************************************************************

"""抓取 Miya555 公开博客园文章正文并同步到 Django 数据库。"""

import os
import sys
import json
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Blog.settings")
import django
django.setup()

from blogs.models import BlogPost


class PostBodyParser(HTMLParser):
    """Extract clean readable plain text (preserving paragraphs, headings, and code blocks)
    from ``<div id="cnblogs_post_body">...</div>``.
    """

    def __init__(self) -> None:
        super().__init__()
        self.in_body = False
        self.depth = 0
        self.in_skip = False
        self.chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        attr_dict = dict(attrs)
        if not self.in_body:
            if tag == "div" and attr_dict.get("id") == "cnblogs_post_body":
                self.in_body = True
                self.depth = 1
            return
        if tag == "div":
            self.depth += 1
        if tag in ("script", "style"):
            self.in_skip = True
        elif tag in ("p", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "blockquote"):
            self.chunks.append("\n\n")
        elif tag in ("br", "li", "tr"):
            self.chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if not self.in_body:
            return
        if tag in ("script", "style"):
            self.in_skip = False
        if tag == "div":
            self.depth -= 1
            if self.depth <= 0:
                self.in_body = False

    def handle_data(self, data: str) -> None:
        if self.in_body and not self.in_skip:
            self.chunks.append(data)

    def get_text(self) -> str:
        raw = "".join(self.chunks)
        lines = [line.rstrip() for line in raw.splitlines()]
        # Collapse runs of >2 blank lines
        out: list[str] = []
        blank = 0
        for line in lines:
            if line.strip() == "":
                blank += 1
                if blank <= 1:
                    out.append("")
            else:
                blank = 0
                out.append(line)
        return "\n".join(out).strip()


def fetch_post_body(url: str, retries: int = 2) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept-Language": "zh-CN,zh;q=0.9",
        },
    )
    last_exc = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                html_str = resp.read().decode("utf-8", errors="ignore")
            parser = PostBodyParser()
            parser.feed(html_str)
            return parser.get_text()
        except Exception as exc:
            last_exc = exc
            time.sleep(1.0)
    raise last_exc


def main() -> None:
    posts = BlogPost.objects.exclude(source_url="").order_by("-date_added")
    updated = 0
    saved_data = []
    for post in posts:
        if len(post.text) >= 600:
            print(f"SKIP [already full: {len(post.text):5d} chars] {post.title}")
        else:
            try:
                full_text = fetch_post_body(post.source_url)
                if len(full_text) > len(post.text):
                    post.text = full_text
                    post.save(update_fields=["text"])
                    updated += 1
                    print(f"OK   [{len(full_text):5d} chars] {post.title}")
                else:
                    print(f"KEEP [{len(post.text):5d} chars] {post.title}")
            except Exception as exc:
                print(f"ERR  {post.title}: {exc}")
        saved_data.append({
            "title": post.title,
            "category": post.category,
            "date_added": post.date_added.isoformat(),
            "source_url": post.source_url,
            "text": post.text,
        })
        time.sleep(0.35)

    out_json = Path(__file__).resolve().parent / "blogs" / "data" / "cnblogs_full.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(saved_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Done: updated {updated}/{posts.count()} posts with full CNBlogs text; saved {out_json}")


if __name__ == "__main__":
    main()
