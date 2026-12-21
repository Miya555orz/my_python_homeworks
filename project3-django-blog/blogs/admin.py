"""Django Admin configuration for ``BlogPost``."""

from django.contrib import admin
from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "owner", "category", "date_added")
    list_filter = ("owner", "category", "date_added")
    search_fields = ("title", "text")
    ordering = ("-date_added",)
