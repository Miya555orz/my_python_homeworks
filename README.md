# Python Programming Course Projects — SZU (Miya Zheng / 郑心而, 2025300053)

This repository archives my coursework projects for **Python Programming** (School of Artificial Intelligence, Shenzhen University, Instructor: Prof. Chao Fan / 樊超).

## Archived Projects

| Archive | Project | Description |
| :--- | :--- | :--- |
| [`project1-numpy-homework.zip`](project1-numpy-homework.zip) | **Project 1 · NumPy Image Encoder** | Pure-NumPy Vision Transformer image encoder, verification script, and report. |
| [`project2-visualization.zip`](project2-visualization.zip) | **Project 2 · Iris Classifier Visualization** | 2D decision regions & probability maps, 3D linear decision plane, 3D volumetric probabilities, and Task #4 extensions (3D plane+volume+slice & saved-state replay GIF). |
| [`project4-multimodal-retrieval.zip`](project4-multimodal-retrieval.zip) | **Final Project · Multimodal Image-Text Retrieval** | Offline NumPy OpenCLIP dual-tower retrieval (45 NumPy exercises), SHA-256 atomic NPZ gallery index, FastAPI bidirectional web app with heuristic low-confidence alert & stage latency telemetry, Matplotlib score chart, and SZU Overleaf report. |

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

- **Teacher FP32 parity**: exact BPE tokens, max abs error `4.13e-7` (image) / `2.76e-7` (text), symmetric CLIP loss `1.2922e-5`, **10/10** curated retrieval cases.
- **Self-curated CC0 gallery (7 photos)**: **7/7** short-text R@1, **7/7** perturbed-image R@1; heuristic low-confidence alert flags 3/3 OOD negatives with 0/14 false alerts on the 17 evaluated report queries.
