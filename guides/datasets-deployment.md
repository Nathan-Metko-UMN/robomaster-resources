# Datasets, training and deployment

[Home](../README.md) › [Guides](README.md)

**In short:** Many teams train a small YOLO (a fast object detector) to find the four corners of an armor plate, because plain boxes make distance hard to estimate<sup>[1](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models) [2](https://bbs.robomaster.com/wiki/34959/18496) [3](https://github.com/xinyang-go/LabelRoboMaster)</sup>. Start with YOLOv8n-pose or YOLO11n-pose, an open dataset, and images from your own robot's camera<sup>[4](https://github.com/alectimison-maker/Yolo_RM) [5](https://bbs.robomaster.com/article/9097)</sup>. Run the model with OpenVINO on Intel computers or TensorRT on NVIDIA ones<sup>[6](https://bbs.robomaster.com/article/1942761)</sup>. Spend most of your time on data: teams blame narrow datasets for weak results at venues and on real video<sup>[7](https://bbs.robomaster.com/wiki/80217595/1980723) [8](https://github.com/Yangyoung2019/FLY316-customYOLOV8-26RM)</sup>.

## Build the dataset first

1. **Download open data.** Start with the [rmcv armor set](https://huggingface.co/datasets/rmcv/armor): about 9,100 images with four corners per plate, 5,635 of them for research use only. Yolo_RM has 16,753 raw images, only some with corner labels, but states no license, so ask the author first<sup>[4](https://github.com/alectimison-maker/Yolo_RM)</sup>. More sets: [Datasets and trained models](../compare/datasets-models.md).
2. **Record your own.** Use your robot's camera, match exposure, and field-like backgrounds<sup>[9](https://bbs.robomaster.com/wiki/4577/8823)</sup>.
3. **Set labeling rules.** Mark the four corners in the same order in every image<sup>[9](https://bbs.robomaster.com/wiki/4577/8823)</sup>. One standard skips plates that are 30% or more hidden<sup>[10](https://github.com/Astropiper/LabelRoboMaster)</sup>.
4. **Let a model label first, then correct by hand.** Use an open model, or train one on 100 to 200 hand-labeled images<sup>[11](https://github.com/zz17360039377-sys/armor-ulm) [12](https://github.com/elevenjiang1/RoboMaster2020-OnePointFive)</sup>.
5. **Delete bad images.** RobotPilots (Shenzhen University) kept about 14,000 of over 30,000 images for its energy rune (rotating target) model<sup>[13](https://github.com/SZURPVision/RuneDetectionModel)</sup>.
6. **Add images with no target,** such as lamps, reflective strips, and empty field scenes. They cut false detections<sup>[14](https://github.com/Kielas520/K-Vision) [15](../translations/vision/dart-drone-vision/scut-anti-drone-algorithm-2026/scut-anti-drone-algorithm-2026.pdf)</sup>.
7. **Hold back whole recordings for validation.** Near-identical frames in both training and validation sets inflate scores<sup>[16](https://bbs.robomaster.com/article/1972431) [17](https://github.com/ShiinaMahiur/rm_evaluation_cjl)</sup>.

**How many images?** HERO (HIT Weihai) used 2,000 to 3,000 in 2022. Larger armor sets hold 15,000 to 20,500<sup>[9](https://bbs.robomaster.com/wiki/4577/8823) [18](https://github.com/broalantaps/RobotDetectionModel) [19](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023)</sup>.

**New for 2027:** the hit face of the armor is a dot-matrix screen, so older photos will not match; its patterns will be published later ([ARC specification, page 10](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=10)). Beihang's converter pastes new art onto old photos, but it shipped with placeholder art, and its authors still advise adding real labeled images<sup>[20](https://bbs.robomaster.com/article/1985797)</sup>. Check the current manual before labeling.

## Train with these settings

- **First run:** 640 input, batch 16, AdamW optimizer, 250 epochs (passes through the data). RobotPilots used these in 2026<sup>[1](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models)</sup>.
- **Which version to keep:** the one with the best validation result, not the last. RobotPilots released epoch 127<sup>[1](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models)</sup>.
- **Random changes to images:** vary brightness, blur, and noise<sup>[14](https://github.com/Kielas520/K-Vision)</sup>.
- **Mirroring:** turn it off, because mirrored text does not match reality<sup>[21](https://bbs.robomaster.com/wiki/697214/8831) [19](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023)</sup>. If you keep horizontal flips, set `flip_idx` so the corner order stays correct<sup>[4](https://github.com/alectimison-maker/Yolo_RM)</sup>.
- **Partly hidden targets:** collect real examples. They beat random masks for HKUST's radar and Huanan Tiger's (SCUT) drone detector<sup>[22](https://bbs.robomaster.com/wiki/4577/761138) [15](../translations/vision/dart-drone-vision/scut-anti-drone-algorithm-2026/scut-anti-drone-algorithm-2026.pdf)</sup>.

## Match the software to your computer

FP16 stores numbers in 16 bits to run faster.

| Computer | Use | Time per frame | Watch out for |
|---|---|---|---|
| Intel NUC13 mini PC, built-in GPU | OpenVINO | YOLOv5n 5.6 ms, YOLOv8n 6.6 ms<sup>[1](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models)</sup> | Needs Intel OpenCL and Level Zero drivers<sup>[1](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models)</sup> |
| CPU only | OpenVINO | YOLOv8, 416x416: median 8.15 ms<sup>[23](https://bbs.robomaster.com/wiki/104148053/2158238)</sup> | Keep the model on the fast P cores, not E cores<sup>[24](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws)</sup> |
| Jetson Orin Nano 8GB | TensorRT FP16 | YOLOv8n, 640x640: about 5 ms<sup>[25](https://github.com/illini-robomaster/irmv_detection)</sup> | Slow idle clocks; run `sudo jetson_clocks`<sup>[25](https://github.com/illini-robomaster/irmv_detection)</sup> |
| NVIDIA laptop | TensorRT FP16 | YOLOv8n, 640x640: RTX 3060 4-5 ms, RTX 3080 3.6 ms<sup>[25](https://github.com/illini-robomaster/irmv_detection) [26](https://github.com/cyrusbehr/YOLOv8-TensorRT-CPP)</sup> | First run can exceed 5 minutes<sup>[26](https://github.com/cyrusbehr/YOLOv8-TensorRT-CPP)</sup> |
| Raspberry Pi 5 | ONNX/NCNN | YOLOv8n: 13 FPS after optimizing<sup>[27](https://github.com/jiwan1230/2025_Capstone_Design)</sup> | Far slower than the rest |

## Deploy in this order

1. Test the Python model, then the exported model. Only then write C++ code to read its output<sup>[28](https://github.com/Hudou0420/Aimbot_tutorial)</sup>.
2. Start with FP16. INT8 (8-bit) is faster but needs sample images for calibration and new thresholds<sup>[29](https://github.com/BreCaspian/TRTInferX)</sup>.
3. Build the TensorRT engine (the compiled model) on the robot's computer well before a match. Rebuild it after any GPU, CUDA, or TensorRT change<sup>[1](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models) [30](https://github.com/tup-robomaster/RM_Radar2023)</sup>.
4. Check the log to see which device runs the model. OpenVINO's "GPU" means Intel, and ONNX Runtime can silently fall back to CPU<sup>[31](https://github.com/Adam-algorithm/simulator) [32](https://github.com/Ze-CHEN1/restar-25) [33](https://github.com/Nawfal-AI/yolov8-onnx-infer)</sup>.
5. Time it with the full auto-aim program running. RobotPilots' rune model took 8.5 ms this way on a NUC13<sup>[34](https://bbs.robomaster.com/article/1939101)</sup>.
6. On a laptop, run for 3 minutes. If the model slows down, suspect heat or power limits and plug in<sup>[24](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws)</sup>.
7. On Jetson, do not install `libopencv-dev` with apt. It overwrites the supplied OpenCV<sup>[35](https://github.com/zy-2006-08/27zm_zy_20260826) [36](https://github.com/hhhhhhhmer/sp_vision_25_rbclone)</sup>.

## Read next

- **[Northstar CV course: armor plate detection from scratch in seven exercises](https://github.com/Northstar-Advanced-Robotics/Northstar-CV-Learning)** `EN`: English: beginner course in seven exercises, including building and loading a TensorRT engine on a Jetson. Best first stop for new members.
- **[YOLO11n-pose armor keypoint trainer with a 16,753-image raw dataset](https://github.com/alectimison-maker/Yolo_RM)**: Downloadable armor dataset (no license stated) with a full YOLO11n-pose corner training pipeline and settings.
- **[RobotPilots RM2026 vision model deployment library and detection models](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models)**: Ready armor and rune models, a C++ deployment library, test videos and measured NUC speeds.
- **[irmv_detection: GPU-accelerated armor detection node for ROS 2](https://github.com/illini-robomaster/irmv_detection)** `EN`: English: fast TensorRT armor detection for ROS 2, with Jetson and laptop timings and acceleration steps.
- **[LabelMaster 1.3.6 armor, power rune and ore keypoint labeling tool](https://github.com/Astropiper/LabelRoboMaster)**: Detailed armor labeling standard with examples, plus the labeling tool.
- **[TRTInferX: TensorRT inference engine for YOLOv11](https://github.com/BreCaspian/TRTInferX)**: TensorRT inference code with FP16 and INT8 advice and fixes for common engine errors.

<details><summary>Sources (36)</summary>

1. [RobotPilots RM2026 vision model deployment library and detection models](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models), RobotPilots (Shenzhen University), 2026
2. [PIE 2024 auto-aim design with a whole-robot Kalman filter](https://bbs.robomaster.com/wiki/34959/18496), PIE (Capital Normal University), 2024
3. [LabelRoboMaster: four-corner armor plate labeling tool](https://github.com/xinyang-go/LabelRoboMaster), Jiaoloong (Shanghai Jiao Tong University), 2021
4. [YOLO11n-pose armor keypoint trainer with a 16,753-image raw dataset](https://github.com/alectimison-maker/Yolo_RM), 2026
5. [Balance Infantry Technical Report, Xi'an Jiaotong-Liverpool University GMaster (RM2022)](https://bbs.robomaster.com/article/9097), 2022
6. [NNdeployment: C++ inference library and armor plate models](https://bbs.robomaster.com/article/1942761), RobotPilots (Shenzhen University), 2026
7. [Hyacinth 2027 plan: root causes and fixes for last season's failures](https://bbs.robomaster.com/wiki/80217595/1980723), Hyacinth (Chengdu University of Information Technology), 2027
8. [FLY316 custom YOLOv8 armor detector with corner, color and pattern outputs](https://github.com/Yangyoung2019/FLY316-customYOLOV8-26RM), 2026
9. [Talk: shrinking neural networks and predicting target motion (2022)](https://bbs.robomaster.com/wiki/4577/8823), HERO (Harbin Institute of Technology, Weihai), 2022
10. [LabelMaster 1.3.6 armor, power rune and ore keypoint labeling tool](https://github.com/Astropiper/LabelRoboMaster), 2023
11. [armor-ulm: YOLO26-based armor plate detector with four corner points](https://github.com/zz17360039377-sys/armor-ulm), DreamChaser (Beijing Institute of Technology), 2026
12. [UESTC 2020 auto-labeling tool for radar maps and engineer docking](https://github.com/elevenjiang1/RoboMaster2020-OnePointFive), University of Electronic Science and Technology of China, 2020
13. [RobotPilots 5-keypoint power rune model with OpenVINO C++ inference](https://github.com/SZURPVision/RuneDetectionModel), RobotPilots (Shenzhen University), 2026
14. [K-Vision: armor plate keypoint detection training pipeline](https://github.com/Kielas520/K-Vision), 2026
15. [SCUT SouthChinaTiger Anti-Drone Detection and Gimbal Control Report (RM2026)](../translations/vision/dart-drone-vision/scut-anti-drone-algorithm-2026/scut-anti-drone-algorithm-2026.pdf), SouthChinaTiger, 2026
16. [RoboMark: web labeling tool with vision-model pre-labeling](https://bbs.robomaster.com/article/1972431), AIM (University of Nottingham Ningbo China), 2026
17. [WDR recruit assessment: auto-aim pipeline tested in Daedalus](https://github.com/ShiinaMahiur/rm_evaluation_cjl), Wandering (Hefei University of Technology, Xuancheng), 2027
18. [RobotPilots armor plate detection model (YOLOv5 keypoints, ONNX)](https://github.com/broalantaps/RobotDetectionModel), RobotPilots (Shenzhen University), 2024
19. [GMaster 2023 YOLOv7 keypoint training code for armor plates and power rune](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023), GMaster (Xi'an Jiaotong-Liverpool University), 2023
20. [RM2027 armor plate dataset converter (old photos to new plate art)](https://bbs.robomaster.com/article/1985797), Transistor (Beihang University), 2027
21. [TUP Vision Training and Hardware Selection Slides (Liaoning RMUL 2022)](https://bbs.robomaster.com/wiki/697214/8831), 2022
22. [HKUST ENTERPRIZE: Monocular Radar Station Algorithm Report (2025)](https://bbs.robomaster.com/wiki/4577/761138), 2025
23. [RM2027 sentry plan: swerve chassis, dual-yaw gimbal, stance switching](https://bbs.robomaster.com/wiki/104148053/2158238), Polar Dragon (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
24. [Transistor RM2027 infantry auto-aim in C++17 without ROS 2](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws), 2027
25. [irmv_detection: GPU-accelerated armor detection node for ROS 2](https://github.com/illini-robomaster/irmv_detection), Illini RoboMaster (University of Illinois Urbana-Champaign), 2024
26. [YOLOv8-TensorRT-CPP: YOLOv8 inference in C++ on NVIDIA GPUs](https://github.com/cyrusbehr/YOLOv8-TensorRT-CPP), 2026
27. [VISCAR: vision-based swarm control for multiple RoboMaster S1 robots](https://github.com/jiwan1230/2025_Capstone_Design), 2026
28. [RoboMaster aimbot tutorial: ten lessons from Python basics to ROS 2](https://github.com/Hudou0420/Aimbot_tutorial), 2026
29. [TRTInferX: TensorRT inference engine for YOLOv11](https://github.com/BreCaspian/TRTInferX), HORIZON (North China University of Science and Technology), 2026
30. [T-UP 2023 radar station: Livox Mid-70 plus one industrial camera](https://github.com/tup-robomaster/RM_Radar2023), TUP (Shenyang Aerospace University), 2023
31. [Closed-loop auto-aim simulator for ROS 2 with FYT2024 and sp_vision_25](https://github.com/Adam-algorithm/simulator), 2026
32. [Restar 2025 sentry auto-aim with YOLO, EKF and TinyMPC](https://github.com/Ze-CHEN1/restar-25), 2025
33. [YOLOv8 ONNX Runtime node for ROS 2, built for a RoboMaster EP project](https://github.com/Nawfal-AI/yolov8-onnx-infer), 2026
34. [Energy rune five-keypoint detection model with OpenVINO inference code](https://bbs.robomaster.com/article/1939101), RobotPilots (Shenzhen University), 2026
35. [RoboMaster 2027 infantry armor auto-aim with a beginner setup guide](https://github.com/zy-2006-08/27zm_zy_20260826), 2027
36. [Modified Tongji sp_vision_25 auto-aim with a step-by-step deployment guide](https://github.com/hhhhhhhmer/sp_vision_25_rbclone), 2026

</details>

<sub>Written from 557 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
