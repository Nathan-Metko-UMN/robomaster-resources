# Low-Cost Swerve Module Without Custom CNC Parts, HKUST ENTERPRIZE, RM2024

<!-- source: https://bbs.robomaster.com/article/54153 -->
<!-- section: mechanical/chassis -->
<!-- about: HKUST ENTERPRIZE's 2024 swerve module: about 500 RMB for four without motors, 158 mm tall, with tire, coupling and gearbox lessons. -->

Mechanical write-up of a budget swerve wheel module by team ENTERPRIZE of the Hong Kong University of Science and Technology for the 2024 season. It was built to replace omni wheels on existing infantry and sentry chassis, and it played matches on an infantry robot.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/c8897132ee384ee6b8e8c28f692330f2/%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88-%E3%80%90RM2024%E9%A6%99%E6%B8%AF%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6ENTERPRIZE%E6%88%98%E9%98%9F%E3%80%91%E4%BD%8E%E6%88%90%E6%9C%AC%E6%97%A0CNC%E8%88%B5%E8%BD%AE%E6%9C%BA%E6%A2%B0%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/54153) · 15 pages · ENTERPRIZE, Hong Kong University of Science and Technology · 2024

## Key points

- Cost: four modules came to about 500 RMB in total, motors excluded. The team says this is below most mecanum or omni wheel setups. The project had no team budget, so members paid for it themselves.
- Size: each module is about 158 mm tall, roughly 20 mm more than the omni module it replaces, so it fits the 2023 infantry and 2024 sentry chassis without changing the main frame.
- Steering uses 6020 motors the team already owned but rarely used because of their weight and low rated torque. A large turntable bearing sits around the motor, saving about 25 mm of height compared with a smaller bearing.
- The slip ring is mounted upside down inside the 6020 with its flange cut off. A PCB and TPU prints hold the top, and a TPU press fit holds the bottom. The PCB also distributes power, with solid capacitors and TVS diodes against spikes during fast steering.
- A thin fiberglass plate links the steering motor to the module so that it passes only steering torque. The turntable bearing takes the other loads, which keeps assembly errors from adding steering drag.
- Suspension is independent, on linear rails with one shock absorber per wheel. Adaptive suspension was ruled out by cost and because the old frame could not be modified.
- Cast polyurethane tires from 3D-printed molds were dropped. Tread patterns made demolding hard and smooth tires lost grip. Random wall jitter in the slicer fixed both, but soft white and harder green PU both wore down, and casting took too much labor.
- Final tire: PU plate harder than 85A, cut by an online shop on a 3-axis CNC after the curved tread was removed from the design. Grip was mediocre at first and became usable after wear-in, with good power efficiency and acceptable steering drag.
- Wheel coupling: an open-source D-shaft coupling from Shanghai Jiao Tong University worked but took a third of the total cost. The team remade it from fiberglass plate and 3D-printed parts and saw almost no difference in use.
- Gearbox: a common industrial 42 planetary gearbox replaces the stock 3508 one. Screw holes must be drilled out and the screws bent slightly. A 3 mm fiberglass plate fills the gap and fixes the motor, an idea credited to South China University of Technology.
- Match result: the converted infantry could do ramp jumps at level 1 using its supercapacitor, handled bumpy road well, and its modules survived hard collisions late in the repechage stage.
- Admitted flaws: strict assembly order, poor wiring layout, a low-quality turntable bearing with large play, and high weight from the 6020 motors and stacked fiberglass plates. The sentry went overweight with these modules and could not compete with them.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Budget background and design goals |
| 4-5 | Suspension, steering motor, bearing, slip ring and power PCB |
| 6-8 | Cast polyurethane tire trials and why they were dropped |
| 9 | Final tire cut from PU plate |
| 10 | Homemade D-shaft coupling for the 3508 motor |
| 11 | Industrial 42 planetary gearbox on the 3508 motor |
| 12-13 | Match performance on the infantry robot |
| 14 | Known flaws |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
