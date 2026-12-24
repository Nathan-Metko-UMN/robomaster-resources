# Stellaris (Guilin University of Technology) 2022 engineer ore-mining season plan

<!-- source: https://bbs.robomaster.com/article/8747 -->
<!-- section: team-admin/season-plans -->
<!-- about: Season plan for a 2022 ore-mining engineer robot: low wide chassis, side gripper, falling-ore catch, chain lift, schedule and a budget of about 12,900 yuan. -->

19-page plan by team Stellaris, Guilin University of Technology, for its 2022 engineer robot in the ore-mining event, dated December 2021. It covers design, schedule, staffing and budget, but no test results. The design is built around the 2022 ore and resource island rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/16/201149aunelbskdbsxb833.attach/%E6%A1%82%E6%9E%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6stellaris%E6%88%98%E9%98%9F%E5%B7%A5%E7%A8%8B%E9%87%87%E7%9F%BF%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8747) · 19 pages · Stellaris, Guilin University of Technology · 2022

## Key points

- 2022 rule changes behind the design: maximum extended size grew from 1000x1000x1000 to 1200x1200x1000 mm. Gold ore at slots 2 and 4 drops into grooves on the resource island, slots 1 and 5 hold tilted and upside-down ore, and one ore lies on the ground. The goal is to exchange all five within three minutes.
- The team admits its previous engineer tipped over easily: the chassis was tall, the wheelbase short and the mass concentrated high in the center. The fix is a lower, wider chassis near the size limit, with trailing-arm suspension and redesigned shock absorbers for the bumpy road.
- Lowering the chassis meant dropping the old mecanum wheel drive layout, so a new coupling was needed. They chose a clamping type based on Northeastern University's 2021 engineer, to keep shafts aligned and prevent slipping.
- The gripper moves from the front to the side. Facing forward, the mecanum wheels ran parallel to the ridges of the bumpy road, so the robot could not strafe reliably to line up with silver ore.
- Gripper pitch changes from a chain drive that often seized to two 3508 motors, following Shenzhen University's 2021 engineer, plus an encoder for angle control. Timing belts pull ore in, and vacuum generators with suction cups are the backup for ore stuck in the island grooves.
- Catching falling ore uses an Omron E3Z-D62 photoelectric sensor to trigger the air cylinders. The trigger is a pure hardware circuit because an RTOS task might not be scheduled in time; the microcontroller only enables or disables it. Vision is planned to line the robot up with the island.
- The lift keeps a chain drive but is widened to leave room for ore storage in the middle. A common shaft in vertical bearing blocks, driven by 3508 motors, keeps the left and right sides level.
- Electronics: RoboMaster A board, chosen for its many configurable I/O pins, with FreeRTOS, SMC SY3120-5LZD-M5 solenoid valves switched by relays, and cascaded position and speed PID. Listed risks include loose jumper wires, CAN connectors falling off and relay failure disabling the cylinders.
- Budget estimate by module, in yuan: gripper 2,200; chassis 3,000; vision 2,000; ore storage 500; rescue 1,000; lift 3,000; connectors and bearings 1,200. That adds up to 12,900, with some parts, such as the 3508 motors, already owned.
- Six members run the project: three mechanical, two embedded control, one vision. Concept work starts October 25, chassis drawings finish by November 22, full assembly is planned for December 28 to January 3, and operator training and iteration run February 20 to May 1.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Rule changes and function-by-function design table |
| 4-5 | Chassis: suspension, coupling, rescue card device |
| 5-6 | Gripper, ore storage and lift design |
| 6-8 | Electronics, valve and sensor choices, risk table |
| 8-9 | Software structure, hardware catch trigger, PID |
| 9-10 | Test plan by group and period |
| 10-12 | Week-by-week schedule |
| 12-15 | Group tasks, team roles and requirements |
| 15-16 | Team principles and goals |
| 16-17 | Parts list and budget by module |
| 18-19 | Funding, expense approval and reimbursement |
| 19 | Reference robots: 2019 Shanghai Jiao Tong, 2021 Northeastern and Shenzhen |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
