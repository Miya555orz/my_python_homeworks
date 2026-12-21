# Python Programming Course Projects — SZU (Miya Zheng / 郑心而, 2025300053)

This repository archives all four coursework projects for **Python Programming** (School of Artificial Intelligence, Shenzhen University, Instructor: Prof. Chao Fan / 樊超).

## Archived Projects

| Archive / Folder | Project | Description |
| :--- | :--- | :--- |
| [`project1-numpy-homework.zip`](project1-numpy-homework.zip) | **Project 1 · NumPy Image Encoder** | Pure-NumPy Vision Transformer image encoder, verification script, and report. |
| [`project2-visualization.zip`](project2-visualization.zip) | **Project 2 · Iris Classifier Visualization** | 2D decision regions & probability maps, 3D linear decision plane, 3D volumetric probabilities, and Task #4 extensions. |
| [`project3-django-blog/`](project3-django-blog/) · [`project3-django-blog.zip`](project3-django-blog.zip) | **Project 3 · Personal Blog (Django)** | Full-stack Django `Blog` (`blogs` app, `BlogPost` model, separate New/Edit forms, HTTP 403 ownership guard), migrated CNBlogs Silence dark/light theme, cat-ear SVG avatar frame, full **2022–2026** 4-platform contribution heatmap, 8 full-text CNBlogs articles, automated access-control tests (4/4 pass), and SZU Overleaf report. *(Direct browsable folder + downloadable zip.)* |
| [`project4-multimodal-retrieval.zip`](project4-multimodal-retrieval.zip) | **Final Project · Multimodal Image-Text Retrieval** | Offline NumPy OpenCLIP dual-tower retrieval (45 NumPy exercises), SHA-256 atomic NPZ gallery index, FastAPI bidirectional web app with heuristic low-confidence alert & stage latency telemetry, Matplotlib score chart, and SZU Overleaf report. |

---

## Reproducing Project 3 (`project3-django-blog/`)

```bash
cd project3-django-blog
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_miya_blog      # loads all 8 full-text CNBlogs articles from blogs/data/cnblogs_full.json
python manage.py test blogs -v 2     # verifies all 4 access-control rules (4/4 PASS)
python manage.py runserver 127.0.0.1:8000
```

- Demo accounts created by `seed_miya_blog`: `miya` / `MiyaBlog2026!` (superuser / post owner) and `kai` / `KaiDemo2026!` (second user — receives **HTTP 403 Forbidden** when attempting to edit `miya`'s posts).

---

## Reproducing Project 2 (`project2-visualization.zip`)

```bash
unzip project2-visualization.zip
cd project2-visualization-student
python -m pip install -r requirements.txt
python main.py --completed
python extension.py
```

---

## Reproducing Final Project (`project4-multimodal-retrieval.zip`)

Large course assets (`openclip.npz`, `data.csv`, and course demo images) exceed GitHub's single-file limit and are restored from the official course student ZIP via `restore_course_assets.py` (with SHA-256 verification):

```bash
unzip project4-multimodal-retrieval.zip
cd project4-multimodal-student
python restore_course_assets.py "path/to/project4-学生版.zip"
python -m pip install -r requirements-web.txt
python -B test.py --check
python -B evaluate.py
python -B generate_report_figures.py
python -B -m uvicorn app:app --host 127.0.0.1 --port 8000
```
