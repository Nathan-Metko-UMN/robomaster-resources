# Visual-Group-Training: vision group newcomer course, Ubuntu VM to YOLOv8 and RV1126

<!-- source: https://github.com/flairziv/Visual-Group-Training -->
<!-- section: vision/tutorials -->
<!-- about: Vision newcomer training documents covering an Ubuntu VM, MATLAB camera calibration, YOLOv8 for RoboMaster and RV1126 NPU tool setup. -->

Training documents for new vision group members: three PDFs on an Ubuntu virtual machine, MATLAB camera calibration and YOLOv8 detection for RoboMaster, plus a Markdown guide to set up RV1126 NPU deployment tools. It holds documents only, with no source code. The README folder name "FosuRMTraning" hints at a team called Fosu RM.

[Repository](https://github.com/flairziv/Visual-Group-Training) · license: not stated · last change 2026-05-24

## What you need

- VMware Workstation or VMware Player
- Ubuntu system image (version not stated in the README)
- MATLAB with Computer Vision Toolbox
- Python 3.8+
- PyTorch
- Camera and a calibration board or printed pattern
- Basic Linux command line knowledge
- Advanced part: Miniconda, rknn-toolkit v1.7.5 (RKNPU1 toolchain)
- Advanced part: clash-verge proxy with mihomo core v1.19+

## Build and run

1. Read `VMware_Ubuntu_Visual_Project_Template.pdf`, install VMware, create an Ubuntu virtual machine and set up the development tools.
2. Read `MATLAB_Camera_Calibration_Training.pdf`, then use the MATLAB calibration toolbox to find camera intrinsics and extrinsics, correct distortion and check accuracy.
3. Read `YOLOv8_RoboMaster_Training.pdf`, set up a Python deep learning environment, prepare a RoboMaster dataset, then train and deploy a YOLOv8 model.
4. Optional: follow `rv1126_env_setup.md` to install Miniconda, the proxy and rknn-toolkit v1.7.5, then complete its 7-step verification checklist before quantizing a model.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/flairziv/Visual-Group-Training/blob/main/README.md) | Course outline, prerequisites, learning order, progress checklist and links to official documentation |
| [`VMware_Ubuntu_Visual_Project_Template.pdf`](https://github.com/flairziv/Visual-Group-Training/blob/main/VMware_Ubuntu_Visual_Project_Template.pdf) | VMware and Ubuntu setup and the project template |
| [`MATLAB_Camera_Calibration_Training.pdf`](https://github.com/flairziv/Visual-Group-Training/blob/main/MATLAB_Camera_Calibration_Training.pdf) | Camera calibration with the MATLAB toolbox |
| [`YOLOv8_RoboMaster_Training.pdf`](https://github.com/flairziv/Visual-Group-Training/blob/main/YOLOv8_RoboMaster_Training.pdf) | YOLOv8 object detection training for RoboMaster |
| [`rv1126_env_setup.md`](https://github.com/flairziv/Visual-Group-Training/blob/main/rv1126_env_setup.md) | Advanced guide: Miniconda, proxy and rknn-toolkit v1.7.5 setup for the RV1126 NPU |

## Good to know

- This note is based on the README and file list only. The contents of the PDFs and of `rv1126_env_setup.md` were not read, so their depth and quality are unknown.
- The repository has no code, dataset or trained model. The README says large files are in GitHub Releases and uses `vision-env-v1.zip` (v1.0.0) as an example; whether that file exists was not checked.
- The README's clone and release links use the name `flairziv/Newcomer-training`, not the current `Visual-Group-Training`. If a link fails, look under the current repository name.
- The README says Git LFS downloads the release files during a clone. Git LFS does not fetch GitHub Release attachments, so download them from the Releases page.
- The RV1126 guide uses rknn-toolkit v1, for RKNPU1 chips. It prepares the environment for model quantization; the README does not describe a finished deployment.
- The setup includes a Tsinghua mirror for conda and pip and a clash-verge proxy. These serve users in China; a US team can probably use the default package sources and skip the proxy.
- The README gives no detection accuracy, frame rate, calibration error or camera model.
- No license is stated. Ask the author before redistributing or translating the documents.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
