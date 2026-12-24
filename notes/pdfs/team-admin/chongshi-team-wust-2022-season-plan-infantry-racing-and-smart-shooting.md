# Chongshi team (WUST) 2022 season plan: infantry racing and smart shooting event

<!-- source: https://bbs.robomaster.com/article/8736 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 plan for a lightweight infantry robot built for the racing and power rune event, with design reasons, schedule, training plan and itemized budget. -->

Season plan from December 2021 by the Chongshi team of Wuhan University of Science and Technology for one infantry robot in the 2022 single-event contest (race the course, then hit the power rune). It is a plan with no test results, so treat the design claims as intentions and check current rules before reusing numbers.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/14/214648kini4eqe44el1zhe.attach/%E6%AD%A6%E6%B1%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%E5%B4%87%E5%AE%9E%E6%88%98%E9%98%9F%E6%AD%A5%E5%85%B5%E7%AB%9E%E9%80%9F%E4%B8%8E%E6%99%BA%E8%83%BD%E5%B0%84%E5%87%BB%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8736) · 44 pages · Chongshi, Wuhan University of Science and Technology · 2022

## Key points

- Task: drive from A through B and C to D, then activate the power rune with 17 mm projectiles, ranked mainly by time. New for 2022, the firing spot at D rotates and moves up and down. The team picked the ramp-jump route from B to C over the longer diagonal route.
- Field numbers that set the pitch range: firing platform at 945 mm, rune center at 2169 mm, armor plates from 1369 to 2969 mm. Slopes on the team's route are listed as 13 or 15 degrees; the field drawing also labels one 17 degree slope.
- Chassis: 15 mm aluminum square tube with lightening holes, chosen for low weight because this event has no combat. Front and rear carbon fiber axle beams pivot on ball-joint links to keep all four wheels on the ground.
- They dropped swing arms and shock absorbers because the run has only one ramp jump, so the frame takes the landing. The axle suspension is said to weigh slightly less than four independent shock absorbers.
- To stop M3508 shafts bending on impact, they swap the motor's internal thrust ball bearing for an angular contact bearing of the same size and add a coupling and shaft lock. The idea is credited to Shanghai Jiao Tong University's team.
- Gimbal: RA9008 bearing clamped from above and below on yaw, with a 15.5 mm, 24-wire slip ring inside the GM6020. Pitch uses a linkage instead of direct drive: smoother control and easier wiring, but a higher center of gravity.
- Shooter: Snail motors were replaced by M3508 motors without gearboxes, since their feedback makes speed drop during firing easier to correct. It uses custom polyurethane friction wheels, and an added aluminum tube keeps the speed-measuring module aligned.
- Control: one RoboMaster C board (STM32F407) with FreeRTOS runs everything; the team admits this could slow response. A supercapacitor bank rated 1822.5 J charges in about 30 s for short bursts of chassis power.
- Rune vision uses classic OpenCV thresholding and contour filters, PnP for pose and a Kalman filter for prediction. They chose this over deep learning for portability, repeatable results and lower delay. Hardware is a MindVision camera and a DJI Manifold 2-G.
- The budget items add up to about 46,600 yuan (our sum). Largest: official RoboMaster parts 9,353, CNC parts 6,620, lab management and publicity 5,000, lodging 4,800, carbon fiber plate work 3,926, travel 3,200 and industrial camera 3,150.
- Recruiting lesson: third-year students lost focus mid-season to coursework and graduate exam preparation, which hurt results. The new cycle is learn basics in year one, compete in year two, and lead the team in year three.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Event rules, route choice, field slopes and heights |
| 6-7 | Frame, chassis and axle suspension |
| 8-9 | Gimbal, shooter and magazine lid |
| 10-14 | Hardware diagram, part choices, C board and sensors |
| 15-16 | FreeRTOS software design and debugging |
| 17-20 | Rune vision method and why not deep learning |
| 20-22 | Test list, vision test setup and modules |
| 23-24 | Schedule by group, November 2021 to May 2022 |
| 25-26 | Team structure and roles |
| 28-30 | Funding sources and collaboration tools |
| 31-33 | Skill targets and training plans by group |
| 34-35 | Staffing and recruiting |
| 36-37 | Knowledge handover |
| 38 | Itemized budget |
| 39-42 | Purchasing, bookkeeping and reimbursement |
| 43 | References and open-source code used |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
