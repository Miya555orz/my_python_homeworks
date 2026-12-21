"""Automated access-control and CRUD tests for ``blogs`` (Slide 4 verification)."""

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost


class BlogAccessControlTests(TestCase):
    """Verify all four access rules from Project 3 Slide 4."""

    def setUp(self) -> None:
        self.miya = User.objects.create_user(username="miya", password="MiyaPassword123!")
        self.kai = User.objects.create_user(username="kai", password="KaiPassword123!")
        self.post = BlogPost.objects.create(
            title="GPU systems 学习笔记（一）",
            text="Cache hierarchy and CPU execution pipeline notes.",
            category="编程与计算机系统",
            owner=self.miya,
        )

    def test_guest_can_read_homepage_and_post(self) -> None:
        """Rule 1: Guest can view homepage and read every post without signing in."""
        res_home = self.client.get(reverse("blogs:index"))
        self.assertEqual(res_home.status_code, 200)
        self.assertContains(res_home, self.post.title)

        res_detail = self.client.get(reverse("blogs:post_detail", args=[self.post.id]))
        self.assertEqual(res_detail.status_code, 200)
        self.assertContains(res_detail, "Cache hierarchy")

    def test_guest_is_redirected_to_login_on_add_and_edit(self) -> None:
        """Rule 2: Guest trying to add or edit a post must sign in."""
        res_new = self.client.get(reverse("blogs:new_post"))
        self.assertEqual(res_new.status_code, 302)
        self.assertIn(reverse("blogs:login"), res_new.url)

        res_edit = self.client.get(reverse("blogs:edit_post", args=[self.post.id]))
        self.assertEqual(res_edit.status_code, 302)
        self.assertIn(reverse("blogs:login"), res_edit.url)

    def test_owner_can_publish_and_edit_own_post(self) -> None:
        """Rule 3: Signed-in author can publish a post, edit its title, and persist."""
        self.client.login(username="miya", password="MiyaPassword123!")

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

        res_edit = self.client.post(
            reverse("blogs:edit_post", args=[created.id]),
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
        """Rule 4: Another signed-in user trying to edit Miya's post is refused (403)."""
        self.client.login(username="kai", password="KaiPassword123!")

        res_get = self.client.get(reverse("blogs:edit_post", args=[self.post.id]))
        self.assertEqual(res_get.status_code, 403)

        res_post = self.client.post(
            reverse("blogs:edit_post", args=[self.post.id]),
            {
                "title": "Hacked Title",
                "category": "编程与计算机系统",
                "text": "Should be rejected.",
            },
        )
        self.assertEqual(res_post.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "GPU systems 学习笔记（一）")
