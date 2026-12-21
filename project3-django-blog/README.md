# Project 3 · Miya555 Personal Blog (Django)

**Python Programming · Project 3 Assignment**  
School of Artificial Intelligence, Shenzhen University · Miya Zheng (郑心而, `2025300053`) · Instructor: Prof. Chao Fan (樊超)

A full-stack Django personal blog (`Blog` project + `blogs` app) styled after my CNBlogs **Silence** dark/light theme, featuring a minimalist line-art cat-ear SVG avatar frame, full **2022–2026** 4-platform contribution heatmap, migrated technical articles from [cnblogs.com/Miya555](https://www.cnblogs.com/Miya555), and strict server-side per-post ownership access control.

---

## 1. Quick Start & Local Reproduction

```bash
# 1. Install Django (Python 3.10–3.14)
python -m pip install -r requirements.txt

# 2. Apply SQLite database migrations
python manage.py migrate

# 3. Seed superuser (miya), second demo account (kai), and migrated CNBlogs posts
#    Automatically loads full articles from blogs/data/cnblogs_full.json when present
python manage.py seed_miya_blog

# 4. Run automated access-control & CRUD test suite (4/4 passing)
python manage.py test blogs -v 2

# 5. Start local development server
python manage.py runserver 127.0.0.1:8000
```

Open `http://127.0.0.1:8000/` in your browser (Django Admin: `http://127.0.0.1:8000/admin/`).

### Demo Accounts (created by `seed_miya_blog`)
| Account | Role | Username | Password |
| :--- | :--- | :--- | :--- |
| Author / Superuser | Can publish posts, edit own posts, access `/admin/` | `miya` | `MiyaBlog2026!` |
| Second User | Can publish own posts; **refused (HTTP 403)** when trying to edit `miya`'s posts | `kai` | `KaiDemo2026!` |

---

## 2. Implemented Features & Access Rules

- **Model (`blogs/models.py`)**: `BlogPost(title, text, date_added, owner, category, source_url)` ordered newest-first (`-date_added`). Uses `default=timezone.now` so new posts auto-timestamp while migrated CNBlogs posts keep their original publication dates.
- **Public Reading**: Guests can browse the homepage (`/`), filter by category or keyword, view the About page (`/about/`), and read every full post (`/posts/<id>/`) without signing in.
- **Two Separate Forms (`blogs/forms.py`, `blogs/views.py`)**:
  - `GET/POST /new_post/` (`@login_required`): creates a new `BlogPost` with `post.owner = request.user`.
  - `GET/POST /edit_post/<id>/` (`@login_required`): verifies `post.owner_id == request.user.id` **before** instantiating or processing `BlogPostForm`; non-owners receive **HTTP 403 Forbidden** (`blogs/403.html`) on both `GET` and `POST`.
- **Migrated CNBlogs UI (`blogs/templates/`, `blogs/static/`)**:
  - Dark/light mode toggle and 10 Silence accent themes (`a–j`, persisted in `sessionStorage`).
  - Minimalist line-art cat-ear SVG avatar frame synced to the active theme color.
  - Full 2022–2026 interactive 4-platform contribution heatmap (`GitHub × CNBlogs × Luogu × Codeforces`) with Sunday–Saturday rows matching GitHub's native grid.
- **Data & Report**:
  - `blogs/data/cnblogs_full.json`: archived CNBlogs article bodies loaded automatically by `seed_miya_blog`.
  - `import_cnblogs.py` / `sync_github_heatmap.py`: optional refresh scripts to re-sync CNBlogs text and 2026 GitHub contribution levels.
  - `report/`: SZU Overleaf XeLaTeX report source (`main.tex`), architecture diagram generator (`generate_arch_fig.py`), and evidence screenshots.
