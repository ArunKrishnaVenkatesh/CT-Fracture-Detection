# 🦴 Pelvic CT Fracture Detection Toolkit

[![Python](https://img.shields.io/badge/Python-3.8%2![License: MIT](https://img.shields.io/badge/License-MIT-yellow![NIfTI](https://img.shields.io/badge/Format-NIfTI**Comprehensive Python toolkit for pelvic CT analysis, bone segmentation, and automated fracture detection using NIfTI volumes.** Features advanced contrast enhancement pipelines, 3D visualization, and heuristic fracture candidate identification.[1]

## 🚀 Quick Start

```bash
# Clone & install
git clone https://github.com/yourusername/pelvic-fracture-detection.git
cd pelvic-fracture-detection

# Create environment
conda create -n pelvic_ct python=3.10
conda activate pelvic_ct

# Install dependencies
pip install -r requirements.txt
```

## ✨ Key Features

- **📊 NIfTI Volume Visualization**: Grid slice browsing, MIP projections (axial/coronal/sagittal), 3D/4D volume stacking
- **🎨 Advanced Contrast Enhancement**: 6+ techniques (CLAHE, windowing, homomorphic filtering, unsharp masking) with automated combination testing
- **🦴 3D Bone Segmentation**: Bone-windowing → CLAHE → denoising → morphological cleanup pipeline[1]
- **🔍 Fracture Candidate Detection**: Inverted intensity analysis within bone masks + connected component labeling[1]
- **📈 Quantitative Metrics**: SNR/SSIM evaluation of enhancement pipelines, region statistics extraction
- **💾 NIfTI I/O**: Automatic saving of labeled fracture maps with preserved affine transforms[1]

## 🛠 Installation

| Package | Purpose | Version |
|---------|---------|---------|
| `nibabel` | NIfTI reading/writing | ✓ 5.3.2[1] |
| `numpy` | Array operations | ✓ 2.1.3[1] |
| `matplotlib` | 2D visualization | ✓ 3.10.0[1] |
| `opencv-python` | CLAHE, image processing | ✓ 4.12.0[1] |
| `scikit-image` | Segmentation, morphology | Latest |
| `scipy` | Filtering, labeling | Latest |
| `vedo`/`vtk` | 3D visualization | ✓ 2025.5.4[1] |

```bash
pip install nibabel numpy matplotlib opencv-python scikit-image scipy vedo vtk
```

## 📁 Dataset Structure

```
DATASET/
├── 001/, 002/, 004/          # Subject folders
│   ├── *.nii                 # Individual bone volumes (ilium, sacrum, etc.)
│   └── masks/                # Optional ground truth
└── combined/                 # Multi-part pelvis volumes
    ├── 1combined_pelvis_parts.nii
    ├── 2combined_pelvis_parts.nii
    └── ..._fractures_labeled.nii  # Auto-generated outputs
```

**Expected volume shapes**: `(X, Y, Z)` or `(X, Y, Z, N)` where all files in folder match.[1]

## 🎮 Usage Examples

### 1. **Slice Grid Visualization**
Browse all slices of any NIfTI volume in configurable grids.

```python
# Auto-generates 10-col grids for each .nii file
python visualize_slices.py --folder DATASET/004
```
**Output**: Complete axial slice coverage with automatic subplot sizing[1]

### 2. **Multi-Volume MIP Projections**
Stack → sum → project across 3 anatomical planes.

```python
python mip_projections.py --folder DATASET/004
```
```
Axial (Top) | Coronal (Front) | Sagittal (Side)
```
**Enhanced with CLAHE + Homomorphic filtering** for optimal bone contrast[1]

### 3. **Contrast Pipeline Explorer**
Tests **all combinations** (1-3 filters) of 6 enhancement methods with SNR/SSIM metrics.

```python
python contrast_explorer.py --folder DATASET/004
```
```
Original | clahe | window->unsharp | linear->hist_eq | ...
SNR: - dB | 12.4 | 15.2 dB | 14.8 dB | ...
```

### 4. **End-to-End Fracture Pipeline**
Bone segmentation → fracture detection → labeled NIfTI output.

```python
python fracture_detection.py --input combined/5combined_pelvis_parts.nii
```
```
✅ Processing: 5combined_pelvis_parts.nii
✅ Detected: 18 fracture regions
💾 Saved: 5combined_pelvis_parts_fractures_labeled.nii
```

**Pipeline**:
```
CT Volume → Bone Window (300/1200) → CLAHE → Homomorphic → Median Filter
          ↓
     Bone Mask → Inverted Intensity → Threshold → Label Fractures
```

### 5. **Batch Processing**
```python
python batch_fracture.py --folder DATASET/002  # Processes all .nii files
```

## 🖼️ Sample Outputs

**Fracture Overlay** (middle axial slice):
```
[CT grayscale] + [Jet colormap fractures, α=0.5]
```
**MIP Tri-view**: Clean bone structure projection across all planes[1]

**Enhancement Grid**: 20+ pipeline comparisons ranked by SNR/SSIM[1]

## ⚙️ Configuration

| Parameter | Default | Purpose |
|-----------|---------|---------|
| `bone_window_center` | 300 HU | CT bone window center |
| `bone_window_width` | 1200 HU | CT bone window width |
| `fracture_threshold` | 0.15 | Inverted bone intensity cutoff |
| `min_bone_size` | 1000 voxels | Remove small bone objects |
| `min_fracture_size` | 50 voxels | Remove noise candidates |
| `clahe_clip_limit` | 3.2 | Local contrast enhancement |

**Tune these** based on your CT protocol (kVp, slice thickness, reconstruction kernel).[1]

## 🔬 Pipeline Details

```
1. PREPROCESSING
   ├── Bone windowing: clip(-450, 750) → normalize [0,1]
   ├── CLAHE: slice-wise adaptive histogram eq. (clip=0.01)
   ├── Homomorphic filtering: log → Gaussian → high-pass
   └── 3D median: morphology.ball(2)

2. SEGMENTATION
   ├── Bone: threshold(0.3) → remove_small_objects → closing
   └── Fractures: invert_bone → threshold(0.15) → label

3. POSTPROCESSING
   ├── Connected components → solidity filtering
   └── Save labeled NIfTI (uint16)
```

## 📊 Performance Notes

- **Detection**: Identifies 15-500+ candidates per volume depending on fracture burden[1]
- **Speed**: ~30-60s per volume (CPU, CLAHE slice-wise bottleneck)
- **Memory**: 3-8GB for typical 512×512×300 pelvis volumes
- **Validation**: Heuristic prototype - requires clinical ground truth for supervised training

## 🤝 Contributing

1. Fork & clone
2. Create feature branch (`git checkout -b feature/amazing-fracture-feature`)
3. Add your improvements
4. Test on sample data
5. Submit PR with results!

**Priority**: GPU-accelerated CLAHE, nnU-Net integration, fracture classification head.

## ⚠️ Disclaimer

**Research prototype only.** Not for clinical diagnosis. Always validate outputs against radiology reports. Respects dataset licensing - use only with appropriate permissions.[1]

## 📚 References

- NIfTI format: [nifti.nimh.nih.gov](https://nifti.nimh.nih.gov/)
- Bone CT windowing: Standard radiology practice (300/1200 HU)
- CLAHE: Zuiderveld, K. (1994). "Contrast Limited Adaptive Histogram Equalization"

***

<div align="center">
Built with ❤️ for medical imaging research | Questions? Open an issue!
</div>

[1](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/53980997/8b4379d2-fb14-4881-a254-b2a681414cac/paste.txt)
