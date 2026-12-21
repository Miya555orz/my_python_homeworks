"""Views for public reading, author publishing/editing, and ownership checks.

Access-control rules enforced here (matching Project 3 Slide 4):
  1. Guest (signed out): can view homepage, about page, and every post detail;
     attempting ``/new_post/`` or ``/edit_post/<id>/`` redirects to login.
  2. Signed-in author: can publish a new post (owner set automatically to
     ``request.user``) and edit their own posts.
  3. Another signed-in user: attempting to edit someone else's post is refused
     with HTTP 403 Forbidden BEFORE any form processing occurs.
"""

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
    """Public homepage listing all posts newest-first with category & keyword filter."""
    posts = BlogPost.objects.select_related("owner").all()
    active_category = request.GET.get("category", "").strip()
    search_query = request.GET.get("q", "").strip()

    if active_category:
        posts = posts.filter(category=active_category)
    if search_query:
        posts = posts.filter(Q(title__icontains=search_query) | Q(text__icontains=search_query))

    # Build category counts across all posts for the Silence left sidebar
    raw_counts = {
        row["category"]: row["total"]
        for row in BlogPost.objects.values("category").annotate(total=Count("id"))
    }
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
    """Public article reading page accessible to both guests and signed-in users."""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), id=post_id)
    is_owner = request.user.is_authenticated and (post.owner_id == request.user.id)
    return render(request, "blogs/post_detail.html", {"post": post, "is_owner": is_owner})


def about(request: HttpRequest) -> HttpResponse:
    """Public author introduction page."""
    return render(request, "blogs/about.html", {"total_posts": BlogPost.objects.count()})


@login_required
def new_post(request: HttpRequest) -> HttpResponse:
    """Create a new BlogPost and bind its owner to the signed-in user."""
    if request.method == "POST":
        form = BlogPostForm(data=request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user  # Explicitly enforce owner = signed-in user
            post.save()
            messages.success(request, f"已发布文章《{post.title}》。")
            return redirect("blogs:post_detail", post_id=post.id)
    else:
        form = BlogPostForm()
    return render(request, "blogs/new_post.html", {"form": form})


@login_required
def edit_post(request: HttpRequest, post_id: int) -> HttpResponse:
    """Edit an existing BlogPost after verifying ``post.owner == request.user``."""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), id=post_id)

    # Critical ownership check BEFORE reading or processing any form submission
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

    return render(request, "blogs/edit_post.html", {"post": post, "form": form})


def register(request: HttpRequest) -> HttpResponse:
    """Register a new blog user account and sign them in."""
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
