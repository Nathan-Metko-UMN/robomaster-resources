<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Vision and auto-aim: code tours

[Home](../../README.md) › [Code tours](README.md)

## Armor plate detection

- [armor-ulm: YOLO26 armor plate detector with four corners, Dream Chaser (BIT)](zz17360039377-sys-armor-ulm.md): Modified Ultralytics YOLO26 framework that detects armor plates and outputs box, 7 robot classes, red/blue/gray color and 4 corner points in one pass.
- [GMaster 2023 (XJTLU): YOLOv7 keypoint models for armor plates and power rune](zrzrzrzrzrzrzr-yolo-of-robomaster-keypoints-detection-2023.md): YOLOv7-based training code and C++ OpenVINO inference for armor plate, power rune and vision marker detection, by GMaster (XJTLU), 2023 season.
- [irmv_detection: GPU armor plate detection node for ROS 2, Illini RoboMaster, 2024](illini-robomaster-irmv-detection.md): ROS 2 node in C++ that detects armor plates with YOLO on TensorRT, solves PnP and publishes 3D poses, using zero-copy camera buffers on NVIDIA Jetson.
- [robomaster-vision-benchmark: train and compare three armor plate detectors (2026)](gabrielezhang-robomaster-vision-benchmark.md): Python scripts to train YOLOv11-S, YOLO26-S and RT-DETR-L on armor plates and compare accuracy and speed on GPU and CPU; dataset and weights are not included.
- [RobotDetectionModel: OpenVINO armor plate keypoint detector, RobotPilots (Shenzhen), 2024](broalantaps-robotdetectionmodel.md): C++ OpenVINO wrapper from RobotPilots (Shenzhen University) that finds armor plate corners, color and number with a modified YOLOv5 on an Intel NUC.

## Complete auto-aim systems

- [Climber_Vision_26: auto-aim for armor plates and power rune, Climber (CCZU), season 2026](cczu-climber-climber-vision-26.md): C++ auto-aim for infantry, sentry and drone with OpenVINO detection, MPC gimbal planning, air-drag trajectory and big power rune blade tracking, based on sp_vision_25.
- [Dust Infantry Vision: C++17 auto-aim with EKF tracking and TinyMPC (Dust, HNUST, 2026)](hnust-dust-dust-infantry-vision.md): C++17 infantry auto-aim from Dust (HNUST) with async armor plate detection, an 11-state EKF, a 500 Hz TinyMPC gimbal planner, and serial or EtherCAT output.
- [Ember (Sc_vision): auto-aim and power rune code without ROS, PHOENIX, season 2026](hdu-phoenix-sc-vision.md): C++ auto-aim and power rune program for infantry with OpenVINO detection, IMM spin tracking, a spin-rate state machine and a TinyMPC gimbal planner.
- [HUST_HeroAim_2024: hero robot auto-aim and lob shot aiming, LangYa (HUST), 2024](hustlyrm-hust-heroaim-2024.md): C++ auto-aim for a 42 mm hero robot: OpenVINO armor plate and green light detection, EKF prediction, drag trajectory and serial output to the gimbal controller.
- [qkrt-aim: Python armor detection and target position sender for Jetson (QKRT, 2026)](qkrt-rm-qkrt-aim.md): Python starter auto-aim for Jetson: detects armor plates with the HUST model, picks the most central one and sends its 3D position over serial.
- [rm_auto_aim: ROS 2 armor plate and power rune auto-aim, PHOENIX (HDU), 2024](hdu-phoenix-rm-auto-aim.md): ROS 2 C++ auto-aim from HDU PHOENIX (2024) that tracks armor plates and the power rune with a MindVision camera and outputs gimbal yaw and pitch.
- [rm_vision: ROS 2 launch and config for auto-aim and power rune, PIONEER, season 2024](fateryu-rm-vision.md): ROS 2 launch files, parameters and Docker setup that start PIONEER's 2024 armor plate auto-aim and power rune stack; the algorithms are in linked repositories.
- [SHtech_auto_aim: RM2026 auto-aim for the AX650 board, ShanghaiTech University](astra-whale-shtech-auto-aim.md): ShanghaiTech's RM2026 C++ auto-aim for the AX650 board: plate detection, corner refinement, PnP, multi-robot tracking, gimbal planning and 200 Hz serial output.
- [standard-cv: Python and OpenCV armor plate auto-aim, Penn State RoboX (season not stated)](pennstate-robox-standard-cv.md): Python and OpenCV auto-aim script that detects armor plates by color, estimates yaw, pitch and depth, and sends gimbal angles to a DJI C board over UART.
- [Transistor RM2027 infantry auto-aim: YOLO, EKF prediction and yaw torque MPC in C++17](zsj2007-transistor-rm2027-algorithm-visual-ws.md): C++17 infantry auto-aim without ROS 2: YOLO on OpenVINO, PnP with yaw refinement, EKF for spinning targets, drag-based aiming and optional yaw torque MPC.
- [WUST awakening: C++23 auto-aim, rune, sentry and radar vision, Chongshi, 2026](wust-rm-awakening.md): C++23 onboard vision programs from WUST's Chongshi team for auto-aim, power rune, sentry decisions and radar station, using OpenVINO or TensorRT.

