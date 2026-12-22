# *************************************************************************
# 文件名称: views.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 博客应用的视图层，实现公开浏览、作者发布与编辑以及严格的文章
#           归属权校验。
# 访问控制规则:
#   1. 游客（未登录）：可浏览首页、关于页及所有文章详情；访问发布/编辑页
#      时自动重定向至登录页。
#   2. 已登录作者：可发布新文章（owner 自动绑定为当前用户）并编辑自己的文章。
#   3. 其他已登录用户：尝试编辑他人文章时，在解析表单之前返回 HTTP 403。
# 主要函数:
#   1. index       - 首页文章列表、分类筛选与关键字搜索
#   2. post_detail - 单篇文章详情页
#   3. about       - 作者简介页
#   4. new_post    - 发布新文章（需登录）
#   5. edit_post   - 编辑文章并校验作者身份（需登录）
#   6. register    - 新用户注册并自动登录
# 修改记录:
#   2026-12-14 郑心而 1.0 完成基础 CRUD 与归属权拦截
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文头注释与 80 字符折行
# *************************************************************************

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count, Q
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost, CATEGORY_CHOICES


def index(request: HttpRequest) -> HttpResponse:
    """函数名称: index
    功能描述: 渲染首页文章列表，按发布时间倒序展示，并支持分类与关键字筛选。
    访问的表: BlogPost, auth_user（通过 select_related 联表查询）
    输入参数:
        request - Django HTTP 请求对象，可选 GET 参数 category、q
    返回值: 渲染后的首页 HttpResponse
    """
    # 预加载作者对象，避免模板循环渲染时产生 N+1 查询
    posts = BlogPost.objects.select_related("owner").all()
    active_category = request.GET.get("category", "").strip()
    search_query = request.GET.get("q", "").strip()

    # 若携带分类参数，则按分类精确过滤
    if active_category:
        posts = posts.filter(category=active_category)

    # 若携带搜索关键字，则在标题与正文中做不区分大小写的模糊匹配
    if search_query:
        keyword_filter = (
            Q(title__icontains=search_query)
            | Q(text__icontains=search_query)
        )
        posts = posts.filter(keyword_filter)

    # 统计各分类下的文章数，供左侧栏目录徽标展示
    grouped_rows = BlogPost.objects.values("category").annotate(
        total=Count("id")
    )
    raw_counts = {row["category"]: row["total"] for row in grouped_rows}
    category_counts = [
        (name, raw_counts.get(name, 0))
        for name, _ in CATEGORY_CHOICES
        if raw_counts.get(name, 0) > 0
    ]

    context = {
        "posts": posts,
        "total_posts": BlogPost.objects.count(),
        "category_counts": category_counts,
        "active_category": active_category,
        "search_query": search_query,
    }
    return render(request, "blogs/index.html", context)


def post_detail(request: HttpRequest, post_id: int) -> HttpResponse:
    """函数名称: post_detail
    功能描述: 展示单篇文章完整内容，并判断当前登录用户是否为作者本人。
    访问的表: BlogPost, auth_user
    输入参数:
        request - Django HTTP 请求对象
        post_id - 文章主键 ID
    返回值: 渲染后的详情页 HttpResponse（不存在时返回 404）
    """
    queryset = BlogPost.objects.select_related("owner")
    post = get_object_or_404(queryset, id=post_id)

    # 仅在已登录且作者 ID 一致时允许前端展示编辑入口
    is_owner = (
        request.user.is_authenticated
        and (post.owner_id == request.user.id)
    )
    context = {"post": post, "is_owner": is_owner}
    return render(request, "blogs/post_detail.html", context)


def about(request: HttpRequest) -> HttpResponse:
    """函数名称: about
    功能描述: 渲染公开的作者简介页面。
    访问的表: BlogPost
    输入参数:
        request - Django HTTP 请求对象
    返回值: 渲染后的关于页 HttpResponse
    """
    context = {"total_posts": BlogPost.objects.count()}
    return render(request, "blogs/about.html", context)


@login_required
def new_post(request: HttpRequest) -> HttpResponse:
    """函数名称: new_post
    功能描述: 创建新文章，并强制将文章作者绑定为当前登录用户。
    修改的表: BlogPost
    输入参数:
        request - Django HTTP 请求对象
    返回值: GET 返回表单页，POST 校验成功后重定向至新文章详情页
    """
    if request.method == "POST":
        form = BlogPostForm(data=request.POST)

        if form.is_valid():
            # 先暂停落库，由服务端显式写入作者，防止客户端伪造 owner
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            messages.success(request, f"已发布文章《{post.title}》。")
            return redirect("blogs:post_detail", post_id=post.id)
    else:
        form = BlogPostForm()

    return render(request, "blogs/new_post.html", {"form": form})


@login_required
def edit_post(request: HttpRequest, post_id: int) -> HttpResponse:
    """函数名称: edit_post
    功能描述: 编辑已有文章，并在处理任何表单数据前严格校验作者归属权。
    修改的表: BlogPost
    输入参数:
        request - Django HTTP 请求对象
        post_id - 待编辑文章的主键 ID
    返回值: 越权时返回 HTTP 403；正常保存后重定向至详情页
    """
    queryset = BlogPost.objects.select_related("owner")
    post = get_object_or_404(queryset, id=post_id)

    # 关键权限检查：必须在读取 POST 表单之前拦截非作者请求
    if post.owner_id != request.user.id:
        return render(request, "blogs/403.html", {"post": post}, status=403)

    if request.method == "POST":
        form = BlogPostForm(instance=post, data=request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, f"已保存对《{post.title}》的修改。")
            return redirect("blogs:post_detail", post_id=post.id)
    else:
        form = BlogPostForm(instance=post)

    context = {"post": post, "form": form}
    return render(request, "blogs/edit_post.html", context)


def register(request: HttpRequest) -> HttpResponse:
    """函数名称: register
    功能描述: 处理新用户注册并在创建成功后自动完成登录。
    修改的表: auth_user
    输入参数:
        request - Django HTTP 请求对象
    返回值: GET 返回注册页，POST 注册成功后重定向至首页
    """
    if request.method == "POST":
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            login(request, new_user)
            messages.success(request, f"欢迎加入，{new_user.username}！")
            return redirect("blogs:index")
    else:
        form = UserCreationForm()

    return render(request, "blogs/register.html", {"form": form})
