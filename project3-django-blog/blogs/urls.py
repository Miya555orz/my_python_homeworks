# *************************************************************************
# 文件名称: urls.py (blogs 应用)
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 定义博客应用全部页面路由，包含公开浏览、发布编辑与账号认证。
# 修改记录:
#   2026-12-14 郑心而 1.0 配置应用路由
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释
# *************************************************************************

from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

# 路由命名空间，供模板与 reverse() 引用（如 blogs:index）
app_name = "blogs"

urlpatterns = [
    # 公开阅读路由：首页、关于页、文章详情页
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("posts/<int:post_id>/", views.post_detail, name="post_detail"),

    # 需登录路由：发布新文章与编辑已有文章
    path("new_post/", views.new_post, name="new_post"),
    path("edit_post/<int:post_id>/", views.edit_post, name="edit_post"),

    # 账号认证路由：登录、退出、注册
    path(
        "accounts/login/",
        auth_views.LoginView.as_view(template_name="blogs/login.html"),
        name="login",
    ),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("accounts/register/", views.register, name="register"),
]
