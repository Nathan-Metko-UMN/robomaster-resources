# 2018 RoboMaster University Summer Camp, Group 1 (champion group): technical report

<!-- source: https://bbs.robomaster.com/article/5522 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Champion group's 2018 summer camp report on two autonomous robots: ammo box gripper, motion profiles, barrel heat control, box detection and behavior trees. -->

Technical report by the winning group of DJI's 2018 student summer camp. Two autonomous robots, built on RoboRTS code, grab ammo boxes, take a buff zone and shoot. The localization, navigation and tracking-fire sections are empty headings. The task and field were the camp's own, not RMUC or RMUL.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/22/125327ukoz7t35taijxkrd.attach/2018%E5%A4%A7%E5%AD%A6%E7%94%9F%E5%A4%8F%E4%BB%A4%E8%90%A5-1%E7%BB%84-%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5522) · 35 pages · Group 1, 2018 RoboMaster University Summer Camp (school not stated) · 2018

## Key points

- The box gripper has three motions: clamp (air cylinder on rails), flip (direct-drive 3508 motor) and lift (3508 with 5 mm pitch timing belt on slide rails). The lift is driven from one side only, so its rails tend to bind.
- The first gripper, with carbon tubes in linear bearings as guides, worked better than the second one on slide rails, which developed play and gripped loosely. Cracking 3D-printed parts were fixed by changing the load path through them.
- The chassis has no suspension, so its mounting plates were cut out heavily to let them flex. The team admits the wheels still slip a little and that the heavy gripper called for counterweight they had no time to add.
- Lift, flip and chassis moves use a trapezoidal speed profile as feedforward, with PID correcting the remaining error. Limiting acceleration keeps the mecanum wheels from slipping, which protects odometry; the steps to compute the phase times are given.
- Barrel heat data from the referee system arrived too late for live control. The code reads heat once, works out how many shots are allowed at the highest tested muzzle speed, counts shots with a switch, stops the feeder wheel at zero, then reads again.
- Ammo box detection: threshold the red half-circle mark in YUV, rotate the image 45 degrees, fit a cubic curve to each region, check slope signs and symmetry, then score the fit error. Stated range is up to 300 cm, stable from 5 to 200 cm. OpenCV code is included.
- The global planner forgets obstacles missing from its map while the local planner avoids them, so a robot can loop forever between two routes. The fix was to detect the random blocks at the start and publish a new map that includes them.
- The buff needs 5 s of continuous occupation. Within 1 m of it the robot drops path planning and drives in by PID on its own pose, pushing an opponent off. In tests, collisions could throw the pose estimate off; it held up in the matches.
- The two robots share box states, block positions and maps through ROS multimaster nodes. The next box is chosen by straight-line distance, not path length, which the team notes is not optimal.
- Admitted weak points: the master robot was unstable, so two-robot play appeared only once in matches. Network trouble lost some map data, and remaining ammo is guessed as +50 per grab even if the grab failed.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Gripper versions, drive choices and what went wrong |
| 7-9 | Whole robot layout, frame, weight reduction, open mechanical issues |
| 10-11 | Firmware structure and gripper control logic |
| 12-13 | Trapezoidal motion profile and calculation steps |
| 13-15 | Barrel heat control with delayed referee data |
| 16 | Embedded shortcomings: ammo count, S-curve option |
| 17-18 | Software layers and sequence diagram |
| 18-26 | Ammo box detection, with OpenCV code |
| 26-27 | Behavior tree node lists |
| 27-28 | Why random blocks must be detected; planner loop |
| 28-30 | Taking the buff zone by PID, with ROS code |
| 30-31 | Ammo box selection and resupply logic |
| 31 | Two-robot communication and shared data |
| 32-33 | Message and state definitions |
| 33-34 | Test results and possible improvements |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
