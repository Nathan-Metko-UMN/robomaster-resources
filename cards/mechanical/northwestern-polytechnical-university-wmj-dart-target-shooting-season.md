# Northwestern Polytechnical University WMJ dart target-shooting season plan, RMUT 2022

<!-- source: https://bbs.robomaster.com/article/8766 -->
<!-- section: mechanical/dart -->
<!-- about: 2022 season plan for a guided dart and friction wheel launcher: ball screw aiming, momentum wheel control, OpenMV guide light detection, schedule and budget. -->

A 12-page plan (dated December 2021) by the WMJ (Water Melon Juice) team of Northwestern Polytechnical University for a guided dart and launcher in the 2022 RMUT dart event. It is a plan, with no test results. It relies on 2022 rules, so check the current dart size, target and guidance rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/28/195749j8t66yao2aooy868.attach/%E8%A5%BF%E5%8C%97%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6WMJ%E6%88%98%E9%98%9F%E9%A3%9E%E9%95%96%E6%89%93%E9%9D%B6%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8766) · 12 pages · WMJ, Northwestern Polytechnical University · 2022

## Key points

- Priorities: first make launch attitude and flight path repeatable, then add guidance. Hitting the outpost reliably comes before attempting the base.
- Launcher aiming: a motor-driven ball screw sets pitch, chosen because the team values its precision and self-locking. Yaw was still open between a geared motor with turntable and a second ball screw, pending tests.
- Launch: friction wheels drive a carrier that holds the dart, giving enough acceleration time for a controlled initial speed. The carrier returns on a loop that must not interfere with the next shot. A rubber-band launcher is also in the schedule.
- Dart body: the old one had no room for control and vision modules. The new one is wider to fit the camera board, shorter to save weight, and has larger wing and vertical tail areas for stability.
- Electronics: two boards linked by serial. An STM32F405RGT6 flight board with gyroscope (MPU6050 named) and H-bridge drives a momentum wheel with a coreless motor; a modified OpenMV board finds the guide light.
- Two vision options are compared: OpenMV4 (STM32H743II, 1 MB RAM, 2 MB flash), which can run the whole guidance program and output PWM itself, or a Banana Pi M2 Zero running Linux with a USB camera.
- Detection: low camera exposure, green color threshold, then filtering blobs by size and shape. A global shutter would reduce motion distortion and allow a second shape check. Single-camera ranging and gyroscope data feed a PID loop.
- Test plan: compare coreless motors on a bench for response speed and adjustment range, tune roll alone, then roll plus pitch. Logs go to an SD card for review after each run. Fins and momentum wheels both remain candidates.
- Budget: about 4,000 for the launcher and 23,000 for the dart bodies (currency not stated, presumably yuan), since cameras and other modules may break in testing. The itemized table differs: 5,000 mechanical, 5,000 hardware, 6,000 tools.
- Staffing is one person each for mechanical, embedded control and vision. Launcher assembly was due by December 13, and automatic feeding plus both aiming axes by January 21, before a one-month break.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Rule analysis and priorities |
| 4-5 | Launcher and dart body mechanical plan |
| 5-6 | Electronics, block diagram, sensor choice |
| 6-7 | Control approach and two vision hardware options |
| 7-8 | Guide light detection and test plan |
| 8 | Schedule |
| 9-10 | Staffing and team structure |
| 10 | Budget and funding |
| 11 | References to other teams' dart designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
