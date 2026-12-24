# Harbin Engineering University drone open-source report, 2024 season

<!-- source: https://bbs.robomaster.com/article/43411 -->
<!-- section: mechanical/drone -->
<!-- about: Harbin Engineering University's 2024 drone design: propulsion, six-battery power, quick-release frame, gimbal, shooter, DJI A3 and Guidance setup, and part prices. -->

Design report from Harbin Engineering University on its RMUC 2024 drone, covering propulsion, power, frame, gimbal, shooter, flight controller setup and costs. It is not for beginners. Weight limits, air support rules and allowed parts are from 2024, so check them against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/6c5130e700e14b4c99114423c4f45caa/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A_%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E7%A8%8B%E5%A4%A7%E5%AD%A62024%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA.pdf) · [Forum post](https://bbs.robomaster.com/article/43411) · 17 pages · Chuangmeng Zhiyi team, Harbin Engineering University · 2024

## Key points

- Targets: 15.84 kg weight limit, 1000-1500 projectiles on board (3.2-4.8 kg), at least 40 kg total thrust, over 20 Hz fire rate, and spread within a large armor plate at 12-15 m.
- Propulsion: four Langyu V8110 KV120 motors with 30x9.5 propellers and DJI Takyon Z14120 ESCs. Large, slow propellers were chosen for efficiency. The ESCs keep logs and report motor faults to the flight controller, which can then stop the motors.
- Six TB48S batteries (3 parallel, 2 series) keep the current per battery low. With four batteries and inefficient propulsion, voltage sag can force a landing while the indicator still shows 2-3 bars.
- Estimated peak draw is under 2600 W, against a rating of 513 W per battery. Hover without projectiles lasted about 20 minutes, down to 43 V. One battery set can cover two match rounds with the team's tactics.
- Most off-the-shelf 24 V buck modules cannot pass current back to the input. Fast friction wheel braking can then raise the output voltage and burn devices, so ramp the wheels down slowly or use a converter that allows reverse current.
- Threaded quick-release arms let motor, propeller and guard come off as one unit. One person assembles the drone in about two minutes, and the guard net does not need to be re-strung.
- Center plates are 2 mm carbon fiber; 1.5 mm was judged too flexible for a steady gimbal. The octagonal guard is easier to net than a round one, and friction-clamped motor mounts rotate in a crash to absorb energy.
- The earlier feeder wheel stalled, deformed or broke once projectiles were stacked about 20 cm high. A reworked infantry feeder ran at 21-22 Hz with no jams or empty shots and shares spare parts with the infantry.
- Gimbal: GM6020 yaw motor with an RA9008 crossed roller bearing, and a DM4310 pitch motor. The shooter follows Shanghai Jiao Tong University's open design, with friction wheels on 4 mm carbon fiber plate.
- Guidance vision positioning needs older firmware: 1.7.5.0 on the DJI A3 or 1.7.1.5 on the N3. Some newer hardware batches fail after the downgrade and had to go to the organizers for special firmware.
- Some teams reported Guidance taking control and blocking a normal landing. This team added a remote-controlled electronic switch that cuts Guidance power; the switch needs its own 5 V supply with a common ground.
- Results: official statistics around the top 5 at the regional, then a best single-round key damage of 2174 with a 25.4% hit rate in the repechage. Admitted weak points are excess frame weight, flight tuning and auto-aim tuning.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Scope and flight safety warnings |
| 4-5 | Requirements for thrust, power, frame and shooter |
| 5 | Motor, propeller and ESC choice |
| 6 | Battery layout, power budget and 24 V supply |
| 7-8 | Frame, quick-release arms and propeller guard |
| 8-9 | Feeder wheel, gimbal and shooter |
| 10 | Flight controller, remote control and Guidance |
| 10-11 | Parts list with new and used prices |
| 12 | Results and remaining problems |
| 13 | Links to other teams' drone reports |
| 14 | Firmware downgrade and compatible controllers |
| 14-16 | Channel mapping and Guidance power switch |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
