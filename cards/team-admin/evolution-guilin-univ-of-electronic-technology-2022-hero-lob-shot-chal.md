# Evolution (Guilin Univ. of Electronic Technology) 2022 Hero Lob-Shot Challenge Season Plan

<!-- source: https://bbs.robomaster.com/article/8751 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 season plan for a hero lob-shot robot, with pneumatic and friction wheel options, electronics, aiming methods, test plans and itemized costs. -->

21-page season plan dated 2021-12-17 by team Evolution, Guilin University of Electronic Technology, for the 2022 solo hero lob-shot event. It covers mechanical, electrical, software, test, staffing and budget plans. Old document: check event rules and prices against current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/17/152115p2oo1czzk24t3m52.attach/2022RoboMster%20%E8%8B%B1%E9%9B%84%E5%90%8A%E5%B0%84%E5%8D%95%E9%A1%B9%E8%B5%9B%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8751) · 21 pages · Evolution, Guilin University of Electronic Technology · 2022

## Key points

- Event as the team read it: 2 min 30 s, 15 projectiles, base with 5000 HP, 10 hits from the sniper point to destroy it, so 5 misses at most. Ranking goes by damage, then speed in emptying the ammo, then lowest robot weight.
- Match plan: the better of two runs counts, so run one goes for full damage and run two trades some accuracy for faster fire. The first shot uses auto-aim; the operator then corrects aim after every shot.
- The team favors a pneumatic hero, saying its tests showed air launch suits long lob shots. A striker centers the ball and a quick-exhaust valve releases the pressure. A friction wheel version is also described and budgeted.
- Gimbal: they balance the mass on the pitch axis and drive pitch through a parallelogram linkage because the motor sits off-axis. If the gimbal wobbles off-center when the robot spins in place, they blame part error and re-trim the counterweights.
- Ammo feed: 44 mm spacing is kept in the ball channel, a compromise between friction jams and too much ball movement. Balls can stall in sharp bends, so they build each bend from two tangent arcs of similar diameter.
- Electronics: chassis and gimbal each get one power distribution board and one main controller, linked by CAN FD. The four-layer STM32F427 board adds an MCP2517FD (SPI to CAN FD) because the chip has no native CAN FD.
- Gimbal control: a new BMI088 IMU module with magnetometer and barometer does its own computing and reports by serial. For long shots the position loop switches to the GM6020 absolute encoder, with the gyro kept for the speed loop.
- Two aiming ideas: (1) the operator centers the UI on the upper armor plate and the known height difference gives the pitch, which is steady but needs a few correction shots; (2) use radar station positions, which demands very accurate ranging.
- Test plan: 50 shots per distance at an A4 sheet to measure spread; three sets of 100 shots to find jams, with zero jams per 100 as the goal; gyro drift checked first on a fixed platform, then on the robot. No results are given.
- Budget: 35,487 per friction wheel hero, 37,807 per pneumatic hero (presumably yuan); a separate parts table for both totals 48,014. Pneumatic extras: three air bottles at 680 each and a 640 proportional valve. Costliest item: Jetson NX, 6,640. Funding goals: 10,000 from the university and 20,000 from sponsors.
- Small crew: two mechanical members (gimbal, chassis), two embedded control members (hardware, software) and one vision member. Schedule: gimbal CAD by Nov 1, chassis CAD by Nov 5, assembly by Nov 25, and aiming tests from Dec 20, 2021.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Event rules, match plan, suspension |
| 4 | Gimbal balance, linkage, air and friction wheel shooters |
| 5-6 | Ammo feed spacing, power boards, main controller |
| 6-8 | Hardware block diagram, board risks, sensor choices |
| 8 | IMU module and gimbal control changes |
| 9 | Two lob-shot aiming methods |
| 9-10 | Test plans |
| 10 | Schedule |
| 11-13 | Team structure and work split |
| 13-16 | Budget and per-robot cost lists |
| 17 | Funding and sponsorship timeline |
| 18-20 | References and open-source designs studied |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
