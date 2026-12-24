# Harbin Engineering University Dream Wing 2024 drone open-source report (V1.1)

<!-- source: https://bbs.robomaster.com/article/43411 -->
<!-- section: mechanical/drone -->
<!-- about: 2024 drone design report from Harbin Engineering University with propulsion, six-battery power, quick-release frame, gimbal, DJI A3 and Guidance setup, and costs. -->

Design report for the 2024 RMUC drone of Harbin Engineering University's Chuangmeng zhi Yi (Dream Wing) team, covering propulsion, power, airframe, gimbal, flight control and cost. It assumes prior drone experience. Weight, battery and air-support rules are those of 2024, so check current ones.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/4ae52fc38d6147ae9055cf5ba06b7363/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A_%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E7%A8%8B%E5%A4%A7%E5%AD%A62024%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA_V1.1.pdf) · [Forum post](https://bbs.robomaster.com/article/43411) · 19 pages · Chuangmeng zhi Yi (Dream Wing), Harbin Engineering University · 2024

## Key points

- Targets: 15.84 kg weight limit, 1000-1500 projectiles on board (3.2-4.8 kg), at least 40 kg total thrust, a fire rate above 20 Hz, and spread within a large armor plate at 12-15 m. One air support lasted 35 s, less motor self-check and aiming time.
- Propulsion: four Langyu (SunnySky) V8110 KV120 motors, 30x9.5 folding props and DJI Takyon Z14120 ESCs. The ESCs were picked for size, tuning options, logs and two-way data to the DJI flight controller. Logs show loaded hover at about 1500-1600 throttle.
- Power: six TB48S batteries, 3 parallel by 2 series, to keep current per pack low. Some teams with four packs and less efficient propulsion had to land on voltage sag with 2-3 charge lights still lit. Estimated peak is under 2600 W, against 513 W rated per pack.
- Endurance: about 20 min hover without projectiles, from full down to 43 V. In matches one battery set lasted two rounds while hovering with about 1200 projectiles; they skipped a swap if voltage was above 48 V.
- Gimbal 24 V comes from an off-the-shelf 10 A buck module that ran very hot in ground tests. Most such modules cannot pass current back to the input, so braking friction wheels raises the output voltage and may burn devices. Ramp the wheels down slowly.
- Airframe: 2 mm carbon fiber center plates top and bottom, since 1.5 mm was too flexible for gimbal stability, plus a local 3 mm backing plate inside the top plate at the arm joints. Threaded quick-release arms carry motor, prop and guard as one unit; one person assembles the drone in about 2 min.
- Prop guards are octagonal, which makes netting easier and resists twisting, with slotted joints held by zip ties. Motors are inverted for efficiency. Motor mounts grip the arm tube by friction only, so they rotate in a crash and absorb energy.
- Feeding: the older feeder fork stalled, deformed or broke with about 20 cm of projectiles above it. A feeder wheel adapted from the 2021 infantry ran at 21-22 Hz with no jams or empty shots. Projectiles far from the feeder wheel still drop poorly.
- Gimbal: GM6020 yaw with an RA9008 crossed roller bearing, DM4310 pitch, and a shooter based on Shanghai Jiao Tong University's open design with 4 mm carbon friction wheel plates. Pitch gear backlash had no noticeable effect because the shooter's center of mass is clearly off balance.
- Flight control: DJI A3 with an extra GPS-Compass Pro for interference, WFLY ET08 remote with RF209S receiver, and Guidance for visual positioning. Guidance needs older firmware: 1.7.5.0 on A3 or 1.7.1.5 on N3. Some newer hardware batches fail after the downgrade.
- Safety fix: other teams reported Guidance occasionally seizing control and blocking landing, even in attitude mode. This team added a remote-controlled electronic switch that cuts Guidance power. The switch needs its own 5 V supply because the flight controller's PWM ports give none.
- Results and limits: top-5 level in official regional statistics; best single round in the repechage stage had 2174 key damage, with a 25.4% hit rate. The author admits a bulky frame with excess weight, flight tuning that needs work, a camera mount lacking stiffness and little flight testing before the regional.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Requirements for thrust, batteries, frame and shooter |
| 5 | Motor, propeller and ESC choice |
| 6 | Power budget, endurance and 24 V buck module warning |
| 7 | Center plates and landing gear |
| 8-9 | Quick-release arms, magazine and feeder placement |
| 9 | Inverted motors, prop guards, computer and Guidance mounting |
| 10-11 | Feeder wheel, gimbal and shooter |
| 11-12 | Flight controller, remote and Guidance power cutoff |
| 12-13 | Parts prices and second-hand reference prices |
| 13 | Results and known weaknesses |
| 14-15 | References and recommended reading |
| 16 | A3/N3 firmware versions and compatibility |
| 16-18 | Electronic switch and DJI channel mapping steps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
