# Python Programming Course Projects — SZU (Miya Zheng / 郑心而, 2025300053)

This repository archives my coursework projects for **Python Programming** (School of Artificial Intelligence, Shenzhen University).

## Archived Projects

| Archive | Project | Description |
| :--- | :--- | :--- |
| [`project1-numpy-homework.zip`](project1-numpy-homework.zip) | **Project 1 · NumPy Image Encoder** | Pure-NumPy vision transformer / image encoder implementation, verification script, and report. |
| [`project2-visualization.zip`](project2-visualization.zip) | **Project 2 · Iris Classifier Visualization** | 2D decision regions & probability maps, 3D linear decision plane, 3D volumetric probabilities, and Task #4 extensions (3D plane+volume+slice & saved-state replay GIF). |

---

## Reproducing Project 2 (`project2-visualization.zip`)

```bash
# 1. Unzip Project 2
unzip project2-visualization.zip
cd project2-visualization-student

# 2. Install dependencies (Python 3.10+)
python -m pip install -r requirements.txt

# 3. Run core Tasks #1–#3 pipeline (verifies zero unfinished plotting calls)
python main.py --completed

# 4. Run Task #4 extensions (3D combined plane+volume+slice, saved-state replay + GIF, diagnostics)
python extension.py
```

### Generated Outputs (`project2-visualization-student/outputs/`)
- **Task #1 (2D Classifier Comparison)**: `logistic_regions.png`, `logistic_probabilities.png`, `forest_regions.png`, `forest_probabilities.png`
  - Logistic Regression: **91.1%** validation accuracy (41/45)
  - Random Forest (100 trees): **95.6%** validation accuracy (43/45)
- **Task #2 & #3 (3D Binary Geometry)**: `boundary_3d.png`, `probability_3d.png`
  - Binary Logistic Regression on 100 non-setosa flowers: **97.0%** fit accuracy (97/100), plane $-0.6069x_2 + 2.7950x_3 + 2.4374x_4 - 15.9804 = 0$
- **Task #4 (Extensions)**: `extension_3d_combined.png`, `extension_learning_replay.png`, `extension_learning_animation.gif`
