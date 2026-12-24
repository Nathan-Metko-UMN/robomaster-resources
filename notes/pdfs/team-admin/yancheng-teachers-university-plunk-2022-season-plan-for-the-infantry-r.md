# Yancheng Teachers University PLUNK: 2022 Season Plan for the Infantry Racing and Shooting Event

<!-- source: https://bbs.robomaster.com/article/8744 -->
<!-- section: team-admin/season-plans -->
<!-- about: A small new team's 2022 plan for one infantry robot in the racing and power rune shooting event, with design choices, schedule, budget and attendance rules. -->

Season plan by the small, newly founded PLUNK team for one infantry robot in the 2022 infantry racing and smart shooting event. Dated December 2021, while the robot was still being designed and built, so it holds plans and no test results. The final rules for the moving platform were not out yet.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/16/142508sj751147n567pqz6.attach/%E7%9B%90%E5%9F%8E%E5%B8%88%E8%8C%83%E5%AD%A6%E9%99%A2%E5%8B%87%E6%B0%94PLUNK%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8744) · 19 pages · PLUNK, Yancheng Teachers University · 2022

## Key points

- Rule reading: after 3 s on the activation point, one power rune plate lights up and must be hit within 2.5 s. New for 2022 was a rotating, heaving platform at that point, so the team put gimbal stability, shooter accuracy and target tracking first.
- Route logic: occupying points A, B and C in order gives a large barrel cooling buff. The way there has two gentle slopes and one ramp jump, so the team wanted a light robot that survives landings.
- Shooter plan: two friction wheels on M3508 motors, 12-14 mm apart, for 17 mm projectiles. Ammo feeds from the top through a closed rigid tube to limit jams, with an eight-claw feeder wheel to avoid empty shots.
- Gimbal plan: pitch from 15° down to 45° up, 360° yaw through a slip ring, and an RA9008 crossed roller bearing on yaw. GM6020 motors drive the axes. Roll and Z axes were added to cope with the moving platform.
- Chassis plan: mecanum wheels in an O layout, a bolted (not welded) aluminum square tube frame, a fiberglass shell with carbon plate at key spots, and bumpers around wheels and motors.
- Manufacturing lesson: the supplier said their parts were too small to 3D print at size and would need thicker prints sanded down by hand. Without the tools or skill for that, the team paid for machining instead.
- Vision plan: an Intel NUC and a 1.3 MP global shutter camera (MV-SUA133GC-T). Classical image processing finds the whole rune arm, then a network such as YOLOv5 checks only the arm tip, to stay robust with less code.
- Control plan: a simple scheduler that runs each task once its period has passed, a supercapacitor with closed-loop limiting of chassis current, and MPC in place of PID on the gimbal. The document gives no tuning or test data for any of these.
- Budget: 14,000 for mechanical parts, 10,000 for computer, camera and boards, and 2,000 for tools and field (currency not stated, presumably RMB). Planned funding was 20,000 from members and 16,000 from the school.
- Team rules: at least 8 h of group work a week, or 4 h in exam weeks. Hours count only if at least half the group is present, and a shortfall is deducted double the next week. Each recruit gets one experienced member as a mentor.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis and season priorities |
| 4-6 | Mechanical design: shooter, gimbal, wheels, shell, frame |
| 6 | Hardware choices, machining versus 3D printing, camera |
| 6-7 | Embedded control: scheduler, supercapacitor, gimbal, MPC |
| 7-8 | Vision plan: classical methods plus deep learning |
| 8-9 | Fault finding and testing approach |
| 10-11 | Official dates and weekly schedule |
| 12-13 | Team structure and role requirements |
| 13-16 | Team building, publicity, work rules, attendance, training |
| 17 | Budget and funding |
| 18 | Open-source vision references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
