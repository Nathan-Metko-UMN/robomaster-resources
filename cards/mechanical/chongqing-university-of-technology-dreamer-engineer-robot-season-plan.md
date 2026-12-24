# Chongqing University of Technology DREAMER: Engineer Robot Season Plan, 2022

<!-- source: https://bbs.robomaster.com/article/8755 -->
<!-- section: mechanical/engineer -->
<!-- about: 2022 engineer robot season plan with lift, claw, ore flipping and chassis choices, admitted 2021 failures, and a 16,300 yuan budget. -->

Season plan for the engineer robot of team Shiji DREAMER, Chongqing University of Technology, dated December 2021 for the 2022 season. It covers the ore mechanism, lift, chassis, schedule and budget. Old: later seasons changed the engineer rules and ore exchange it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/20/221344dfe9zqydfoo6iye9.attach/%E9%87%8D%E5%BA%86%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20%E5%A3%AB%E7%BB%A7%20DREAMER%20%E5%B7%A5%E7%A8%8B%E9%87%87%E7%9F%BF%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8755) · 38 pages · Shiji DREAMER, Chongqing University of Technology · 2022

## Key points

- Rule changes the team noted for 2022: maximum extended size grew from 1000 to 1200 mm per side, and the engineer single-event challenge added ores lying on the ground and two that must be caught in the air.
- Admitted 2021 mistakes: the lift could not reach the ore on the large resource island, found only after full assembly because no simple practice field existed. Late mechanical delivery also cut embedded control tuning time.
- The 2021 robot held one ore and could not flip it, so every ore meant a trip to the exchange station. The 2022 plan adds ore storage and flipping, with air catches and ground pickup as later goals.
- Wheel drive: in 2021 a jaw coupling let the wheel lag the motor. The new stack is 3508 motor, carbon fiber plate, D-bore coupling, mecanum wheel, coupling, carbon fiber plate, with more shock absorbers and lightened wheel plates.
- Chassis frame: cross members and shock mounts use 30x30 aluminum square tube. The team claims over 5 times the bending stiffness of 20x20 for little extra weight per length. U-shaped bumpers replace single tubes to free space.
- Lift: rails on four thick aluminum square tubes, 4 mm fiberglass plate connectors and four sliders per side instead of two. The chain drive no longer relies on one motor, which had loaded the sides unevenly and bent the mechanism.
- The 2021 off-the-shelf sprocket was held to the 3508 shaft by one set screw, which broke easily under high torque. A D-shaped clamp hub joined to the sprocket plate replaces it.
- Claw extension is pneumatic. At 0.6 MPa the team calculates about 121 N for a 16 mm bore and 65 N for 12 mm, leaving out the load factor (30 to 65%) in its own formula. It prefers the largest possible bore because long, branched air lines can make pressure unstable.
- Claw slide: two simple prototypes were compared. Bearings with sleeves on aluminum tube moved faster but wobbled and were hard to center; linear rails were slower but steadier, lighter and easy to center with springs, so rails won.
- Ore flipping: a friction wheel on the claw would make it over 360 mm long, too much for a 600 x 600 mm start size. Eight friction wheels inside the robot use space better but crowd the frame and make wiring and repair harder. The text does not clearly state a final choice.
- Budget is 16,300 yuan: chassis 4,000, lift 5,000, ore mechanism 2,800, electronics 2,500, other parts 2,000. Listed funding is only 8,000 yuan: 5,000 from the school and 3,000 from sponsors.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Rule changes, 2021 problems and design goals |
| 6-9 | Chassis: wheel modules, suspension, frame |
| 9-10 | Lift: rails, sliders and chain drive |
| 10-11 | Air cylinder sizing for claw extension |
| 11-12 | Claw slide options compared |
| 12-13 | Ore flipping options |
| 14-15 | Boards, gyro and camera choice |
| 15-17 | Software layers, communication, PID tuning with MATLAB |
| 17-28 | Textbook PID, Kalman, low-pass filter and MPC theory |
| 28-32 | Generic continuous integration text |
| 33 | Schedule, October to December 2021 |
| 33-36 | Members, roles and team building |
| 36-37 | Budget, funding and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
