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
<img width="900" height="630" alt="04_pointcloud_rotation" src="https://github.com/user-attachments/assets/f1f55b4b-06b9-4433-9c60-8ab1502f18db" />
<img width="1800" height="975" alt="03_reconstruction_quality" src="https://github.com/user-attachments/assets/8fb9fa95-f639-454e-a090-fca5ab29070b" />
<img width="1650" height="1080" alt="02_camera_coverage" src="https://github.com/user-attachments/assets/9c24e6d4-6e87-4cec-87bc-34d7b96141fe" />
<img width="1650" height="1080" alt="01_sparse_reconstruction" src="https://github.com/user-attachments/assets/653924b6-57c6-43cb-86e8-c496ff38321d" />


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


