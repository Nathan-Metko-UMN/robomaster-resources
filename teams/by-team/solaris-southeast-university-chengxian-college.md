<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Solaris (Southeast University Chengxian College)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 7 links · China

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Solaris 2027 STM32 firmware for gimbal, shooter and mecanum chassis](https://atomgit.com/seu-cx-solaris/solaris-stm32) | code | Two C projects for the Type C board (STM32F407) with FS-i6X S.BUS remote: gimbal with shooter, and mecanum chassis. Includes Python host scripts and offline regression tests. Remote drive of the gimbal is still locked out. | Solaris (Southeast University Chengxian College) · 2027 |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Module-by-module walkthrough of Tongji's sp_vision_25 infantry auto-aim code](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-00-overview/) | article | 22 articles with file and line references: detection, EKF tracking, PnP, ballistics, TinyMPC planning, CAN/serial, OpenVINO and ROS2. The overview has data flow, key parameters and three suspected pitfalls in the code. | Solaris (Southeast University Chengxian College) · 2025 · CC BY-NC-SA 4.0 | [Vision part 1: perception pipeline](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-01-perception-pipeline) · [Vision part 2: classical armor detector](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-02-traditional-detector) · [Embedded: communication overview](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-10-comm-overview) · [OpenCV: classical algorithms](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-16-cv-classic-algorithms) · [YOLO module](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-19-yolo-module) · [ROS2 interfaces (sentry)](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-22-ros2-interfaces) |
| [Solaris infantry auto-aim (solaris_vision_26), rewritten from Tongji's sp_vision](https://atomgit.com/seu-cx-solaris/solaris_vision_26) | code | Infantry auto-aim rewritten from Tongji's sp_vision. A C++ core does PnP, EKF tracking and firing; a Python process runs YOLO over shared memory. Demo video runs offline at 59.6 fps without camera or board. Serial and CAN not yet tested on real hardware. | Solaris (Southeast University Chengxian College) · 2027 | site blocks some visitors |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Illustrated notes on Tongji SuperPower's recruit training for four technical groups](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/tongji-rm25-training-overview/) | course | Index to notes with slide images for mechanical (SolidWorks, shafts), embedded (CubeMX, CAN, PID), hardware (power, soldering, minimum system board) and vision (Ubuntu, C++, PnP, Kalman). Gives a study order and take-home projects. | Solaris (Southeast University Chengxian College) · 2026 | [Mechanical notes](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/tongji-rm25-training-mechanical/) · [Embedded control notes](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/tongji-rm25-training-electronic/) · [Hardware notes](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/tongji-rm25-training-hardware/) · [Vision notes](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/tongji-rm25-training-vision/) · [Original Tongji training videos (Bilibili)](https://space.bilibili.com/651837546) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Solaris team page and website, Southeast University Chengxian College](https://github.com/SEU-CX-RM-Solaris/SEU-CX-RM-Solaris) | website | Nanjing team entering RMUL 2027 infantry 1v1 with a robot adapted from Ambition's open omni-wheel infantry. Links its website (team intro, news, season goals), technical blog, open-source resource directory and a minimal auto-aim teaching project. | Solaris (Southeast University Chengxian College) · 2027 | [Repo notes](../../notes/repos/seu-cx-rm-solaris-seu-cx-rm-solaris.md) · [Team website](https://seu-cx-rm-solaris.github.io/solaris-rm/) · [Technical blog](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/) · [Open-source resource directory](https://seu-cx-rm-solaris.github.io/rm-open-source-leaderboard/) · [Resource directory source](https://github.com/SEU-CX-RM-Solaris/rm-open-source-leaderboard) · [simple_aim auto-aim teaching project](https://atomgit.com/seu-cx-solaris/simple_aim) · [AtomGit mirror](https://atomgit.com/seu-cx-solaris) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Solaris tech blog: Tongji sp_vision_25 auto-aim walkthrough, STM32, training notes](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/) | website | 45 posts. One series walks through Tongji's sp_vision_25 auto-aim code with file and line references: detector, classifier, tracker, whole-robot EKF, PnP, TinyMPC planner, ballistics. Also STM32 topics and notes from Tongji's recruit training. | Solaris (Southeast University Chengxian College) · 2027 | [Auto-aim walkthrough, overview](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-00-overview/) · [STM32 basics, overview](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/stm32-00-overview/) · [Tongji recruit training notes](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/tongji-rm25-training-overview/) · [All posts](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/) · [Site source (GitHub)](https://github.com/SEU-CX-RM-Solaris/solaris-blog-rm-seu-cxxy) · [Team site](https://seu-cx-rm-solaris.github.io/solaris-rm/) |
| ⭐ [Directory of 387 open-source RoboMaster repos by topic and school](https://seu-cx-rm-solaris.github.io/rm-open-source-leaderboard/) | website | Catalog of code, drawings and projects from GitHub, Gitee and the RoboMaster forum. Groups: official, vendors, community tools, mechanical, teams by school, individuals and forum posts. Lists 82 teams. Snapshot from September 2026. | Solaris (Southeast University Chengxian College) · 2026 · MIT | [Same list as Markdown](https://github.com/SEU-CX-RM-Solaris/rm-open-source-leaderboard/blob/main/open-source-solutions.md) · [Source repo](https://github.com/SEU-CX-RM-Solaris/rm-open-source-leaderboard) |
