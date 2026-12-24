# Yanying (Yanshan University) website content with a 339-page robotics software wiki

<!-- source: https://github.com/tungchiahui/ysu_content -->
<!-- section: community/wikis -->
<!-- about: Yanshan University's Yanying team website source, with 339 Chinese tutorials on C++, Git, STM32 with FreeRTOS, environment setup and ROS 2. -->

Markdown and media source for the Yanying team website. The useful part is a Chinese-language wiki of 339 tutorials on C++, Git, STM32 with FreeRTOS, environment setup and ROS 2. It holds no robot code or mechanical design; the site code lives in a separate repository.

[Repository](https://github.com/tungchiahui/ysu_content) · Yanying (Yanshan University) · license: not stated · last change 2026-12-19

## What you need

- For reading: only a Markdown viewer and a translator, since the tutorials are in Chinese
- For site preview: the separate Nuxt website repository `tungchiahui/ysu_web` and npm
- ROS 2 chapters have separate pages for Humble and Jazzy
- Behavior tree chapters cover BehaviorTree.CPP v3 with Groot1 and v4 with Groot2

## Build and run

1. To read the tutorials, open the Markdown files under `content/wiki/`; no build is needed.
2. To preview the site, set `CONTENT_LOCAL_PATH` in the website repository's `.env` to your copy of this repository.
3. Run `npm run dev` in the website directory.
4. After editing content, run `npm run content:sync`.
5. For automatic deployment, create a deploy hook in EO Pages for the website repository's `main` branch and save its URL here as the Actions secret `EO_DEPLOY_HOOK_URL`. Each push to `main` then requests a site build.

## Where things are

| Path | What is there |
|---|---|
| [`content/wiki/`](https://github.com/tungchiahui/ysu_content/tree/main/content/wiki) | All tutorials, in dated folders, most with numbered chapters; the 2023-09-29 folder is a single-page growth plan for robotics engineers |
| [`content/wiki/2023-12-30-ros2-tutorial/`](https://github.com/tungchiahui/ysu_content/tree/main/content/wiki/2023-12-30-ros2-tutorial) | ROS 2: communication, launch, TF, URDF, Gazebo, Nav2, behavior trees, serial, CAN, TCP and UDP links, sensors, odometry calibration and IMU fusion |
| content/wiki/ (folder dated 2023-10-05) | C++ course: basics, STL, modern C++, concurrency, Boost.Asio, Eigen, OpenCV, PCL, Sophus, CMake templates |
| content/wiki/ (folder dated 2023-10-09) | STM32 and FreeRTOS tutorial, with optional Arduino and 8051 chapters |
| content/wiki/ (folder dated 2023-12-10) | Environment setup: C/C++, Keil MDK, Linux, CMake, OpenCV with CUDA, YOLO, ROS, Qt, Docker |
| content/wiki/ (folder dated 2023-12-29) | Git introduction, installation, practice, advanced tools and common problems |
| [`content/news/`](https://github.com/tungchiahui/ysu_content/tree/main/content/news) | Five team news posts and announcements |
| [`data/achievements.json`](https://github.com/tungchiahui/ysu_content/blob/main/data/achievements.json) | RoboMaster award records by year, with official source links |
| [`data/site.json`](https://github.com/tungchiahui/ysu_content/blob/main/data/site.json) | Team identity, contact details, recruiting links and home page text |
| [`member-submission-kit/`](https://github.com/tungchiahui/ysu_content/tree/main/member-submission-kit) | Instructions, templates and examples for member profiles |
| [`docs/`](https://github.com/tungchiahui/ysu_content/tree/main/docs) | Content format rules and sources for the award records |
| [`sources.md`](https://github.com/tungchiahui/ysu_content/blob/main/sources.md) | Origins of the team introduction, logo and video |

## Good to know

- This note is based on the README and a partial file list. The tutorial pages themselves were not read, so their depth and accuracy are unchecked.
- No license is stated for the repository. Ask the author before republishing or translating the tutorials. Only the bundled heading font is noted as SIL OFL.
- The README credits all 339 wiki pages to one author, Dong Jiahui. They were synced from a separate source repository, `tungchiahui_content`.
- The content was first migrated from the SDUT Vinci team website. The original news posts were replaced and its three teacher profiles removed.
- Standalone tutorials on OpenCV, Flutter, Nuxt.js, OpenWrt and ROS 1 were deliberately removed. OpenCV still has a chapter in the C++ course and a setup page.
- The README dates the last wiki updates to 2026-10-27 (C++, behavior trees, ros2_control, navigation) and 2026-10-28 (Git installation, Windows development).
- The ROS 2 material is general robotics teaching. The visible chapter titles name no RoboMaster robot type, auto-aim or referee system topic.
- A successful GitHub Actions run only means EO Pages accepted the build request. The actual build result appears in the EO console.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
