# Balancing Infantry Season Plan, 2022 Singles Event, Evolution (Guilin Univ. of Elec. Tech.)

<!-- source: https://bbs.robomaster.com/article/8751 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: 2022 plan for a jumping wheel-legged balancing infantry: leg design, CAN FD electronics, LQR control, tests, schedule and a 24,835 RMB budget. -->

Season plan by team Evolution for a jumping wheel-legged balancing infantry in the 2022 university singles event (racing and power rune shooting). Dated December 2021; it is a plan with no test results, and rule figures are from 2022, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/17/152113z8g4xl3po5ph8669.attach/2022RoboMster%20%E5%B9%B3%E8%A1%A1%E6%AD%A5%E5%85%B5%E5%8D%95%E9%A1%B9%E8%B5%9B%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8751) · 18 pages · Evolution, Guilin University of Electronic Technology · 2022

## Key points

- Rule reading for 2022: balancing infantry got a 100 W chassis power limit, 20 W more than normal infantry. The race includes a 17 degree ramp jump, so the team wants a supercapacitor. The shooting task starts with 50 projectiles, fired from a rotating, uneven platform; the team wants about 30 m/s muzzle speed for accuracy.
- Leg design: two legs with a drive wheel at each ankle, meant to jump, flip and act as active suspension. Unitree A1 joint motors were chosen from peak torque in Adams simulation; the wheel hub motors come from Benmo (Direct Drive Tech).
- The knee is passive and gets a torsion spring, which takes static load off the joint motors and leaves torque for jumping. The team expects assembly error to make real spring torque differ from theory, which complicates control.
- Electronics are split into chassis and gimbal units, each with one power distribution board and one main controller, so boards and code can be shared across robots. Boards have reverse-polarity, overvoltage and surge protection.
- Chassis and gimbal talk over CAN FD because one frame carries 64 bytes instead of 8, which cuts interrupts. The STM32F427 lacks CAN FD, so an MCP2517FD bridges it from SPI; an STM32H7 was rejected as costly and more than needed.
- Control uses LQR on an STM32F4, with a BMI088 IMU and roll-axis compensation through leg length. The team picked LQR for its low computing load, but notes it depends on an accurate model.
- Power rune vision: the areas of two bounding rectangles separate the armor plate from the center R, and pixels between them show if it is a target. Prediction correlates samples with sine and cosine to get period and phase.
- Planned acceptance tests: a drop from ring-shaped high ground height, self-recovery after falling, driving over about 20 mm bumps without heavy video shake, and jumping onto a 200 mm step.
- Schedule: about six weeks of study and first drawings, four weeks of simulation and building, then about twelve weeks of tuning in the order balance, roll stability, jumping, gimbal fitting and first revision. The text says 7 members, but the role table names nine besides advisers.
- Budget is 24,835 RMB for one robot. Large items are two joint motors (5,000 for the pair), a Jetson NX (6,640) and a Dahua industrial camera (2,580). Planned funding is 30,000 from the school and 5,000 from sponsors.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis and key technical needs |
| 3-4 | Leg, knee spring and motor selection |
| 4-5 | Power boards, main controller and CAN FD choice |
| 5-7 | Hardware layout, board risks and BMI088 IMU |
| 8 | LQR control plan and power rune algorithm |
| 9-10 | Test plans by group |
| 10-11 | Schedule by phase and week |
| 11-13 | Team roles and team building |
| 13-15 | Parts list and cost for one robot |
| 15-16 | Funding plan |
| 16-17 | References and what the team took from each |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
