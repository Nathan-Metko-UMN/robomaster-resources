# TUP vision group: training plan, hardware selection and YOLO tricks (Liaoning exchange, 2022)

<!-- source: https://bbs.robomaster.com/wiki/697214/8831 -->
<!-- section: team-admin/training -->
<!-- about: Two-year vision training calendar, camera and computer selection advice, and YOLO training tips from team TUP's 2022 exchange talk. -->

Slides from a March 2022 Liaoning regional exchange by the vision group of team TUP. They cover recruiting, a two-year training calendar, camera and computer selection, and neural network training tips. Hardware picks and competition dates are from 2022, so check them against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/02/164914hn72aldl5n5nlynl.attach/TUP2022%E8%BE%BD%E5%AE%81%E5%88%86%E4%BA%AB%281%29%281%29.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8831) · 34 pages · TUP, Shenyang Aerospace University · 2022

## Key points

- First semester: recruiting ends in late September, a 7-day holiday crash course follows, then OpenCV/C++ and Git until mid-November. An internal contest then pairs vision recruits with mechanical and embedded members.
- Winter break: recruits study linear algebra, probability and filtering, then reproduce an open-source program and draw its flowchart before a group walkthrough.
- Second semester: recruits first take over the team's old classical vision code and tune auto-aim with embedded members by late March. Neural networks start in late April, with a YOLOv5s6 armor plate detector due in mid-May.
- Second year: members learn ROS2 in September, build the season's core framework from late October to early December, then alternate joint testing and bug fixing. A one-click startup script is due in May.
- Training rules: set the pace by slightly above-average recruits, give slower ones more time, and put solid basics ahead of speed. Teach across groups to cut communication cost, and plan holidays in detail.
- Hardware rules: keep existing equipment until the algorithm outgrows it or it is too big for the robot. Weigh SDK quality, do not shrink size at the expense of cooling, and do not pay for unneeded features.
- 2022 hardware picks: NUC11 as the best-value computer, with Jetson NX and AGX seen as the future direction. Auto-aim used a Daheng 139 camera; the power rune called for a global-shutter USB camera with a long lens. The IMU was a BMI088.
- Radar station flow: a PP-YOLO model looks for armor plates and labels them by color. Field landmarks of known size give robot positions, which feed an operator minimap and warnings when enemies enter the outpost or base zone.
- Dart guidance concept: look for the outpost or base in the image, estimate distance and velocity, then correct heading from the target's offset from image center. One of two variants waits for an accelerometer to detect the top of the flight.
- YOLOv5 tips: use a larger imgsz for small features and a smaller one for large features. Adding one CoordConv layer to the backbone improved regression in their tests, though no figures are given.
- Augmentation tips: mosaic plus rotation can push large targets such as the power rune out of frame, so augment offline and mask or delete those labels. Avoid flips, because text and Bayer demosaicing make mirrored images unrealistic.

## Where to look

| Pages | Topic |
|---|---|
| 3-12 | Recruiting: group structure, pitch to new students, presentation rules |
| 14 | Training calendar: first year, first semester |
| 15 | Flowchart of the robot vision program (auto-aim and power rune) |
| 16-17 | Training calendar: first year, second semester and summer |
| 18-19 | Training calendar: second year |
| 20 | Principles for writing a training plan |
| 21 | Reading list and vision resource sites |
| 23-24 | Hardware selection principles and vendor list |
| 25 | Choosing an onboard computer |
| 26 | Choosing an industrial camera |
| 28 | Radar station processing flowchart |
| 29 | Dart vision guidance flowchart |
| 30-33 | Neural network training tricks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
