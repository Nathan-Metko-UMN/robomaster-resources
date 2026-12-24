# FoundationPose: 6D pose estimation and tracking of new objects

<!-- source: https://github.com/NVlabs/FoundationPose -->
<!-- section: vision/engineer-vision -->
<!-- about: Known problems and fixes from the issue threads of NVlabs/FoundationPose. -->

Official code for the CVPR 2024 paper. Estimates and tracks 6D pose from a CAD model or a few reference images, with no fine-tuning. Weights, demo data and a Docker image are linked. No. 1 on the BOP model-based novel-object leaderboard as of March 2024.

[Repository](https://github.com/NVlabs/FoundationPose) · Python · license: see repository · last change 2026-04-29

## Known problems and fixes

- **Pose is totally wrong on your own object recorded with a RealSense D435i** The mesh must be in meters, not mm: trimesh mesh.apply_scale(0.001), or scale by 0.001 in MeshLab or Blender. RGB and depth frames must also be aligned (librealsense align-depth2color.py). BOP YCB-V meshes are in mm, the original YCB-V set is in meters. ([issue 44](https://github.com/NVlabs/FoundationPose/issues/44))
- **Stock Dockerfile (cudagl:11.3.0-devel) does not support RTX 4090** Use FROM nvidia/cuda:12.1.0-devel-ubuntu20.04, install torch==2.1.0+cu121 torchvision==0.16.0+cu121 torchaudio==2.1.0 from the cu121 index, and change c++14 to c++17 in nvcc_flags and c_flags of bundlesdf/mycuda/setup.py. The poster then ran run_demo.py and run_nerf.py. ([issue 27](https://github.com/NVlabs/FoundationPose/issues/27))
- **build_all_conda.sh fails to build on WSL2 with CUDA 12.6, RTX 4060; requirements.txt installs torch 2.0.0+cu118** The poster fixed it by replacing z_in_out.type() with z_in_out.scalar_type() in the AT_DISPATCH_FLOATING_TYPES calls in common.cu. Another user advises matching the torch build to the system CUDA. One with matching 11.8 fixed it by editing bundlesdf/mycuda/setup.py as in issue 346. ([issue 348](https://github.com/NVlabs/FoundationPose/issues/348))
- **run_demo.py: AttributeError: 'NoneType' object has no attribute 'cluster_poses'** The mycpp module did not load. Its CMakeCache.txt came from a build at a different path (host versus /workspace in Docker). Mount the local repo into the container and rebuild with build_all.sh there. The poster confirmed this solved it. ([issue 89](https://github.com/NVlabs/FoundationPose/issues/89))
- **No pose with a live RealSense D455; what depth format is expected, and how do you check it?** Depth is a uint16 PNG in millimeters. Set debug to 3 to save PLY point clouds in the debug folder, then load them beside the CAD model. A common fault is a CAD model 1000 times too large. Draw a mask for your own first frame. The poster did not confirm a fix. ([issue 25](https://github.com/NVlabs/FoundationPose/issues/25))
- **get_mask: AttributeError: 'NoneType' object has no attribute 'shape' when running a custom object** The mask file was not read. It must be a .png (the poster had .jpg, and changing that cleared the error), and its name must match the first RGB frame. Tracking was still poor afterwards; the author suspected wrong depth. ([issue 83](https://github.com/NVlabs/FoundationPose/issues/83))
- **About 15 mm centroid error against ground truth with an Intel D435** The author blamed a poor depth point cloud (check scene_raw.ply in the debug folder) and a plain white CAD model, which leaves symmetry ambiguity. Use a better RGBD camera and color the model like the real part. Better lighting helped, but 349 of 452 poses were still over 5 mm off. ([issue 279](https://github.com/NVlabs/FoundationPose/issues/279))
- **Can the model be quantized to FP16 or INT8 for speed?** One user reports FP16 keeps accuracy and cuts latency by almost half, while INT8 loses a lot of accuracy. They suggest TensorRT. Another user saw no speedup from calling half() on the weights, and ONNX export failed on aten::unflatten with opsets 11 to 18, with no fix posted. ([issue 298](https://github.com/NVlabs/FoundationPose/issues/298))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