## Cameras and calibration

- [CU Robotics perception-tools: calibration and synthetic armor plate images (2027)](cu-robotics-perception-tools.md): Docker tools that calibrate a camera rig with mrcal and render armor plate images at known poses in Blender, warped to match the real camera lens.
- [hik_camera_ros2_driver: ROS 2 driver for Hikvision USB cameras, SMBU PolarBear](smbu-polarbear-robotics-team-hik-camera-ros2-driver.md): ROS 2 driver node for one Hikvision USB camera that publishes RGB8 images and calibration, with an exposure-bracketing dataset capture tool and YOLO speed test scripts.
- [vision_calibration_tools: camera, IMU and PnP range calibration (team not stated, 2027)](adolf-zh-vision-calibration-tools.md): Python tools to record camera and C-board IMU data, pick frames for basalt calibration, and check camera intrinsics by PnP range on an armor plate.

## Dart and drone vision

- [PnX (HKUST Guangzhou) dart vision: guide light detection with Livox range fusion](pnx-hkustgz-rmvision-dart.md): ROS 2 dart vision that finds the green guide light with two cameras, refines range with a Livox lidar, and sends distance and angle to the embedded controller over serial.

## Datasets and labeling

- [Armor27: Blender add-on that renders labeled armor plate images, team unknown, 2027](hikos666-armor27-dataset-exporter.md): Blender 5.2+ add-on that renders synthetic RoboMaster 2027 armor plate images with corner labels, class balancing, data splits and quality statistics.
- [ArmorDatasetConverter: armor photos to YOLO-Pose data (BUAA Transistor, season 2027)](buaa-transistor-alg-armordatasetconverter.md): Python tool that finds armor plates in photos, erases them, pastes new target art in the same perspective and writes a labeled YOLO-Pose dataset.
- [LabelLoad: Linux image labeling app with YOLOv8 pre-labeling (T-DT, 2026)](t-dt-algorithm-2026-label-load.md): Flutter app for Linux that labels images in YOLO format with boxes, keypoints and polygons, and pre-labels them with YOLOv8 ONNX models on CPU or CUDA.
- [LabelMaster: armor, power rune and ore keypoint labeling tool, Nangong Xiaoying, 2023](astropiper-labelrobomaster.md): Qt/OpenCV desktop tool for labeling armor plate, power rune, ore and exchange station keypoints, with auto-labeling for armor, interpolation and written labeling rules.
- [Yolo_RM: YOLO11n-pose armor plate and corner keypoint training pipeline (2026)](alectimison-maker-yolo-rm.md): Python pipeline that cleans labels, adds brightness copies, trains YOLO11n-pose on 14 armor plate classes with 4 corners, and exports ONNX and OpenVINO models.

## Model training and deployment

