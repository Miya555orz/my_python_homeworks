# *************************************************************************
# 文件名称: forms.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 定义发布与编辑博客文章共用的 ModelForm 表单类。
# 主要类:
#   1. BlogPostForm - 映射 BlogPost 的标题、分类与正文字段
# 修改记录:
#   2026-12-14 郑心而 1.0 创建文章表单
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释
# *************************************************************************

from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """表单类: BlogPostForm
    功能描述: 供新增文章 (new_post) 与编辑文章 (edit_post) 视图共用。
    设计说明: 故意不包含 owner 字段，作者归属权统一由服务端写入。
    """

    class Meta:
        model = BlogPost
        fields = ["title", "category", "text"]
        labels = {
            "title": "标题 / Title",
            "category": "分类 / Category",
            "text": "正文 / Full Article",
        }
        widgets = {
            # 单行标题输入框：关闭浏览器自动补全以防干扰编辑
            "title": forms.TextInput(
                attrs={
                    "placeholder": "输入文章标题，例如：GPU systems 学习笔记（三）",
                    "class": "form-input",
                    "autocomplete": "off",
                }
            ),
            # 分类下拉选择框
            "category": forms.Select(attrs={"class": "form-select"}),
            # 多行正文文本框
            "text": forms.Textarea(
                attrs={
                    "rows": 12,
                    "placeholder": "在这里写下完整文章内容（支持分段与代码片段）…",
                    "class": "form-textarea",
                }
            ),
        }
