"""Database models for the ``blogs`` application.

Implements the required ``BlogPost`` record with ``title``, ``text``,
``date_added``, and ``owner`` (ForeignKey to Django's built-in ``User``), plus
optional ``category`` and ``source_url`` fields to preserve metadata migrated
from Miya555's cnblogs archive.
"""

from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


CATEGORY_CHOICES = [
    ("算法与竞赛", "算法与竞赛"),
    ("编程与计算机系统", "编程与计算机系统"),
    ("嵌入式与机器人", "嵌入式与机器人"),
    ("硬件与模拟电路、PCB设计", "硬件与模拟电路、PCB设计"),
    ("数电与FPGA", "数电与FPGA"),
    ("信号与通信", "信号与通信"),
    ("课程笔记", "课程笔记"),
    ("随笔与成长", "随笔与成长"),
]


class BlogPost(models.Model):
    """A single blog article owned by a registered user."""

    title = models.CharField(max_length=200, verbose_name="文章标题")
    text = models.TextField(verbose_name="正文内容")
    date_added = models.DateTimeField(default=timezone.now, verbose_name="发布时间")
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="blog_posts",
        verbose_name="作者",
    )
    category = models.CharField(
        max_length=60,
        choices=CATEGORY_CHOICES,
        default="编程与计算机系统",
        verbose_name="文章分类",
    )
    source_url = models.URLField(
        blank=True,
        default="",
        verbose_name="原文链接（选填）",
    )

    class Meta:
        ordering = ["-date_added", "-id"]
        verbose_name = "博客文章"
        verbose_name_plural = "博客文章"

    def __str__(self) -> str:
        return self.title

    @property
    def summary(self) -> str:
        """Return a clean 140-character plain-text excerpt for the homepage list."""
        compact = " ".join(self.text.split())
        return compact[:140] + ("…" if len(compact) > 140 else "")
