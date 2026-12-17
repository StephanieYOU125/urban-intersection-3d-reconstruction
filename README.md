# Urban Intersection 3D Reconstruction

**Vision-Based 3D Reconstruction for Traffic Safety and Occlusion Analysis**

Author: Stephanie YOU

## 1. Project Overview

This project reconstructs a real-world urban intersection in Taipei, Taiwan, using Structure from Motion (SfM) and COLMAP.

The long-term objective is to investigate how reconstructed urban environments can support traffic safety analysis, visibility assessment, and occlusion-aware pedestrian trajectory prediction.

## 2. Study Site

Zhongxiao East Road × Dunhua South Road, Taipei, Taiwan.

## 3. Methodology

- Video acquisition
- Image extraction using FFmpeg
- Feature extraction and matching
- Structure from Motion
- Camera pose estimation
- Sparse point cloud reconstruction
- Geometric quality assessment

## 4. Reconstruction Results

The 3D structure of an urban intersection in Taipei was
reconstructed from video frames using COLMAP's
Structure-from-Motion (SfM) pipeline.

### 4.1 3D Reconstruction Overview

The following animation presents a 360° rotating view of
the reconstructed sparse point cloud, illustrating the
spatial layout of the intersection, surrounding buildings,
and road infrastructure.

<p align="center">
  <img width="800" alt="360-degree rotation of the reconstructed intersection" src="https://github.com/user-attachments/assets/f1f55b4b-06b9-4433-9c60-8ab1502f18db" />
</p>

<p align="center">
  <em>Figure 1. 360° visualization of the reconstructed urban intersection.</em>
</p>

### 4.2 Reconstruction Summary

| Metric | Result |
|---|---:|
| Registered images | 822 |
| Reconstructed 3D points | 340,985 |
| Mean reprojection error | 0.9553 px |
| Maximum reprojection error | 3.9364 px |
| Image resolution | 3840 × 2160 |
| Camera model | SIMPLE_RADIAL |
| Reconstruction method | Structure-from-Motion (SfM) |
| Software | COLMAP |

### 4.3 Sparse Point Cloud Reconstruction

A total of 340,985 sparse 3D points were reconstructed
through feature matching, triangulation, and bundle
adjustment.

The resulting point cloud captures the spatial structure
of the intersection, including building facades, road
surfaces, and roadside infrastructure.

<p align="center">
  <img width="850" alt="Sparse 3D point cloud reconstruction" src="https://github.com/user-attachments/assets/653924b6-57c6-43cb-86e8-c496ff38321d" />
</p>

<p align="center">
  <em>Figure 2. Sparse 3D point cloud reconstructed using COLMAP.</em>
</p>

### 4.4 Camera Pose and Spatial Coverage

Camera poses were estimated for 822 registered images.

The spatial distribution of the recovered camera centers
provides an overview of the image acquisition paths and
viewpoint coverage across the intersection.

<p align="center">
  <img width="850" alt="Camera positions and spatial coverage" src="https://github.com/user-attachments/assets/9c24e6d4-6e87-4cec-87bc-34d7b96141fe" />
</p>

<p align="center">
  <em>Figure 3. Estimated camera positions and top-down projection of the reconstructed scene.</em>
</p>

### 4.5 Reconstruction Quality Assessment

Reconstruction quality was evaluated using reprojection
error, which measures the image-space discrepancy between
observed feature locations and projected 3D points.

The mean reprojection error was approximately 0.96 pixels,
indicating subpixel average reprojection residuals.

The following figure illustrates the distribution of
reprojection errors and the influence of different
filtering thresholds on point retention.

<p align="center">
  <img width="850" alt="Reprojection error distribution and reconstruction quality assessment" src="https://github.com/user-attachments/assets/8fb9fa95-f639-454e-a090-fca5ab29070b" />
</p>

<p align="center">
  <em>Figure 4. Reprojection error distribution and point filtering analysis.</em>
</p>

> **Note:** Reprojection error measures internal geometric
> consistency in image space. Absolute spatial accuracy
> and metric-scale accuracy have not yet been validated
> using ground control points.

### 4.6 Visualization Details

- The outermost 1.5% of points were excluded from the
  static point cloud visualization for clarity.
- The rotating animation uses 180,000 sampled 3D points.
- The animation consists of 60 frames over 6 seconds.
- The top-down view was estimated from the camera
  center distribution.
- All visualizations were generated from the reconstructed
  COLMAP model.

Visualization script:
[`scripts/visualize_reconstruction.py`](scripts/visualize_reconstruction.py)


## 5. Limitations

- Sparse reconstruction does not provide complete surface geometry.
- Metric scale and absolute spatial accuracy require independent validation.
- Moving vehicles and pedestrians may affect reconstruction quality.
- Dense reconstruction remains unfinished.

## 6. Future Research

- Metric-scale reconstruction
- Dense point cloud and surface reconstruction
- Driver-view visibility analysis
- Ray casting and occlusion assessment
- Occlusion-aware pedestrian prediction
- Risk-aware autonomous driving


## 7. Project Status

Last updated: December 17, 2026

### Completed

- [x] Video frame extraction
- [x] Feature extraction and matching
- [x] Sparse 3D reconstruction using COLMAP
- [x] Camera pose estimation and recovery
- [x] Sparse point cloud visualization
- [x] Camera coverage analysis
- [x] Reprojection error analysis
- [x] 360° point cloud animation
- [x] Dense reconstruction workspace preparation

### Planned Extensions

- [ ] Depth map estimation using Multi-View Stereo (MVS)
- [ ] Dense point cloud fusion
- [ ] 3D visibility and occlusion analysis

## 8. Reproducibility

### Requirements

- Python 3
- COLMAP
- FFmpeg
- NumPy
- Matplotlib
- Pillow

### Installation

```bash
pip install numpy matplotlib pillow
```

### Reconstruction Workflow

| Script | Description |
|---|---|
| `scripts/extract_frames.sh` | Extract video frames using FFmpeg |
| `scripts/run_colmap.sh` | Run the COLMAP reconstruction pipeline |
| `scripts/visualize_reconstruction.py` | Generate visualizations and reconstruction metrics |

### Visualization

Prepare a COLMAP sparse model directory containing
`points3D.txt` and `images.bin` from the same reconstruction.

```bash
python3 scripts/visualize_reconstruction.py \
  --model-dir /path/to/sparse/model \
  --outdir outputs/visualizations
```

### Generated Outputs

| File | Description |
|---|---|
| `01_sparse_reconstruction.png` | Sparse point cloud visualization |
| `02_camera_coverage.png` | Camera position distribution |
| `03_reconstruction_quality.png` | Reconstruction quality assessment |
| `04_pointcloud_rotation.gif` | 360° point cloud animation |
| `reconstruction_metrics.json` | Quantitative reconstruction metrics |

### Data Availability

Raw video recordings, extracted images, and reconstruction
databases are excluded from this repository due to privacy
considerations and storage requirements.
