# South China Agricultural University Taurus: RMUC 2021 season plan

<!-- source: https://bbs.robomaster.com/article/7704 -->
<!-- section: team-admin/season-plans -->
<!-- about: Taurus's RMUC 2021 season plan: targets for each robot, budget, sponsor tiers, attendance rules, training calendar and trainee tests. -->

Full season plan dated November 2020 by team Taurus of South China Agricultural University for RMUC 2021, aiming for at least the national top 32. It covers robot goals, staffing, training, budget, sponsorship and team rules. Later seasons changed the rules it relies on, so treat the robot sections as history.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202011/28/150917c8l84xbs8l8ne8ss.attach/华南农业大学%2BTaurus战队%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/7704) · 85 pages · Taurus, South China Agricultural University · 2021

## Key points

- Infantry plan: one double-barrel robot as main damage dealer, plus a normal one for support and the power rune. Both feeder wheels and magazines sit above the yaw axis but below pitch, which unloads the pitch axis and lowers the center of gravity.
- Infantry targets: 2.5 m/s average within the power limit and 3.6 m/s peak with supercapacitor, 95% power use, 200 drops off a 200 mm step, 100 ramp jumps, 100 high-speed collisions, and a 6 x 6 cm spread at 3 m and 15 m/s.
- Auto-aim plan: second-order Kalman filter for prediction, multi-frame armor tracking to fix last year's dropped frames, and light-bar angle changes to time shots at spinning robots. Exposure is tuned from the light bars' saturation and brightness, like a photographer's gray card.
- Hero plan: feed from below through the yaw axis, with the magazine in the rear chassis, a 1:1 timing belt yaw drive, carbon fiber plates and a POM ammo tube. Pitch range is -15 to 45 degrees for lob shots; the gimbal and shooter should weigh 15% less than in 2020.
- Engineer plan: two-stage lift, half pneumatic and half electric, with a two-axis ore gripper. A color camera reads the ore's R mark so the code side can be turned the right way. The mechanism must survive 300 grabs in a row without visible deformation.
- Dart plan: motor-driven sled pulled by steel cable, with a parcel-locker latch as trigger and front loading like a mortar. Targets are loading and charging within 5 s, no more than 1 degree of launcher shake and a 60% hit rate.
- Automatic infantry plan: A* global planning, TEB local planning, UWB or visual SLAM with gyro correction, and a decision tree that takes gimbal operator commands. Target position error is within 0.1 m at about 2.5 m/s.
- Money: about 92,000 yuan available (50,000 advisor funds, 20,000 sponsors, 20,000 member contributions, 2,000 project income) against a 200,000 yuan sponsorship goal. Estimates include 25,000 for two infantry, 20,000 for the drone and 30,000 for travel and other costs.
- Sponsor tiers: naming rights from 100,000 yuan and brand partner from 50,000 yuan, each with listed benefits. The team ranks contact methods as meeting in person, phone, WeChat, then email, and warns against promising what it cannot deliver.
- Attendance: technical members cover two 2-hour weekday shifts plus 9 h each weekend, rising to 12 h from week 10. Operations members do half of that. Clock-in is by Bluetooth. Missed weekend hours can be made up within a week if the member applies in advance.
- Trainee tests are concrete. Embedded trainees solder a minimum system board, build a temperature-controlled fan and heater, write cascade PID for a motor, then restore deleted code and zeroed parameters on an old robot. Vision trainees detect cars, not pedestrians, in traffic video.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Team culture and season goals |
| 9-10 | Team's reading of the 2021 rule changes |
| 11-13 | Infantry needs, design and targets |
| 14-15 | Automatic infantry |
| 16-18 | Hero |
| 19-21 | Engineer |
| 22-24 | Sentry |
| 25-28 | Drone and dart system |
| 29-32 | Radar station and practice field |
| 33-41 | Team structure, job descriptions, culture |
| 42-45 | Funds, equipment, collaboration tools |
| 46-50 | Links to open-source designs and courses |
| 51-55 | Finance process and training calendars |
| 56-65 | Publicity and sponsorship plans, budget |
| 67-74 | Review, progress, attendance and purchasing rules |
| 75-82 | Recruiting, training and trainee tests |
| 83-85 | Meeting and equipment safety rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
