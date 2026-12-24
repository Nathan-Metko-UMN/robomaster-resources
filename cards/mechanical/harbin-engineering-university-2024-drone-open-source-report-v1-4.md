# Harbin Engineering University 2024 drone open-source report (V1.4)

<!-- source: https://bbs.robomaster.com/article/43411 -->
<!-- section: mechanical/drone -->
<!-- about: Design report for Harbin Engineering University's 2024 drone, covering propulsion, six-battery power, quick-release arms, gimbal, DJI A3 and Guidance setup, and part prices. -->

Design report by Harbin Engineering University's team on its 2024 RMUC drone: propulsion, power, airframe, gimbal, flight controller and costs. It assumes prior drone knowledge. It relies on 2024 rules (15.84 kg limit, 35 s air support), so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/eb1dc90d3e4d4519a5685dedf49d600c1763803626668/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A_%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E7%A8%8B%E5%A4%A7%E5%AD%A62024%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA_V1.4.pdf) · [Forum post](https://bbs.robomaster.com/article/43411) · 19 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2024

## Key points

- Propulsion: the targets were 1000-1500 projectiles on board and at least 40 kg total thrust. The pick was four Langyu V8110 KV120 motors, 30x9.5 props and DJI Takyon Z14120 ESCs, with the ESC chosen for its tuning options, logs and two-way data with the DJI flight controller.
- Power: six TB48S batteries, 3 parallel by 2 series, keep each pack under its 513 W rating at a worst case of about 2600 W. The report blames early landings on 4-battery drones on voltage sag at high current.
- Endurance: about 20 min hovering without projectiles, down to 43 V total. One battery set covers two rounds even when hovering with about 1200 projectiles; they skip a swap if voltage is above 48 V.
- Off-the-shelf 24 V buck modules (10 A, 15 A with heatsink) ran very hot in ground tests. Most cannot absorb reverse current, so friction wheels need a slow ramp-down or braking energy can raise the voltage and burn devices.
- Threaded quick-release arms carry motor, prop and guard as one unit. One person assembles the drone in about 2 minutes, with no need to redo the guard netting. The loose split tube clamps are fiddly to install.
- Crash protection: the motor mount grips the carbon tube by friction only. An uneven hit on the guard makes mount, motor and prop rotate together, which spreads the impact. The octagonal guard uses slotted joints and zip ties, no bolts.
- Feeder: an older feeder wheel stalled, deformed or broke once projectiles were stacked about 20 cm high, because of its thin stirring fork. A reworked 2021 infantry design runs at 21-22 Hz with no jams or empty shots.
- Gimbal: GM6020 yaw with an RA9008 crossed roller bearing, and a light DM4310 pitch motor because rear space is short. The shooter follows Shanghai Jiao Tong's 2020 open design, with 4 mm carbon fiber friction wheel plates.
- Flight control: DJI A3 plus an extra GPS-Compass Pro for redundancy against magnetic interference, with Guidance for visual positioning. Guidance needs old firmware: 1.7.5.0 on A3 or 1.7.1.5 on N3. Some newer units fail after the downgrade.
- Safety: some teams reported Guidance seizing control and blocking landing, even in attitude mode. The fix is a hobby electronic switch on a flight controller output, so the pilot can cut Guidance power from the transmitter.
- Results: top-5 level regional statistics by the team's account, then a best single-round key damage of 2174 and a 25.4% hit rate in the repechage. Admitted weak spots: excess airframe weight, flight tuning, auto-aim and a flexible camera mount.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Requirements for thrust, batteries, airframe and shooter |
| 5 | Motor, propeller and ESC choice |
| 6 | Battery layout, power budget and 24 V supply |
| 7 | Center plates and landing gear |
| 8-9 | Quick-release arms, magazine, motor mounts and guard |
| 9 | Onboard computer and Guidance mounting |
| 10-11 | Feeder, gimbal and shooter |
| 11-12 | Flight controller, transmitter and Guidance |
| 12-13 | Parts prices, new and used |
| 13 | Results and remaining problems |
| 14-15 | References and further reading |
| 16 | Flight controller firmware and compatible used units |
| 17-18 | Channel mapping and Guidance power switch |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
