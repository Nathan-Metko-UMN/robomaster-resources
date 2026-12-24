# Harbin Engineering University 2024 drone open-source report (V1.2)

<!-- source: https://bbs.robomaster.com/article/43411 -->
<!-- section: mechanical/drone -->
<!-- about: Harbin Engineering University's 2024 drone: power sizing, six-battery supply, quick-release arms, gimbal, DJI A3 and Guidance setup, and parts prices. -->

Design report for the RMUC 2024 drone of Harbin Engineering University's Chuangmeng Zhiyi team, published September 2024. Covers power, airframe, gimbal, flight controller and cost. Not for first-time drone builders. Weight, battery and air support limits are 2024 rules; check the current ones.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/91e1b934b18b4df1ae7be2581792ce52/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A_%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E7%A8%8B%E5%A4%A7%E5%AD%A62024%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA_V1.2.pdf) · [Forum post](https://bbs.robomaster.com/article/43411) · 19 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2024

## Key points

- Sizing: with a 15.84 kg weight limit and 1000-1500 projectiles (3.2-4.8 kg) on board, the team asked for at least 40 kg total thrust. Large propellers on slow motors, run well below full throttle, give better efficiency.
- Drive: four Langyu V8110 KV120 motors, 30x9.5 propellers and DJI Takyon Z14120 ESCs, chosen for tuning options, logs and two-way data with the DJI flight controller. Fully loaded hover sat at about 1500-1600 throttle.
- Battery: six TB48S packs, 3 parallel by 2 series, keep the current per pack low. Teams with four packs and an inefficient drive often had to land on voltage sag with 2-3 charge lights still lit. Peak draw is estimated under 2600 W.
- Endurance: about 20 minutes of hover without projectiles, down to 43 V total. One battery set lasted two match rounds; above 48 V between rounds they did not swap.
- 24 V gimbal supply: the off-the-shelf buck module (10 A rated) ran very hot in ground tests. Most such modules cannot absorb regenerated current, so ramp friction wheels down slowly or use a converter that accepts backflow.
- Airframe: 2 mm carbon fiber center plates top and bottom. The lower one could in theory be thinner, but 1.5 mm was too flexible for a steady gimbal. A local 3 mm backing plate inside the top plate spreads load where the guard rods attach.
- Threaded quick-release joints let each arm come off with its motor, propeller and guard section. One person assembles the drone in about two minutes, with no re-netting of the guards.
- Crash protection: motor mounts grip the arm tubes by friction only, so an uneven hit on the guard rotates the mount and spreads the impact. Normal thrust passes through the tube center and does not turn it.
- Shooter: the 2022 feeder wheel stalled and broke under about 20 cm of stacked projectiles. A reworked 2021 infantry feeder ran at 21-22 Hz without jams. The shooter follows Shanghai Jiao Tong University's 2020 design.
- Flight control: DJI A3 with an extra GPS-Compass Pro against magnetic interference, plus Guidance for position hold. Guidance needs older firmware: 1.7.5.0 on A3, 1.7.1.5 on N3. Some newer hardware batches reject it.
- Safety: some teams reported Guidance seizing control from the A3 or N3 and blocking landing, even in attitude mode. This team wired a hobby electronic switch to a spare remote channel so the pilot can cut Guidance power.
- Results and limits: best single-round key damage was 2174 with a 25.4% hit rate. The author admits excess weight, untuned gains, a flexible auto-aim camera mount and little flight testing before the regional.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Requirements: thrust, battery current, fire rate, spread |
| 5 | Motor, propeller and ESC choice |
| 6 | Battery layout, power budget, 24 V supply |
| 7 | Center plates and landing gear |
| 8-9 | Quick-release arms, magazine, motor mounts, guards |
| 9 | Onboard computer and Guidance mounting |
| 10-11 | Feeder, gimbal and shooter |
| 11-12 | Flight controller, remote and Guidance |
| 12-13 | Parts prices, new and used |
| 13 | Results and known weaknesses |
| 14-15 | References and further reading |
| 16 | Firmware versions and compatible DJI controllers |
| 16-18 | Channel mapping and Guidance power switch |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