- [NNdeployment: YOLO armor and power rune detection library, RobotPilots, 2026](szurpvision-26-nndeployment-lib-and-detection-models.md): C++20 library that runs YOLO v5/v8 armor plate and power rune keypoint models through OpenVINO or TensorRT, with models, an offline video demo and a speed test.
- [RM-Armor-Detect: four-corner armor plate model training, Reborn (USTB), 2024](gaoxinstudent-rm-armor-detect.md): Reborn (USTB) 2024 training code for a YOLOv8-Pose model that outputs four armor plate corners, built on a modified Ultralytics package, with test and OpenVINO export scripts.
- [TRTInferX: TensorRT inference engine for YOLOv11 detection (HORIZON, season 2026)](brecaspian-trtinferx.md): C++/CUDA library that runs YOLOv11 detection through TensorRT in FP16 or INT8, with export scripts and an image, video and camera example.

## Energy rune (power rune)

- [energy-rune-yolo: two-keypoint YOLO training project for the power rune (team not known)](beinblackhole-energy-rune-yolo.md): Python workflow to correct labels, train, evaluate and run a two-keypoint YOLO model that finds lit power rune blades and the rune center on a Windows or Linux PC.
- [HWauto_buff2026: power rune auto-aim library, Zhejiang University Hello World, RM2026](ic-alan-hwauto-buff2026.md): C++20 power rune auto-aim library from Zhejiang University (RM2026): TensorRT keypoint detection, IPPE PnP, Kalman and RANSAC sine tracking, and hit point prediction, without ROS 2.
- [rm2025-buff: training recipe for a 2025 power rune keypoint model (team not known)](shengxiamo-rm2025-buff.md): Scripts and commands to train a YOLOv8n-pose model on 5 power rune keypoints for 2025, then export and quantize it for OpenVINO; several scripts need fixes.
- [rm_buff: power rune motion fitting and ballistics for ROS 2 (HERO, HIT Weihai, 2026)](destiny-peng-rm-buff.md): ROS 2 nodes that fit power rune motion in 3D, solve the trajectory with air drag and output gimbal angles and fire requests, with a simulated rune but no detector.
- [rm_buff: ROS 2 power rune detector and tracker for rm_vision (team not known, 2024)](fateryu-rm-buff.md): ROS 2 packages that detect power rune blades with a YOLO pose model on OpenVINO, track the rune with an EKF and fit the large rune speed curve for aiming.
- [rm_vision_core: power rune corner detection and PnP, South China Tiger (SCUT), 2025](scutrobotlab-rm-vision-core.md): C++ and OpenCV power rune detector that finds target and fan blade corners, solves the rune pose with PnP and filters it; the demo runs on a video file.
- [RuneDetectionModel: 5-keypoint power rune detector in OpenVINO C++, RobotPilots 2026](szurpvision-runedetectionmodel.md): Single-file C++17 OpenVINO tool that runs a YOLOv8n-pose model to find power rune blades with 5 keypoints in images or video and reports latency.

## Engineer vision

- [RM2026 engineer energy unit assembly: vision, planning, simulation, HKUST ENTERPRIZE](hkustenterprize-rm2026-engineer-assembly-algorithm.md): ROS 2 and MuJoCo code that locates the RM2026 exchange station from camera keypoints and plans engineer arm moves, with training and synthetic data tools; no real-robot drivers.
- [rm_eng: vision-guided 6-DOF engineer arm on ROS 2 Humble and MoveIt 2 (team not stated)](jinfengw03-rm-eng.md): ROS 2 Humble workspace that locates the exchange slot and the held ore cube by camera, plans a 6-DOF engineer arm with MoveIt 2 and sends joint angles over serial.
- [tech_core_estimate_demo: engineer exchange target pose, PnX (HKUST Guangzhou), 2026](pnx-hkustgz-tech-core-estimate-demo.md): Python tools to render, train and run a 12-keypoint detector that gives the engineer separate poses for the exchange housing and its moving pillar.

## Tracking, prediction, ballistics

- [Purdue armor plate EKF tracker: Python pose filter, Purdue RoboMaster VIP, 2026](husseinhanafy207-robomaster-ekf-tracker.md): Python Kalman filter from Purdue that smooths SolvePnP armor plate position and yaw, estimates velocity and predicts position, with a synthetic test and tuning tools.

