<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Cameras and lenses

[Home](../README.md) › [Parts and suppliers](README.md) · 38 links, 6 marked ⭐ as the best

RoboMaster robots use cameras mainly for auto-aim, which is camera-guided aiming at moving targets. A team has to choose a camera, a lens and a driver that feeds images to its onboard computer. The usual choice is a USB 3.0 industrial camera with a global shutter, which exposes the whole image at once. Hikrobot, Daheng and MindVision are the common brands. A 6 mm lens is a good start: longer focal lengths see farther but cover less. Exposure settings and calibration also matter.

## Open first

1. **[Choosing vision hardware: cameras, lenses and onboard computers](https://blog.csdn.net/weixin_29065659/article/details/158401019)**: Overview for newcomers: camera types, global shutter, focal length, exposure, hardware trigger and latency measurement. In Chinese.
2. **[Focal length and field of view explained, with lens selection formulas](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/understanding-focal-length-and-field-of-view/)** `EN`: English formulas and worked examples linking focal length, sensor size, distance and field of view, for whoever picks the lens.
3. **[Hikvision industrial camera driver for ROS 2 (SMBU PolarBear)](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver)** `EN`: ROS 2 driver for teams with Hikvision cameras. SDK included; exposure, gain and frame rate are parameters. ([Code tour](../notes/code-tours/smbu-polarbear-robotics-team-hik-camera-ros2-driver.md))
4. **[Daheng Galaxy camera driver for ROS 2 Humble (BreCaspian)](https://github.com/BreCaspian/Galaxy-Camera-ROS2)** `EN`: English ROS 2 Humble driver for teams with Daheng cameras, with color conversion, YAML settings and calibration file.
5. **[Hikrobot MV-CS016-10UC camera: public price, specs and CAD (ZTEC, Denmark)](https://www.ztec.dk/shop/hikrobot-306301894-mv-cs016-10uc-41479)** `EN`: English specs, public price and CAD for the Hikrobot MV-CS016-10UC, the camera to compare others against.
6. **[Vision group hardware guide: cameras, onboard computers and LiDAR](https://blog.csdn.net/neozng/article/details/120625406)**: Hunan University's guide for new vision members: sensors, exposure types, computers, LiDAR and stereo cameras. In Chinese.

## Read and compare

- Guide: [Choosing computers, cameras and LiDAR](../guides/computers-sensors.md)
- Common problems and fixes: [Cameras and lenses: common problems](../guides/troubleshooting/cameras-lenses.md)
- Chinese search terms: 工业相机 (industrial camera) · 海康相机 (Hikvision / Hikrobot camera) · 大恒相机 (Daheng camera) · 迈德威视 (MindVision (camera brand)) · 全局快门 (global shutter) · 镜头焦距 (lens focal length) · 相机标定 (camera calibration) · 曝光时间 (exposure time)

Jump to: [Camera and lens selection guides](#camera-and-lens-selection-guides) (7) · [Lens formulas and calculators](#lens-formulas-and-calculators) (2) · [Camera drivers and calibration code](#camera-drivers-and-calibration-code) (6) · [Vendor SDKs and manuals](#vendor-sdks-and-manuals) (4) · [Prices, specs and model lists](#prices-specs-and-model-lists) (3) · [Video lessons and talks](#video-lessons-and-talks) (3) · [Code and tools](#code-and-tools) (5) · [Rules and manuals](#rules-and-manuals) (1) · [Guides, reports and articles](#guides-reports-and-articles) (1) · [Small or older items](#small-or-older-items) (6)

## Camera and lens selection guides

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Choosing vision hardware: cameras, lenses and onboard computers](https://blog.csdn.net/weixin_29065659/article/details/158401019) | article | Compares industrial and USB cameras, explains global shutter, focal length and exposure settings, and weighs x86 mini PCs against Jetson boards such as Xavier NX. Covers hardware trigger, time sync and latency measurement. |  |  |
| ⭐ [Vision group hardware guide: cameras, onboard computers and LiDAR](https://blog.csdn.net/neozng/article/details/120625406) | article | Part 4 of an introduction to RoboMaster vision. Covers CMOS and CCD sensors and exposure types, compares mini PCs, Intel NUC and Jetson boards, and discusses LiDAR, stereo cameras and low-speed IO links. | YueLu (Hunan University) |  |
| ⭐ [RoboMaster vision tutorial part 1: cameras, lenses and filters](https://blog.csdn.net/musclemonk/article/details/120079976) | article | Explains rolling versus global shutter, how exposure affects recognition, gamma correction, and frame rate when choosing a camera. Also discusses lens choice and the use of optical filters. |  |  |
| [Vision hardware selection guide: industrial cameras, Jetson and NUC](https://blog.csdn.net/cuda7parallel/article/details/154048423) | article | Compares global and rolling shutter sensors, and Jetson Xavier NX/AGX with x86 NUC on YOLOv5s speed, power and latency. Also covers F1.4 lenses, multi-camera sync, CAN FD links and three budget tiers. |  |  |
| [Choosing vision hardware for RoboMaster: cameras and onboard computers](https://blog.csdn.net/transformer2023/article/details/155256559) | article | Compares CMOS and CCD, global and rolling shutter, and x86 NUC, Jetson Xavier NX/AGX and K510/K210 on inference speed, power and heat. Also covers infrared and long-range dart detection setups. |  |  |
| [Camera selection and setup for RoboMaster vision, with OpenCV examples](https://blog.csdn.net/qq_51116518/article/details/119682334) | article | Compares CCD with CMOS sensors and rolling with global shutter, then shows how gamma correction cuts ambient light interference and how frame rate and resolution affect recognition speed. Includes OpenCV sample code. |  |  |
| [Choosing and using cameras for RoboMaster vision](https://blog.csdn.net/whl970831/article/details/100713217) | article | Compares USB webcams with industrial cameras for match use, and explains drivers and how to open the cameras on different operating systems. Dates from 2019, so check current models. |  |  |

## Lens formulas and calculators

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Focal length and field of view explained, with lens selection formulas](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/understanding-focal-length-and-field-of-view/) `EN` | article | Optics vendor's application note on choosing a fixed focal length lens. Gives formulas linking focal length, sensor size, working distance and field of view, with worked examples and the drawbacks of zoom and very short lenses. |  |  |
| [MindVision lens calculator](https://www.mindvision.com.cn/lectotype) | tool | Web calculator for picking a camera lens. Enter any suitable pair of working distance, target width or height, view angle and focal length for a given sensor size. It does not check the lens's minimum focus distance. |  |  |

## Camera drivers and calibration code

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Hikvision industrial camera driver for ROS 2 (SMBU PolarBear)](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver) `EN` | code | ROS 2 node that publishes image and camera_info from Hikvision cameras. The SDK ships in the repo. Exposure, gain, frame rate (165 Hz default), pixel format, ADC bit depth and QoS are all parameters. | Polar bear (Shenzhen MSU-BIT University) · Apache-2.0 | [Code tour](../notes/code-tours/smbu-polarbear-robotics-team-hik-camera-ros2-driver.md) · [GitHub](https://github.com/UrsaworksWashU/hik_camera_ros2_driver) |
| ⭐ [Daheng Galaxy camera driver for ROS 2 Humble (BreCaspian)](https://github.com/BreCaspian/Galaxy-Camera-ROS2) `EN` | code | Sets up a Daheng camera through the official Galaxy SDK, converts the Bayer stream to color, and publishes synchronized image_raw and camera_info. Settings and the calibration file live in YAML. Shown with a MER-139-210U3C. | GPL-3.0-or-later |  |
| [C++23 wrapper for the Hikrobot MV-CS016-10UC camera](https://github.com/Alliance-Algorithm/ros2-hikcamera) | code | Ament CMake package that configures the USB camera and returns OpenCV frames, with errors reported through std::expected. README covers building, a usage example and the udev rule needed when the camera is not found. | Alliance (Nanjing University of Science and Technology) · GPL-3.0 | [Video streaming example](https://github.com/Alliance-Algorithm/rmcs_auto_aim_v2/blob/main/test/streaming.cpp) |
| [Camera calibration package for Hikrobot and MindVision cameras in ROS 2](https://github.com/zyicome/ros2-hik-or-mindvision-camera-calibration) | code | Combines the ROS 2 checkerboard calibrator with Hikrobot and MindVision drivers, so intrinsics can be found with two commands. The driver folders also hold the vendors' SDK install documents as PDFs. |  |  |
| [ROS 2 driver for Hikvision industrial cameras, tested on GigE (sjtu-cyberc3)](https://github.com/sjtu-cyberc3/hikvision_ros2_driver) | code | C++ driver that finds cameras by name and publishes raw images plus exposure, gain and white-balance data. Runs standalone or as a component. Tested on the GigE MV-CS016-10GC; USB is untested. Needs Hikvision's MVS package. | MIT |  |
| [ROS 2 package that publishes all connected USB and RealSense cameras](https://github.com/unnc-aim/Camera2Topic) `EN` | code | Finds USB webcams and Intel RealSense cameras at launch and publishes their images, plus RealSense depth, point cloud and intrinsics. For ROS 2 Humble or Jazzy. USB cameras get no camera_info. Not tied to RoboMaster in the README. | AIM (University of Nottingham Ningbo China) · 2026 | [Launch files](https://github.com/unnc-aim/Camera2Topic/tree/main/launch) · [Source code](https://github.com/unnc-aim/Camera2Topic/tree/main/src) |

## Vendor SDKs and manuals

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Hikrobot machine vision download center (MVS client and SDK)](https://www.hikrobotics.com/en/machinevision/service/download) `EN` | website | English vendor page for Hikrobot camera software, documents and FAQs, with filters for Windows, Linux, macOS and Android. Go here for the MVS client and SDK that Hikrobot camera drivers rely on. |  |  |
| [Hikrobot MVS camera client as a Linux AppImage, with SDK mirror](https://github.com/Alliance-Algorithm/hik-mvs) | tool | Unofficial mirror of the MVS SDK for x86_64 and aarch64, handy for CI downloads. The portable client avoids the system changes made by the official installer. AppImage supports USB3 Vision cameras only, not GigE. | Alliance (Nanjing University of Science and Technology) | [Repo notes](../notes/repos/alliance-algorithm-hik-mvs.md) |
| [Daheng camera downloads: Galaxy SDK, documents, drawings, frame rate tools](https://en.daheng-imaging.com/list-58-1.html) `EN` | website | English vendor page with the Galaxy SDK for Windows, x86 Linux (both V2.6), ARM Linux (V2.4) and Android (V1.2, USB 3.0 only). The Linux packages include a Python installer. Menu links lead to documents, technical drawings and frame rate calculators. |  | [User manuals](https://en.daheng-imaging.com/list-60-1.html) · [Technical drawings](https://en.daheng-imaging.com/list-61-1.html) · [Frame rate calculators](https://en.daheng-imaging.com/list-934-1.html) |
| [MindVision camera SDK downloads (Linux, Android, macOS)](https://www.mindvision.ltd/service-support/software-download.html) `EN` | website | English vendor page for MindVision industrial cameras: camera platform setup 2.1.10.198, Linux SDK 2.1.0.49, Android and macOS SDKs, and high-speed video recording software. Separate tabs list demo routines and accessory drivers. |  | [Chinese software page](https://www.mindvision.com.cn/archives/category/software) · [Chinese documents page](https://www.mindvision.com.cn/archives/category/document) |

## Prices, specs and model lists

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Hikrobot MV-CS016-10UC camera: public price, specs and CAD (ZTEC, Denmark)](https://www.ztec.dk/shop/hikrobot-306301894-mv-cs016-10uc-41479) `EN` | product | Listed at about 534 euros before tax. Sony IMX273 color global shutter, 1440 x 1080 at 249.1 fps, USB 3.0, C-mount, about 80 g, Windows and Linux support. Datasheet, manual and CAD are linked. Stock and US shipping are not stated. |  | [Datasheet (PDF)](https://www.ztec.dk/shop/hikrobot-306301894-hikrobot-mv-cs016-10uc-41479/document/1713) · [User manual (PDF)](https://www.ztec.dk/shop/hikrobot-306301894-hikrobot-mv-cs016-10uc-41479/document/1715) · [CAD (RAR)](https://www.ztec.dk/shop/hikrobot-306301894-hikrobot-mv-cs016-10uc-41479/document/1714) · [Maxxvision (Germany) page, price on request](https://www.maxxvision.com/produkte/kameras/usb3-vision-kameras/2735/mv-cs016-10uc) |
| [RoboMaster vision resource list: code, cameras, computers, suppliers](https://docs.qq.com/sheet/DRmZUbWRTckdwSHNr) | dataset | Community sheet with six tabs. Lists open-source vision code by school from 2016 to 2021, AI Challenge code, industrial cameras with frame rate and user comments, onboard computers, study links and shops for lenses and cables. | 2021 | [AI Challenge code tab](https://docs.qq.com/sheet/DRmZUbWRTckdwSHNr?tab=s4o9xc) · [Camera comparison tab](https://docs.qq.com/sheet/DRmZUbWRTckdwSHNr?tab=x8zqy2) · [Onboard computer tab](https://docs.qq.com/sheet/DRmZUbWRTckdwSHNr?tab=1235kv) · [Forum post](https://bbs.robomaster.com/article/8275) |
| [Daheng industrial camera packages for RoboMaster teams (RM2021 prices)](https://bbs.robomaster.com/article/7786) `EN` | product | Package PDFs in Chinese and English for the three Daheng camera kits offered to teams. RM prices were 7,580 RMB (239 kit), 3,550 RMB (139 kit) and 2,520 RMB (039 kit). Useful now only as a price and model reference. | 2021 | [English notes](../notes/pdfs/parts/daheng-imaging-camera-bundles-for-robomaster-teams-rm2021.md) · [Package guide, English (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202012/15/120818y2cmvtscct9nefnu.attach/RM%20x%20大恒合作套餐介绍（EN）.PDF) · [Package guide, Chinese (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202012/15/120818b5qcyxaaqqxrxx1q.attach/RM%20x%20大恒合作套餐介绍（CN）.pdf) · Offer ended 30 April 2021 |

## Video lessons and talks

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Camera, lens and calibration lesson from the Zhuxi team's vision course](https://www.bilibili.com/video/BV1WFfBYeEmm) | video | Recorded lesson from the algorithm group's online vision course: industrial cameras, a short look at lenses, how calibration works, doing it in Python and MATLAB, and a first look at pose estimation. | zhuxi (Xiangtan University) · 2025 |  |
| [Official RM2021 talk: industrial cameras, blob analysis and stereo vision](https://bbs.robomaster.com/wiki/4577/7853) | video | Two-hour session by a Daheng Imaging engineer, with replay and three slide PDFs. Covers camera choice, blob analysis and stereo vision. Written Q&A covers ARM drivers, Halcon versus OpenCV and compute load of stereo ranging. | 2021 | [English notes: Binocular stereo vision with HALCON: slides from the RM2021...](../notes/pdfs/vision/binocular-stereo-vision-with-halcon-slides-from-the-rm2021-official-li.md) · [English notes: HALCON Blob Analysis with Worked Examples, RoboMaster 2021...](../notes/pdfs/vision/halcon-blob-analysis-with-worked-examples-robomaster-2021-livestream-s.md) · [Replay (Bilibili)](https://www.bilibili.com/video/BV1LY4y1E7L4/) · [Slides: blob analysis with examples (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202101/08/185810r1h411kyh4zoextc.attach/BLOB分析与实例演示.pdf) · [Slides: stereo vision (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202101/08/185805jz2f675axhtuzwzx.attach/双目立体视觉.pdf) |
| [Hikvision industrial machine vision quick start course (26 parts)](https://www.bilibili.com/video/BV1yS3M6cEmo) | course | General factory-vision course, not RoboMaster specific. Parts 3 to 9 cover camera choice, driver connection, camera I/O, lenses and lighting. Most later parts teach vision software tools such as blob analysis, matching and measurement. |  |  |

## Code and tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Edmund Optics imaging system calculator: focal length, field of view and resolution](https://www.edmundoptics.co.uk/knowledge-center/tech-tools/imaging-system-parameter-calculator/) `EN` | tool | Pick a sensor size, then enter working distance and horizontal field of view. Returns focal length, angular field of view, object-space resolution and magnification, which help estimate how many pixels an armor plate covers. |  |  |
| [LUCID lens calculator with notes on sensor format and lens mounts](https://www.thinklucid.com/lens-calculator/) `EN` | tool | Works out the focal length from object size and distance. Sensor choice is limited to LUCID cameras, including a 1.6 MP 1/2.9 inch format like the MV-CS016. Notes cover vignetting and the C, CS and NF mount flange distances. |  |  |
| [Orbbec SDK v2 for Gemini, Femto and Astra depth cameras](https://github.com/orbbec/OrbbecSDK_v2) `EN` | code | C/C++ SDK and viewer for Orbbec depth cameras, with a table of minimum and recommended firmware per model. Tested on Windows, Ubuntu 20.04 to 24.04 and Jetson Orin and Xavier. Explains moving older OpenNI devices to UVC firmware. |  | [Documentation](https://orbbec.github.io/OrbbecSDK_v2/) · [Releases](https://github.com/orbbec/OrbbecSDK_v2/releases) · [Firmware upgrade tool](https://github.com/orbbec/OrbbecFirmware) |
| [RealSense SDK 2.0 for D400 and D500 depth cameras](https://github.com/realsenseai/librealsense) `EN` | code | Library, viewer and depth quality tool for RealSense stereo cameras such as D405, D435if, D455 and D555. Runs on Ubuntu, Windows, macOS, Jetson and Raspberry Pi with C++, Python and ROS 2. The repository moved from IntelRealSense. | Apache-2.0 | [Jetson install guide](https://github.com/realsenseai/librealsense/blob/master/doc/installation_jetson.md) · [Ubuntu packages guide](https://github.com/realsenseai/librealsense/blob/master/doc/distribution_linux.md) · [Releases](https://github.com/realsenseai/librealsense/releases) · [RealSense store](https://store.realsenseai.com/) |
| [Teledyne machine vision lens calculator](https://www.teledynevisionsolutions.com/support/support-center/technical-guidance/lens-calculator/) `EN` | tool | Pick a sensor format from 1/4 to 1.1 inch, enter two of focal length, object distance and target area size, and it works out the third. Only preset formats: 1/2.8 inch is offered, 1/2.9 inch is not. |  |  |

## Rules and manuals

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Hikrobot GigE area scan camera user manual V3.5.5 (English, 2023)](https://ias.uni-bremen.de/wiki/_media/hardware/ud32108b_gige_area_scan_camera_user_manual_v3.5.5_20230314.pdf) `EN` | manual | 134-page manual for the Ethernet models, not the USB3 ones. Covers connector pinouts, MVS client setup, PC network settings, external trigger, strobe output, I/O wiring, exposure, gain and ROI, plus a FAQ for cameras that do not show up. |  | site blocks some visitors |

## Guides, reports and articles

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Hikrobot machine vision catalog 2025 Q4: MV-CS016 cameras, lenses and cables (English)](https://ik.imagekit.io/4gajff5ct/wp-content/uploads/2026/01/Machine-Vision-Standard-Product-Catalog_2025Q4.pdf) `EN` | PDF | Spec tables and dimension drawings for Hikrobot cameras, C-mount lenses, cables and SDK. Lists the MV-CS016-10UC as IMX273, 1440 x 1080, 249.1 fps, 3.3 W at 5 V, and gives field of view for 6, 8 and 12 mm lenses. The CA series is not in it. |  | Large PDF (9.9 MB), hosted by a reseller |

## Small or older items

<details><summary>Show 6 links</summary>

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [galaxy_camera: ROS driver for Daheng industrial cameras](https://bbs.robomaster.com/article/7341) | code | Short forum post announcing a ROS driver for Daheng cameras, with a link to the galaxy_camera repo on GitHub. The author says it follows the ROS image pipeline and has been tested only on the MER-139. | 2020 | [GitHub repo](https://github.com/QiayuanLiao/galaxy_camera) |
| [Which computers the RoboMaster Daheng camera kits work with](https://bbs.robomaster.com/article/7320) | article | Short compatibility note for the Daheng kits sold to teams. The USB 2.0 030 kit runs on x86/x64 Windows and Linux but not ARM Linux; the USB 3.0 139 and 239 kits also run on ARM Linux and were tested on DJI's Manifold 2-G. | 2020 |  |
| [Action cameras with live HDMI output for the 2015 sentry video link](https://bbs.robomaster.com/article/549) | article | Compares cameras for DJI's HDMI video link. GoPro works but is costly. Xiaomi Yi works but needs a power bank for longer runs. The SJCAM-type camera they bought only played recordings over HDMI, so check live output before buying. | Ares (Northeast Forestry University) · 2015 |  |
| [Hikrobot MvCamCtrl camera SDK runtime for x86_64 Linux and Docker](https://github.com/unnc-aim/MvCamCtrlSDK-Runtime-Linux-x86_64) `EN` | tool | Runtime archive of the MvCamCtrl industrial camera SDK with its setup scripts, including USB priority, usbfs memory and socket buffer settings. Uploaded in January 2025 for Docker image builds. No README. | AIM (University of Nottingham Ningbo China) |  |
| [MindVision camera SDK for Linux V2.1.0.37 (team mirror)](https://github.com/unnc-aim/Mindvision-SDK-For-Linux) `EN` | tool | Headers, libraries, udev rules and an install script for MindVision industrial cameras on Linux. The README covers only running sudo ./install.sh. | AIM (University of Nottingham Ningbo China) · MIT |  |
| [Vision camera selection table (PDF, August 2022)](https://bbs.robomaster.com/article/9067) | PDF | PDF table for comparing vision cameras, dated 2022-08-18. The post itself only mentions high-speed cameras and does not say which model to pick. |  |  |

</details>
