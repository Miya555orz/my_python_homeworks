"""Root URL configuration for the Django ``Blog`` project."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("blogs.urls")),
]
