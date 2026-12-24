# Huolang (Fire Wolf) Team, NUAA Jincheng College: RM2015 technical report

<!-- source: https://bbs.robomaster.com/article/967 -->
<!-- section: mechanical/design-skills -->
<!-- about: RM2015 report on mecanum cars, a golf-ball shooter and a pole-climbing sentry, with material, coupling and machining choices. -->

22-page report on the mecanum cars, golf-ball shooter, supply station and pole-climbing sentry one college team built for RoboMaster 2015. It is old: robots, rules and field have changed since, so read it for material choices, machining steps and history.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201509/11/145337sx2ei7zxezdw0iie.attach/%E4%BC%98%E7%A7%80%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%20%E7%81%AB%E7%8B%BC%E9%98%9F%20%E5%8D%97%E4%BA%AC%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6%E9%87%91%E5%9F%8E%E5%AD%A6%E9%99%A2%20RM20156923.pdf) · [Forum post](https://bbs.robomaster.com/article/967) · 22 pages · Huolang (Fire Wolf) Team, Nanjing University of Aeronautics and Astronautics Jincheng College · 2015

## Key points

- Base plates are 6061 aluminum, cut on the team's own engraving machine. Carbon fiber was rejected for price and outsourced machining, fiberglass for brittleness and wear. All three cars share one plate based on the open-source chassis.
- Motor and bearing seats start as 55*45*40 6061 blocks: mill, mark out, drill and tap, then bore on a lathe in a home-made fixture. A dial indicator sets concentricity, and the bearing seat is an interference fit.
- Mecanum wheels shake the car, which ruled out rigid couplings; aluminum flexible ones can break at high speed and torque. The team used jaw couplings with 6 mm and 8 mm bores, and added 3 mm set screws because clamping alone did not hold the motor shaft with its two milled flats.
- The car weighs about 13 kg and uses 1:16 HPS monster-truck shock absorbers with springs listed as 2 mm in diameter. Off-the-shelf 2 mm thick hinges replaced the open-source joint design at the foot plates.
- Silicone friction wheels sit on nylon bushings heated to about 200 °C and fitted onto 2212 motor rotors, where they grip as they cool. Bent nylon strips keep the wheels from moving up or down.
- The two-stage golf-ball shooter (2212, kv1000) reached about 13 m at 33% speed and 35° elevation. After a rule change, 66% speed and 45° gave about 20 m. The feed uses a plastic bottle as magazine and peaks at 4 balls per second.
- The magazine and feeder wheel were reworked from open-source files. The 3D-printed magazine was reinforced outside with two layers of carbon fiber cloth and resin. The team reports no jams in the competition and no damage from close-range shots.
- The team dropped the open-source gimbal board and drove the 2212 and 6025 motors straight from the main controller's 405 chip. PID runs the 6025 on a single axis, with pitch from -15° to 30°. Chassis motors use encoders and PID to hold speed on slopes and flat ground.
- The sentry climbs a metal pole 90 mm in diameter and 2 m tall with rubber-faced friction wheels. Worm-gear motors self-lock so it cannot slide down if power is lost. A photoelectric sensor finds the pole, and a 315 MHz remote starts the run.
- The printed sentry code is a short 8051 program that climbs for a fixed delay, then cuts the motors. The text only suggests an ultrasonic height sensor, and the code does not read one.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Base plate material choice |
| 3 | 3D-printed magazine and reinforcement |
| 4-5 | Wheel choice; motor and bearing seat machining |
| 6-7 | Flange shaft and coupling choice |
| 8-9 | Shock absorbers, friction wheel mounting, gimbal plate |
| 10 | Two-stage golf-ball shooter and feed |
| 11 | Supply station with two magazines |
| 12-13 | Chassis and gimbal electronics, PID control |
| 13-16 | Pole-climbing sentry: concept and mechanism |
| 16-20 | Sentry modules: remote, worm-gear motor, L298N, step-down converter, camera |
| 20-22 | Sentry 8051 code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
