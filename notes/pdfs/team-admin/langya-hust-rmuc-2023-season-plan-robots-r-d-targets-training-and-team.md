# Langya (HUST) RMUC 2023 season plan: robots, R&D targets, training and team rules

<!-- source: https://bbs.robomaster.com/article/9225 -->
<!-- section: team-admin/season-plans -->
<!-- about: HUST Langya's full RMUC 2023 season plan, with goals, budgets and staffing per robot, R&D targets, training plans and team rules. -->

The 114-page plan that HUST's Langya team published in December 2022 for RMUC 2023. It covers every robot, R&D goals, staffing, budgets, training and team rules. It is a plan, not a results report, and it relies on 2023 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/19/164003afk56r3cwk4oaop4.attach/华中科技大学%2B狼牙%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9225) · 114 pages · Langya, Huazhong University of Science and Technology (HUST) · 2023

## Key points

- Goals: hold a regional top 8 and reach the national top 16, with regional runner-up and a first national top 8 as the stretch. The team calls its 2022 level average and names algorithms as its weak spot. It wants 500 recruiting sign-ups and 60 trainees.
- Balancing infantry is a high priority, in two versions: a five-bar wheel-legged robot with Unitree A1 motors, LQR control and Webots simulation, meant to jump over 20 cm, and a two-wheel robot with a sliding mass that shifts its center of gravity. Chassis budgets are 20,000 and 15,000 yuan.
- The sentry, newly a ground robot in 2023, starts on omni wheels and moves to swerve once CAN bus load is solved. The swerve draft uses M3508 drive motors sunk into the wheel hubs, GM6020 steering motors and parallelogram suspension. Steering motors now count toward chassis power, so efficiency is a concern.
- Sentry navigation builds on 2D LiDAR mapping with Cartographer. The radar station would help set the sentry's starting position and guide it home. About 0.5 m accuracy is judged enough when attacking. They chose behavior trees over reinforcement learning because trees are predictable and easier to debug.
- The hero moves from gooseneck to side ammo feed for more pitch space and fewer jams. To stop double shots, a pusher would load each projectile straight into the friction wheels. Two options are to be tested: an M3508 crank-slider, or a small electric cylinder that manages one push every 0.6 s.
- The engineer plan uses three linear and three rotary axes to reach the harder ore exchange levels, plus a suction cup and a lift to the 1000 mm height limit. The rescue claw and obstacle block lifter merge into one air-cylinder linkage to save space.
- The dart launcher had two-stage friction wheels and held four darts. For 2023 the team plans to test rubber band launch, because friction wheels limit where a guided dart's fins can go. It also plans a rotary reloader, a large homemade yaw bearing, an infrared laser for ranging, and foamed PLA darts.
- The drone targets a stable hover, a frame under 12 kg and at least 85% hits on small armor plates at 8 m, helped by auto-aim and optical flow positioning. The radar station would use a stereo pair built from industrial cameras, plus a detector such as YOLOv7, to locate enemy robots.
- Auto-aim moves from HOG+SVM, which was sensitive to lighting, to YOLOX changed to output four armor plate corners and run with OpenVINO. The old set of over 30,000 images was low-exposure digits only and caused overfitting. An auto-labeling script gets about 80% right, so people still check labels.
- Electrical faults they admit: the supercapacitor board is inefficient below 11 V, drone battery-sharing MOSFETs can burn out when pack voltages differ too much, and a sudden friction wheel stop resets the gimbal board and burns TVS diodes. A two-way buck-boost supercapacitor board is planned.
- Money and purchasing: about 400,000 yuan from the school, 50,000 left over from past competitions and 30,000 from course funding. Reimbursement runs on a two-week cycle, and the team pays large costs directly so members do not have to front their own money.
- Team rules are detailed enough to borrow: at least 16 hours a week for main members and 10 for trainees, less in exam weeks, and 15-minute project meetings at least twice a week. Reward points buy merchandise, and a separate 100-point conduct score drops for a messy lab, with yellow and red cards for serious cases.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | Season goals and how progress is tracked |
| 13-24 | Infantry and balancing infantry: needs, changes, staffing, budget |
| 25-29 | Sentry: rule changes, chassis and gimbal options, budget |
| 29-32 | Hero: needs, changes, budget |
| 32-36 | Engineer: ore handling, rescue, budget |
| 37-40 | Dart and dart launcher |
| 40-46 | Radar station and drone |
| 46-51 | Operator screen overlays for each robot |
| 51-58 | Mechanical R&D: dart, engineer, hero feed, swerve, adaptive suspension |
| 58-64 | Supercapacitor, power boards, arm control, simulation, test software |
| 64-71 | YOLOX auto-aim, dataset labeling, sentry navigation and decisions |
| 71-86 | Team roles, recruiting and training plans by group |
| 87-99 | Resources, collaboration tools, reference links, purchasing |
| 100-103 | Publicity and sponsorship plan |
| 104-113 | Team rules: reviews, attendance, rewards, penalties, inventory, meetings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