## Radar station

- [EGA_Radar_Algorithm: camera and LiDAR fusion radar station, EGA (Fudan), RM2026](ryaxwn7-ega-radar-algorithm.md): ROS 2 and Python radar station code that fuses a Hikvision camera with a Livox HAP LiDAR to track robots, with models, UI, referee link and replay tools.
- [Hust-Radar-2024: camera and LiDAR radar station code, HUST Langya, season 2024](hustlyrm-hust-radar-2024.md): HUST Langya's 2024 radar station code in Python: YOLO and ByteTrack detection, robot number voting, Livox Mid-70 positioning, and serial cues to teammates.
- [LIDAR_Station: LiDAR and camera radar station in ROS 2, NYU Robotics, season 2026](alanzhu2006-lidar-station.md): ROS 2 radar station code that tracks opponent robots with a Livox Mid-360 LiDAR and adds color and number labels from a Hikvision camera.
- [PFA_radar-2025: single-camera radar station in Python, PFA (Xiamen Univ. of Tech.), 2025](y-tomorrow-pfa-radar-2025.md): Python radar station for one Hikrobot or USB camera: YOLOv5 detection, two-layer map calibration, position filtering, blind-spot guesses and a referee system serial link.
- [radar_station: single-camera C++ radar station, QDU VRobot (Qingdao University), 2026](qdu-vrobot-radar-station.md): C++ radar station for one camera: detects and tracks robots on an NVIDIA GPU, computes field positions, and talks to the referee system, sentry and a radio receiver.
- [RM2026 Radar Algorithm: radar station code, HKUST ENTERPRIZE 2025, edited for 2026](myrmecos-rm2026-radar-algorithm.md): HKUST's 2025 radar station code edited for the 2026 field: YOLO car and armor plate detection, ray casting to 3D, tracking of 10 robots, and referee system output.
- [RM2026 radar station wave decoder, two Pluto SDRs (Xingyun EGA, Fudan University)](breeze-by-fduega-rm2026-waves-analyze.md): MATLAB and Python code that decodes the RM2026 enemy-data broadcast and level 1 and 2 jamming keys with two Pluto SDRs and sends the results over the referee link.
- [RM_radar_wireless: PlutoSDR transmitter and receiver for the RM2026 radar broadcast](loveapple14434-rm-radar-wireless.md): Python tools for PlutoSDR that emulate the RM2026 radar information and jamming waves, then receive and decode positions, HP, ammo, economy, buffs and jam keys.
- [RM_sdr: radar station SDR receiver and decoder, T-DT (Northeastern University, China), 2026](t-dt-algorithm-2026-rm-sdr.md): Radar station radio receiver: one SDR, GNU Radio GFSK demodulation in C++, CRC checks, and ROS 2 topics for robot position, HP, ammo, buffs and jamming keys.
- [RoboMaster 2026 Radar Recognition: single-camera radar station, PnX HKUST(GZ)](pnx-hkustgz-robomaster-2026-radar-recognition.md): Python radar station code that detects robots with one Hikrobot camera and YOLO, maps them to field coordinates, predicts blind zones and sends positions to the referee system.
- [sp_radar_26: ROS 2 radar station with camera and LiDAR fusion (SuperPower, Tongji, RM2026)](tongjisuperpower-sp-radar-26.md): ROS 2 radar station code that detects, locates and tracks enemy robots with a camera and Livox LiDAR, then reports to the referee system.
- [T-DT Radar: radar station LiDAR, camera and radio fusion, T-DT (NEU Shenyang) 2026](t-dt-algorithm-2026-t-dt-radar.md): ROS 2 radar station code from T-DT for 2026: tracks robots with LiDAR, identifies them by camera, prefers radio positions, and aims a gimbal laser at the enemy drone.
- [T-DT_Radar: ROS 2 LiDAR and camera fusion for a radar station (T-DT, season 2025)](t-dt-algorithm-2025-t-dt-radar.md): ROS 2 radar station code that tracks robots with a Livox Avia, names them with a three-network camera detector and publishes enemy field positions.
