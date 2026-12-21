"""Generate a publication-quality Django MTV & Access-Control Architecture diagram
for Project 3 (Personal Blog), highlighting MY IMPLEMENTED MODULES in RED.
"""

from pathlib import Path
from typing import Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


def build_django_architecture(out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(12.6, 5.4))
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.4)
    ax.axis("off")

    def draw_box(
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        body: str,
        mine: bool = False,
        badge: str = "",
    ) -> None:
        if mine:
            fc, ec, lw, title_c, body_c = "#fef2f2", "#dc2626", 2.2, "#991b1b", "#450a0a"
        else:
            fc, ec, lw, title_c, body_c = "#f1f5f9", "#475569", 1.3, "#0f172a", "#334155"

        box = FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2,
        )
        ax.add_patch(box)

        if badge:
            b_fc = "#dc2626" if mine else "#475569"
            b_w = min(w - 0.22, len(badge) * 0.098 + 0.24)
            b_box = FancyBboxPatch(
                (x + 0.11, y + h - 0.34), b_w, 0.25,
                boxstyle="round,pad=0.02,rounding_size=0.07",
                facecolor=b_fc, edgecolor="none", zorder=3,
            )
            ax.add_patch(b_box)
            ax.text(
                x + 0.21, y + h - 0.215, badge,
                color="white", fontsize=7.2, fontweight="bold", va="center", ha="left", zorder=4,
            )
            title_y = y + h - 0.47
        else:
            title_y = y + h - 0.24

        ax.text(x + 0.13, title_y, title, color=title_c, fontsize=9.1, fontweight="bold", va="top", ha="left", zorder=4)
        ax.text(x + 0.13, title_y - 0.24, body, color=body_c, fontsize=7.6, va="top", ha="left", linespacing=1.28, zorder=4)

    def draw_arrow(p1: Tuple[float, float], p2: Tuple[float, float], red: bool = False) -> None:
        color = "#dc2626" if red else "#475569"
        arr = FancyArrowPatch(
            p1, p2,
            arrowstyle="-|>,head_length=6.5,head_width=3.8",
            color=color, linewidth=1.6 if red else 1.25,
            connectionstyle="arc3,rad=0.0", zorder=5,
        )
        ax.add_patch(arr)

    ax.text(
        0.15, 5.12,
        "Project 3 Architecture: Django Personal Blog (MTV + Ownership Access Control)",
        fontsize=11.6, fontweight="bold", color="#0f172a", va="center",
    )
    leg_s = FancyBboxPatch((8.45, 4.93), 1.80, 0.36, boxstyle="round,pad=0.03,rounding_size=0.08",
                           fc="#f1f5f9", ec="#475569", lw=1.3)
    leg_m = FancyBboxPatch((10.40, 4.93), 2.05, 0.36, boxstyle="round,pad=0.03,rounding_size=0.08",
                           fc="#fef2f2", ec="#dc2626", lw=2.0)
    ax.add_patch(leg_s)
    ax.add_patch(leg_m)
    ax.text(9.35, 5.11, "Django Built-in Core", fontsize=8.0, color="#334155", ha="center", va="center", fontweight="bold")
    ax.text(11.425, 5.11, "My Implementation (RED)", fontsize=8.0, color="#b91c1c", ha="center", va="center", fontweight="bold")

    # Col 1: Browser Actors & Built-in Auth/Admin
    draw_box(
        0.15, 2.75, 2.55, 1.92,
        "Visitors & Authors",
        "Guest (signed out):\n  Read / & /posts/<id>/\n  Add/Edit -> Login redirect\nAuthor (miya): Publish & Edit\nOther user (kai): Edit -> 403",
        mine=False, badge="BROWSER · 3 Roles"
    )
    draw_box(
        0.15, 0.25, 2.55, 2.15,
        "Django Auth & Admin",
        "django.contrib.auth (User,\n  LoginView, LogoutView)\nCSRF & Session middleware\ndjango.contrib.admin\n  (/admin/ superuser UI)\nSQLite db.sqlite3 engine",
        mine=False, badge="DJANGO BUILT-IN"
    )

    # Col 2: URLs + Views & Access Control (RED)
    draw_box(
        3.22, 2.75, 2.90, 1.92,
        "URL Router & Public Views",
        "blogs/urls.py + blogs/views.py:\n  / (newest-first + cat/search)\n  /posts/<id>/ (full article)\n  /about/ (Miya profile page)\n  /accounts/login|logout|reg",
        mine=True, badge="MY CODE · views.py"
    )
    draw_box(
        3.22, 0.25, 2.90, 2.15,
        "Protected Forms & Owner Guard",
        "blogs/forms.py (BlogPostForm):\n  /new_post/ (@login_required):\n    post.owner = request.user\n  /edit_post/<id>/ (@login_req):\n    if post.owner != request.user:\n      return 403.html (HTTP 403)",
        mine=True, badge="MY CODE · Access Guard"
    )

    # Col 3: Data Model & CNBlogs Migration (RED)
    draw_box(
        6.62, 2.75, 2.70, 1.92,
        "BlogPost Model & Admin",
        "blogs/models.py:\n  title (CharField 200)\n  text (TextField)\n  date_added (DateTimeField)\n  owner (ForeignKey -> User)\n  category + source_url",
        mine=True, badge="MY CODE · models.py"
    )
    draw_box(
        6.62, 0.25, 2.70, 2.15,
        "CNBlogs Migration & Tests",
        "seed_miya_blog command:\n  Seeds miya (superuser), kai,\n  and 8 real CNBlogs articles\nblogs/tests.py (4/4 PASS):\n  Automated verification of\n  all Slide 4 access rules",
        mine=True, badge="MY CODE · Seed & Tests"
    )

    # Col 4: Migrated Silence UI (RED)
    draw_box(
        9.82, 0.25, 2.62, 4.42,
        "Migrated CNBlogs Silence UI",
        "blogs/templates/blogs/ (9 HTML):\n  base, index, post_detail,\n  new_post, edit_post, about,\n  login, register, 403\n\nblogs/static/blogs/:\n  style.css (Silence dark/light\n    + 10 color themes a–j)\n  miya_heatmap.js (4-platform\n    GitHub/CNBlogs/Luogu/CF\n    annual activity heatmap)\n\nSticky Miya555 profile card,\ncategory counts & social links",
        mine=True, badge="MY CODE · Silence UI"
    )

    # Arrows
    draw_arrow((2.72, 3.70), (3.20, 3.70), red=True)
    draw_arrow((2.72, 1.35), (3.20, 1.35), red=False)
    draw_arrow((4.67, 2.73), (4.67, 2.42), red=True)
    draw_arrow((6.14, 3.70), (6.60, 3.70), red=True)
    draw_arrow((6.14, 1.35), (6.60, 1.35), red=True)
    draw_arrow((7.97, 2.73), (7.97, 2.42), red=True)
    draw_arrow((9.34, 3.70), (9.80, 3.70), red=True)
    draw_arrow((9.34, 1.35), (9.80, 1.35), red=True)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=240)
    plt.close(fig)


if __name__ == "__main__":
    build_django_architecture(Path(__file__).resolve().parent / "figs" / "fig1_django_arch.png")
    print("SAVED fig1_django_arch.png")
