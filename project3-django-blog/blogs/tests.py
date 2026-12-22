# *************************************************************************
# 文件名称: tests.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: 博客应用自动化单元测试，覆盖游客浏览、未登录拦截、作者发布/
#           编辑及他人越权返回 403 四项核心权限规则。
# 主要类:
#   1. BlogAccessControlTests - 权限控制与 CRUD 回归测试套件
# 修改记录:
#   2026-12-14 郑心而 1.0 完成 4 项核心权限用例
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释与 80 字符折行
# *************************************************************************

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost

# 测试用临时账号凭证常量（仅用于独立测试数据库）
MIYA_PASSWORD: str = "MiyaPassword123!"
KAI_PASSWORD: str = "KaiPassword123!"


class BlogAccessControlTests(TestCase):
    """测试类: BlogAccessControlTests
    功能描述: 验证 Project 3 全部四条访问控制规则。
    """

    def setUp(self) -> None:
        """函数名称: setUp
        功能描述: 创建两位测试用户 (miya / kai) 与一篇归属于 miya 的文章。
        """
        self.miya = User.objects.create_user(
            username="miya",
            password=MIYA_PASSWORD,
        )
        self.kai = User.objects.create_user(
            username="kai",
            password=KAI_PASSWORD,
        )
        self.post = BlogPost.objects.create(
            title="GPU systems 学习笔记（一）",
            text="Cache hierarchy and CPU execution pipeline notes.",
            category="编程与计算机系统",
            owner=self.miya,
        )

    def test_guest_can_read_homepage_and_post(self) -> None:
        """规则 1: 未登录游客可以正常访问首页和每篇文章详情页。"""
        res_home = self.client.get(reverse("blogs:index"))
        self.assertEqual(res_home.status_code, 200)
        self.assertContains(res_home, self.post.title)

        detail_url = reverse("blogs:post_detail", args=[self.post.id])
        res_detail = self.client.get(detail_url)
        self.assertEqual(res_detail.status_code, 200)
        self.assertContains(res_detail, "Cache hierarchy")

    def test_guest_is_redirected_to_login_on_add_and_edit(self) -> None:
        """规则 2: 未登录游客访问发布页或编辑页时，必须重定向到登录页。"""
        res_new = self.client.get(reverse("blogs:new_post"))
        self.assertEqual(res_new.status_code, 302)
        self.assertIn(reverse("blogs:login"), res_new.url)

        edit_url = reverse("blogs:edit_post", args=[self.post.id])
        res_edit = self.client.get(edit_url)
        self.assertEqual(res_edit.status_code, 302)
        self.assertIn(reverse("blogs:login"), res_edit.url)

    def test_owner_can_publish_and_edit_own_post(self) -> None:
        """规则 3: 已登录作者可以发布新文章、修改标题并持久化到数据库。"""
        self.client.login(username="miya", password=MIYA_PASSWORD)

        # 发布一篇新文章，验证 owner 自动绑定为当前用户
        res_create = self.client.post(
            reverse("blogs:new_post"),
            {
                "title": "My Django Blog Notes",
                "category": "编程与计算机系统",
                "text": "First draft body.",
            },
        )
        self.assertEqual(res_create.status_code, 302)
        created = BlogPost.objects.get(title="My Django Blog Notes")
        self.assertEqual(created.owner, self.miya)

        # 修改刚发布文章的标题，验证数据库已更新且归属权不变
        edit_url = reverse("blogs:edit_post", args=[created.id])
        res_edit = self.client.post(
            edit_url,
            {
                "title": "My Django Blog Notes (Updated)",
                "category": "编程与计算机系统",
                "text": "Updated body text.",
            },
        )
        self.assertEqual(res_edit.status_code, 302)
        created.refresh_from_db()
        self.assertEqual(created.title, "My Django Blog Notes (Updated)")
        self.assertEqual(created.owner, self.miya)

    def test_other_user_cannot_edit_someone_elses_post(self) -> None:
        """规则 4: 其他登录用户尝试访问或篡改他人文章时，必须返回 HTTP 403。"""
        self.client.login(username="kai", password=KAI_PASSWORD)

        # GET 越权请求应被拦截返回 403
        edit_url = reverse("blogs:edit_post", args=[self.post.id])
        res_get = self.client.get(edit_url)
        self.assertEqual(res_get.status_code, 403)

        # POST 越权提交也应被拦截返回 403，且原标题不被篡改
        res_post = self.client.post(
            edit_url,
            {
                "title": "Hacked Title",
                "category": "编程与计算机系统",
                "text": "Should be rejected.",
            },
        )
        self.assertEqual(res_post.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "GPU systems 学习笔记（一）")
