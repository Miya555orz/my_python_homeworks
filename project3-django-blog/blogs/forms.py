"""Model forms for creating and editing ``BlogPost`` records."""

from django import forms
from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """Form shared by the separate New Post and Edit Post views."""

    class Meta:
        model = BlogPost
        fields = ["title", "category", "text"]
        labels = {
            "title": "标题 / Title",
            "category": "分类 / Category",
            "text": "正文 / Full Article",
        }
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "输入文章标题，例如：GPU systems 学习笔记（三）",
                    "class": "form-input",
                    "autocomplete": "off",
                }
            ),
            "category": forms.Select(attrs={"class": "form-select"}),
            "text": forms.Textarea(
                attrs={
                    "rows": 12,
                    "placeholder": "在这里写下完整文章内容（支持分段与代码片段）…",
                    "class": "form-textarea",
                }
            ),
        }
