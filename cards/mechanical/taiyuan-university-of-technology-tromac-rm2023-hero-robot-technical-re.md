# Taiyuan University of Technology TRoMaC: RM2023 Hero Robot Technical Report

<!-- source: https://bbs.robomaster.com/article/9459 -->
<!-- section: mechanical/hero -->
<!-- about: Technical report on TRoMaC's 2023 hero robot, with a pushrod-fed shooter, lead screw pitch gimbal, muzzle speed tests and a list of faults and fixes. -->

61-page technical report by team TRoMaC (Taiyuan University of Technology) on its RMUC 2023 hero: pushrod second-stage feed, lead screw pitch gimbal and adaptive suspension. Covers mechanics, boards, firmware, auto-aim and tests. Written for 2023 rules, so check limits against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/17/010036lgc4g0p51tg0wwhz.attach/%E5%A4%AA%E5%8E%9F%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20TRoMaC%E6%88%98%E9%98%9F%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9459) · 61 pages · TRoMaC, Taiyuan University of Technology · 2023

## Key points

- Main idea: a motor-driven rack-and-pinion pushrod feeds each 42 mm projectile into the friction wheels. Last season the feeder wheel alone pushed the whole column of balls, so feeder wear, uneven channel drag and pitch angle changed how each ball entered.
- Before firing, a spring-loaded hinged stop presses the ball into a printed V-groove so it always sits in the same place. A wider V angle cuts position error but holds the ball less firmly. The V-groove replaced an earlier four-steel-shaft guide.
- Friction wheels use motors with the gearbox removed, on layered fiberglass plates located by dowel pins. Added weight raises wheel inertia: weighted wheels at lower rpm gave steadier muzzle speed than unweighted wheels at higher rpm.
- Tests of about 50 to 100 shots plot muzzle speed. Slower pushing gave steadier speed, and pushrod position made no clear difference. Compression was tried at 4.5, 4.8 and 5.2 (units not shown in the extracted text); see the PDF for the chosen value.
- Pitch uses a lead screw and linkage, with two nuts spaced to remove play. A rigid coupling made the screw wobble, so they changed to a flexible one. Yaw uses a split gear pulled apart by springs to remove backlash.
- Pushrod control: speed loop only going forward, speed plus position loops on the return. The double loop slowed near the end of the stroke and caused large muzzle speed scatter. The encoder zero shifts after each power cut, so it re-homes at power-up and the operator has a recalibrate key.
- Pitch control is a cascaded double loop plus feedforward from a table measured in ten angle zones, separately for up and down. A fine-aim mode closes the loop on motor encoders and moves the gimbal with the WASD keys while the chassis stays still.
- Suspension uses a linear rail slider plus a pivot, with extension springs and an air cylinder as the hard stop. It sits below the frame to free magazine space. Wheel modules are single-sided with angular contact bearings, and the team saw no wheel splay.
- Their own STM32F407 main controller sometimes burned out at power-up. They traced it to a transistor in the reverse-polarity circuit, suspecting static and inrush, then added input filter capacitors and two extra protection parts. The IMU (ICM20602) moved to a separate plug-in SPI module.
- The supercapacitor bank is nine cells in series. A high-side switch was added to an open-source control board so the chassis can still drive when the bank is empty, and a rectifier diode stops the capacitors feeding back into the supply.
- Design targets: 1000 shots without a jam, muzzle speed within ±0.25 m/s over 100 shots, 90% hits on a small armor plate at 9 m, and 30% on the base at 20 m. These are goals, not proven results.
- Admitted problems: jams between feeder and channel, fiberglass racks that skipped teeth (changed to stainless steel), and balls caught at the slip ring. Auto-aim is classic light-bar matching with a Kalman filter and is weak against complex target motion.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Review of four other schools' hero robots |
| 9-13 | Function targets, robot parameters, motors and sensors |
| 15-19 | Shooter: pushrod, V-groove, friction wheels |
| 20-21 | Gimbal: lead screw pitch, anti-backlash yaw |
| 21-24 | Feeder wheel, frame, suspension, wheel modules |
| 24-25 | Machining and 3D printing choices |
| 26-27 | Power and signal wiring diagrams |
| 28-33 | Main controller, supercapacitor board, IMU, slip ring connectors |
| 34-41 | Firmware structure, control flowcharts, supercapacitor control |
| 42-44 | Software test process and bug table |
| 45-49 | Auto-aim pipeline and its limits |
| 50-54 | Muzzle speed tests: push speed, position, weight, compression |
| 54-57 | Version history and problem-solution table |
| 59 | Main controller schematic |
| 60 | References, including other open-source heroes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
