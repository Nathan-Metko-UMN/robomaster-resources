# RoboMaster 2018 Summer Camp Group 2 technical report: autonomous ammo-box robot

<!-- source: https://bbs.robomaster.com/article/5523 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: 2018 summer camp report on an autonomous infantry that finds, grabs and unloads ammo boxes, with candid notes on gripper, vision and navigation failures. -->

Technical report by Group 2 of DJI's 40-day 2018 university summer camp. They rebuilt the official ICRA AI Challenge infantry to fetch ammo boxes and fight without an operator. Old: the task and field were specific to that camp, so use it for design lessons, not rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/22/142326m2qg5waakm2xcas4.attach/2018%E5%A4%A7%E5%AD%A6%E7%94%9F%E5%A4%8F%E4%BB%A4%E8%90%A5-2%E7%BB%84-%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5523) · 48 pages · RoboMaster 2018 Summer Camp Group 2 · 2018

## Key points

- The rear gripper has three motions: lift, flip and clamp. An M2006 drives the clamp through a timing belt whose two sides move in opposite directions. Jaws open to 336 mm and stop at 185 mm for a 200 mm wide foam box, which leaves room for vision error.
- Jaw plates are doubled and toothed so the teeth sink into the foam. Carbon tubes with linear bearings replaced rails to save weight, at the cost of slight flex under belt tension. A DS945MG servo (listed as 50 kg/cm) flips the box.
- The clamp motor stalled when it could not reach its target position, then rebooted with a wrong home position. The team recommends an air cylinder instead, since its stroke is fixed and its control is simpler.
- With the stock front suspension axle removed, the robot drifted and its wheels slipped; the lower weight also played a part. They advise adding suspension back, and making the body smaller so the planner can use narrow gaps.
- Firmware runs FreeRTOS on an STM32F427. To stop motor shake and overshoot they used segmented PID: high P for large errors, then lower P and higher I near the target. Ramping the wheel-speed error by a factor from 0 to 1 reduced wheel slip at startup.
- Having the onboard computer send motor angles lost about 10% of packets even with repeated sends, and its sleep timing was unreliable. The fix was to send only a mode (look or grab, upper or lower box) and let the embedded controller run the sequence.
- HSV color plus Hough circles failed at range and in changing light, so they moved to YOLOv3 at 800x800 with about 600 images. Phone photos trained poorly; frames from the robot's own camera, including partial and multiple boxes, worked better.
- YOLO could not detect boxes at very close range, so the robot stops about 20 cm away and centers with a P-only loop. Keeping only the largest detection above a minimum area rejects distant boxes.
- Navigation uses AMCL with LiDAR and odometry, A* for the global path and timed elastic band for the local path. UWB was turned off after bad positions drove the robot into walls; the organizers blamed a mismatched map origin. A LiDAR mounted too low saw ammo boxes as obstacles.
- A behavior tree runs each robot: the lead robot goes for the buff first, while the other collects ammo and then patrols. The two do not communicate after roles are set at the start, so they collided easily in matches.
- A timeout frees the robot if the photoelectric sensor never triggers, but resetting the claw mid-grab then wedged it against the wall and cost two matches in the finals. The planned fix, driving forward a little before resetting, came too late to test.
- The team was unhappy with its result. It blames redesigning from scratch between phases, members leaving early (six remained), poor task assignment, and basic errors such as cutting power before code finished compiling.

## Where to look

| Pages | Topic |
|---|---|
| 3-7 | Mechanical design: gripper, chassis changes, ammo bin |
| 7-12 | Assembly drawings and 165-item parts list |
| 13 | Mechanical improvements the team would make |
| 13-16 | Firmware structure and control modes |
| 17-21 | Grab sequence and motor control |
| 21-23 | Shooting modes, segmented PID, wheel slip fix |
| 24-27 | Algorithm overview, localization, navigation |
| 27-33 | Ammo box detection: OpenCV, then YOLOv3 |
| 33-42 | Alignment, grab logic, timeouts, failure cases |
| 42-44 | Behavior trees for the two robots |
| 44-46 | Role selection by LiDAR, open issues |
| 47 | Team's own review of what went wrong |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
