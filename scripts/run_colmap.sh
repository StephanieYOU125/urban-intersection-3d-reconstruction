#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
IMAGE_PATH="$PROJECT_ROOT/data/images_all"
DB_PATH="$PROJECT_ROOT/outputs/database.db"
SPARSE_PATH="$PROJECT_ROOT/outputs/sparse"
DENSE_PATH="$PROJECT_ROOT/outputs/dense"

mkdir -p "$SPARSE_PATH"
mkdir -p "$DENSE_PATH"

echo "===== STEP 1: Feature Extraction ====="
colmap feature_extractor \
  --database_path "$DB_PATH" \
  --image_path "$IMAGE_PATH" \
  --ImageReader.single_camera 1 \
  --ImageReader.camera_model PINHOLE

echo "===== STEP 2: Sequential Matching ====="
colmap sequential_matcher \
  --database_path "$DB_PATH"

echo "===== STEP 3: Sparse Reconstruction ====="
colmap mapper \
  --database_path "$DB_PATH" \
  --image_path "$IMAGE_PATH" \
  --output_path "$SPARSE_PATH"

echo "===== STEP 4: Image Undistorter ====="
colmap image_undistorter \
  --image_path "$IMAGE_PATH" \
  --input_path "$SPARSE_PATH/0" \
  --output_path "$DENSE_PATH" \
  --output_type COLMAP

echo "===== STEP 5: Patch Match Stereo ====="
colmap patch_match_stereo \
  --workspace_path "$DENSE_PATH" \
  --workspace_format COLMAP \
  --PatchMatchStereo.geom_consistency true

echo "===== STEP 6: Stereo Fusion ====="
colmap stereo_fusion \
  --workspace_path "$DENSE_PATH" \
  --workspace_format COLMAP \
  --input_type geometric \
  --output_path "$DENSE_PATH/fused.ply"

echo "===== DONE ====="
echo "Point cloud saved to outputs/dense/fused.ply"

