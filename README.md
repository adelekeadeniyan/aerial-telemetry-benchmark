# Cross-Paradigm Lightweight Object Detection & Aerial Telemetry Benchmark

An open-source benchmark evaluating lightweight detector topologies on the **VisDrone-DET2019 Dataset** across **YOLO11n, YOLOv10n, YOLOv9t, YOLOv8n, and RT-DETR-l**.

## 🌐 Open Science Dataset & Weights Checkpoint Artifacts
To ensure complete transparency and peer-review reproducibility, we have archived our exact configurations, weight parameters, and logs on Zenodo:
- **Zenodo Repository Artifact Archive:** [![Zenodo DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24958333.svg)](https://zenodo.org/records/24958333)
- **Direct Checkpoint Download URL:** [https://zenodo.org/records/24958333](https://zenodo.org/records/24958333)

## 📊 Benchmark Baseline Results

| Model | Precision (B) | Recall (B) | mAP50 (B) | mAP50-95 (B) |
|---|---|---|---|---|
| **RT-DETR-l** | 0.6305 | 0.5760 | 0.5680 | 0.3527 |
| **YOLO11n** | 0.5660 | 0.4343 | 0.4498 | 0.2640 |
| **YOLOv10n** | 0.5606 | 0.4325 | 0.4481 | 0.2638 |
| **YOLOv9t** | 0.5590 | 0.4173 | 0.4432 | 0.2612 |
| **YOLOv8n** | 0.5486 | 0.4168 | 0.4347 | 0.2542 |

## 📂 Repository Directory Layout
- `/configs`: Dynamic dataset configurations (`VisDrone_Local.yaml`).
- `/logs`: Raw epoch-by-epoch training logs.
- `/metrics`: Combined comparative outcomes & LaTeX table codes.
- `/utils`: Helper installation functions.

## 🚀 Step-by-Step Reproducibility

### 1. Installation
```bash
git clone https://github.com/{GITHUB_USERNAME}/{GITHUB_REPO}.git
cd {GITHUB_REPO}
pip install ultralytics sahi onnx timm pandas
```

### 2. Prepare Dataset
```bash
python utils/setup_dataset.py
```

### 3. Training & Validation Run
```python
from ultralytics import YOLO

# Initialize model architecture
model = YOLO("yolo11n.pt")

# Execute local training run
results = model.train(
    data="configs/VisDrone_Local.yaml",
    epochs=50,
    imgsz=1024,
    batch=16,
    device=0,
    seed=42
)
```
