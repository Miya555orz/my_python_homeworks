# *************************************************************************
# 文件名称: models.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 定义博客应用的数据模型 BlogPost，包含标题、正文、发布时间、
#           作者外键、分类与可选原文链接。
# 主要类:
#   1. BlogPost - 单篇博客文章模型
# 修改记录:
#   2026-12-14 郑心而 1.0 创建 BlogPost 模型与分类常量
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释与常量说明
# *************************************************************************

from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

# 列表页摘要最大字符数
SUMMARY_MAX_LENGTH: int = 140

# 文章分类选项：与迁移自博客园的分类目录保持一致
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
    """数据模型: BlogPost
    功能描述: 表示注册用户拥有的一篇博客文章记录。
    """

    # 核心内容字段
    title = models.CharField(max_length=200, verbose_name="文章标题")
    text = models.TextField(verbose_name="正文内容")
    date_added = models.DateTimeField(
        default=timezone.now,
        verbose_name="发布时间",
    )

    # 归属权外键：关联 Django 内置 User，级联删除
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="blog_posts",
        verbose_name="作者",
    )

    # 扩展元数据字段：保留原博客园分类与出处链接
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
        # 默认按发布时间与主键倒序排列，最新文章排在最前
        ordering = ["-date_added", "-id"]
        verbose_name = "博客文章"
        verbose_name_plural = "博客文章"

    def __str__(self) -> str:
        """函数名称: __str__
        功能描述: 返回文章标题，便于管理后台与调试输出阅读。
        返回值: 文章标题字符串
        """
        return self.title

    @property
    def summary(self) -> str:
        """函数名称: summary
        功能描述: 压缩空白字符并截取首页列表所需的纯文本摘要。
        返回值: 不超过 SUMMARY_MAX_LENGTH 字符的摘要字符串
        """
        compact_text = " ".join(self.text.split())
        if len(compact_text) > SUMMARY_MAX_LENGTH:
            return compact_text[:SUMMARY_MAX_LENGTH] + "…"
        return compact_text
