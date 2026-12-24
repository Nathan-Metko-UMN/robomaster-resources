<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# YIHENG (Beijing Institute of Technology, Zhuhai)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 15 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [17 mm supply station design notes and ball-drop mechanism CAD](https://bbs.robomaster.com/article/4304) | CAD | SolidWorks 2016 files for a two-gate dispenser that drops about 60 balls per infantry visit, and more once over 200 are stocked. Explains why a drive-through, one-robot layout beat the team's first two-robot station in 2017. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2018 |  |
| [Mechanical design habits from a retired team member: part numbers, drawings, clearances](https://bbs.robomaster.com/article/4361) | article | Advice from a 2017 member: number parts by scheme, put tolerances and roughness on drawings, model screws and washers to catch interference, agree wiring paths early, and follow set steps to mount linear rails. | YIHENG (Beijing Institute of Technology, Zhuhai) |  |
| [Robot assembly tips: threadlocker, witness marks, lubrication, chip cleanup](https://bbs.robomaster.com/article/4396) | article | How to stop screws falling out in matches: where to apply 222 or 243 threadlocker, plus a pen line across head and surface to reveal loosening. Also covers greasing shafts and rails, and clearing metal chips before power-on. | YIHENG (Beijing Institute of Technology, Zhuhai) |  |
| [RM2021 drone design summary from BIT Zhuhai](https://bbs.robomaster.com/article/8566) | report | PDF summary of the team's 2021 aerial robot design. The author says the full files and a demo video are in the comments under the post. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2021 | [English notes](../../notes/pdfs/mechanical/bitzh-beijing-institute-of-technology-zhuhai-drone-design-summary-rm20.md) · [2021 aerial robot design summary (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/31/225556na4kwxok4uzwa8xa.attach/2021北理珠高巨毅恒空中机器人设计汇总.pdf) · Full files and video are linked only in the forum comments |
| [RM2019 drone mechanical design from BIT Zhuhai](https://bbs.robomaster.com/article/6392) | CAD | Mechanical files for the drone flown at the 2019 finals, with a PDF design document attached to the post and the rest of the files on Baidu Pan. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2019 | [English notes](../../notes/pdfs/mechanical/drone-design-notes-beijing-institute-of-technology-zhuhai-bitzh-rm2019.md) · [Design document (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/25/160712xlz0gijbgb0bhr57.attach/RoboMaster%202019%20北京理工大学珠海学院%20高巨毅恒战队%20空中机器人开源说明文档.pdf.pdf) · [Baidu Pan (code by0o)](https://pan.baidu.com/s/1MQrw9FBxT5ruyFWwUBKJhQ) |
| [Sentry gimbal with tangential feed into vertically stacked friction wheels](https://bbs.robomaster.com/article/4302) | CAD | SolidWorks 2016 files. The feeder pushes 17 mm balls straight into upper and lower friction wheels to cut firing delay. Notes cover 45 mm PU wheels at 57.6 mm spacing, pitch axis alignment, and a spin test that gave only slight lift. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2018 | [Tangential vertical feed CAD (RAR)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201803/18/204903lz2bxa4xqdfxkx5t.rar/切线垂直供弹.rar) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Simple gravity compensation formula for gimbal pitch](https://bbs.robomaster.com/article/1894463) | article | Feedforward term added to the PID speed loop output for pitch axes that are not balanced. Gives the C formula, derivation, tuning steps, and a way to calibrate the torque factor for current-controlled motors such as the GM6020. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2026 · CC BY-NC-SA 4.0 | [Demo video (Bilibili)](https://www.bilibili.com/video/BV17Y7K6dEFC/?spm_id_from=333.1387.homepage.video_card.click) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Power rune test videos with 2021 variable-speed rotation, red and blue](https://bbs.robomaster.com/article/7845) | dataset | Footage of a home-built power rune turning at the sine-wave speed introduced for 2021. Covers red and blue sides at normal and low exposure. The authors warn of stutter and brief moments with two target plates lit. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2021 | [Baidu Pan (code cz83)](https://pan.baidu.com/s/1U2b0RkvCoDqXglVag17NwA) |
| [BIT Zhuhai RM2019 infantry vision: armor and power rune](https://bbs.robomaster.com/article/6393) | code | C++/Qt/OpenCV 3.4.6 code used at the 2019 finals. Switches between short and long lenses, about 1 ms per armor frame and 1.5 ms per rune frame. README covers the algorithms, serial protocol and a live plotting tool. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2019 | [GitHub repo](https://github.com/Brauzz/YIHENG_ZHBIT_VISION) · [PC and industrial camera setup guide (PDF)](https://github.com/Brauzz/YIHENG_ZHBIT_VISION/blob/infantry/tutorial.pdf) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2026 sentry navigation: Point-LIO, A* with MINCO, and MPC (Yiheng)](https://github.com/normaldreammaker/YH_Sentry_nav_2026) | code | ROS 2 Humble C++ stack using a Livox MID-360. small_point_lio gives odometry and mapping, A* plus a safe corridor and MINCO builds the trajectory, and an MPC node sends velocity commands over serial. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2026 · Apache-2.0 | [Repo notes](../../notes/repos/normaldreammaker-yh-sentry-nav-2026.md) · [small_point_lio (Point-LIO odometry submodule)](https://www.yanceymc.cn/gitea/Yancey/small_point_lio) · [livox_ros_driver2 (LiDAR driver submodule)](https://github.com/Livox-SDK/livox_ros_driver2) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Beijing Institute of Technology, Zhuhai: Yiheng RM2018 recruiting plan with mini contest](https://bbs.robomaster.com/article/3510) | article | Dated schedule of posters, robot demos, hands-on driving and a month-long mini infantry contest supported by 20 3D printers, with equipment for most events. Targets 400 sign-ups, cut to 100 and then 40 over two rounds. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2018 |  |
| [Yiheng team: recruiting through a mini infantry robot campus contest, 2018 season](https://bbs.robomaster.com/article/3654) | article | Used a campus mini infantry robot contest with over 400 sign-ups to teach new students and spot recruits. Lists article read counts, booth and canteen publicity, and organizer notes. Links WeChat posts, including a mini car build guide. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2018 | [Mini car build guide (WeChat)](http://mp.weixin.qq.com/s/08DAFwryOa8weKowh-OEeg) · [Mini infantry contest opening recap (WeChat)](http://mp.weixin.qq.com/s/NGuHMeLeImK7R6KFHyuAWw) · [Contest build story (WeChat)](http://mp.weixin.qq.com/s/Zai-FVDT4SUGPV5KA6wjqw) · [Contest preview (WeChat)](https://mp.weixin.qq.com/s/gl5oOz_h_T5FCTflXrE0Ig) · [Info session article, Sept 18 (WeChat)](https://mp.weixin.qq.com/s/8dH676tMu1iyryY0zkNKZA) · [Info session article, Oct 24 (WeChat)](http://mp.weixin.qq.com/s/iPmcbXz8FpY_-xpe54CqQA) |
| [RMUC 2020 season plan: Gaoju Yiheng, Beijing Institute of Technology, Zhuhai](https://bbs.robomaster.com/article/6683) | PDF | 2020 season plan PDF, posted November 2019. The authors note that it is limited in scope and leaves out many details. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2020 | [English notes](../../notes/pdfs/team-admin/rmuc-2020-season-plan-gaoju-yiheng-team-bit-zhuhai.md) · [2020 season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201911/28/195640rwqxs8ntbw8suzme.attach/北京理工大学珠海学院高巨毅恒战队赛季规划.pdf) |
| [Mini infantry car assembly guide for a campus contest](http://mp.weixin.qq.com/s/08DAFwryOa8weKowh-OEeg) | article | Photo steps for assembling a small acrylic car with a servo-driven turret. Lists M3 screw sizes and counts, and covers the circuit board, battery box, three motors, rollers and wheels. No CAD or code. | YIHENG (Beijing Institute of Technology, Zhuhai) |  |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [BIT Zhuhai tracked hero clip, in the official 47-video RMUC 2025 playlist](https://www.bilibili.com/video/BV1hQ7ZzyE7s/) | video | Opens a 42 s official clip on BIT Zhuhai's tracked hero. The same 47-video playlist has a wheel-legged hero (15 s), a 7-axis arm engineer (65 s), a track-climbing engineer, an active rocker suspension engineer and a guided dart, plus match highlights. | YIHENG (Beijing Institute of Technology, Zhuhai) · 2025 | [Wheel-legged hero, SJTU Jiaolong](https://www.bilibili.com/video/BV1rJJaztEqX/) · [Hero design, NUAA Changkong Yufeng](https://www.bilibili.com/video/BV1jY7gzpECt/) · [7-axis arm engineer, HIT I Hiter](https://www.bilibili.com/video/BV15ijszXELo/) · [Track-climbing engineer, GUET](https://www.bilibili.com/video/BV1fbEjzGEve/) · [Active rocker suspension engineer, NJUST Alliance](https://www.bilibili.com/video/BV17RjqzFEcU/) · [Engineer design, NCUT Dream Team](https://www.bilibili.com/video/BV1PMEyzhE3u/) |
