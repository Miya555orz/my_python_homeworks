# *************************************************************************
# 文件名称: admin.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 配置 Django 后台管理界面对 BlogPost 模型的展示、筛选与检索选项。
# 主要类:
#   1. BlogPostAdmin - 文章后台管理配置类
# 修改记录:
#   2026-12-14 郑心而 1.0 完成后台注册
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释
# *************************************************************************

from django.contrib import admin

from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    """管理类: BlogPostAdmin
    功能描述: 在 Django Admin 中提供文章列表展示、条件筛选与全文搜索。
    """

    # 后台列表页展示的字段列
    list_display = ("id", "title", "owner", "category", "date_added")

    # 右侧边栏快捷筛选维度
    list_filter = ("owner", "category", "date_added")

    # 顶部搜索框支持的模糊匹配字段
    search_fields = ("title", "text")

    # 默认按发布时间倒序排列
    ordering = ("-date_added",)
