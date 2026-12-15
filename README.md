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

## 4. Preliminary Results

A total of 340,985 sparse 3D points were reconstructed.

| Quality setting | Reprojection error | Minimum track length | Retained points |
|---|---|---|---|
| Relaxed | ≤ 4 px | 2 | 340,985 (100%) |
| Default | ≤ 2 px | 3 | 297,773 (87.33%) |
| Strict | ≤ 1 px | 5 | 76,651 (22.48%) |

These experimental thresholds illustrate the trade-off between point cloud retention and geometric consistency.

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

Sparse reconstruction and preliminary quality assessment completed. Reproducibility documentation and further geometric validation are in progress.

## Reconstruction Results
<img width="750" height="595" alt="截圖 2026-12-15 下午2 53 07" src="https://github.com/user-attachments/assets/dfc728df-c4e2-493b-a4eb-98ce14e611a7" />
<img width="753" height="597" alt="截圖 2026-12-15 下午2 54 45" src="https://github.com/user-attachments/assets/ef6cf1da-76ad-4b7a-9330-32dd9beaca63" />
<img width="753" height="598" alt="截圖 2026-12-15 下午2 55 27" src="https://github.com/user-attachments/assets/69a579e3-ecbc-479e-b50a-1e0db39962f8" />


Sparse 3D reconstruction of the intersection in Taipei.


Current Status
Last updated: December 15, 2026

* [x]	Video frame extraction
* [x]	Sparse 3D reconstruction using COLMAP
* [x]	Recovery of camera parameters and sparse point cloud
* [x]	Dense reconstruction workspace preparation
* [ ]	Depth map estimation
* [ ]	Dense point cloud fusion
* [ ]	3D visibility and occlusion analysis

The existing reconstruction data and intermediate results are preserved on an external hard drive. This project will serve as a foundation for future research on urban 3D reconstruction and pedestrian safety.


