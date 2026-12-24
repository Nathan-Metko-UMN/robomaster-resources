# Northeast Forestry University Ares technical report, RoboMasters 2015

<!-- source: https://bbs.robomaster.com/article/976 -->
<!-- section: embedded/chassis-control -->
<!-- about: 2015 report on a mecanum shooter robot and a pole climber, with custom motor driver circuits, kinematics, CAN layout and cascaded gimbal PID code. -->

A 43-page technical report from July 2015 by the Ares team of Northeast Forestry University. It covers a mecanum shooter robot (chassis, custom motor drivers, pitch-only gimbal) and a pole-climbing robot. It is old: robot types, parts and rules have changed since 2015.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201509/18/154152xj0pz7jc0sk97akb.attach/%E4%B8%9C%E5%8C%97%E6%9E%97%E4%B8%9A%E5%A4%A7%E5%AD%A6%E2%80%94%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E4%B8%9C%E6%9E%97%E2%80%94%E5%A4%A9%E7%A9%BA%E9%A2%86%E5%9F%9F%E2%80%94Ares%E6%88%98%E9%98%9F%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/976) · 43 pages · Ares, Northeast Forestry University · 2015

## Key points

- Chassis: 600 mm long, 450 mm wide, 150 mm mecanum wheels, top plate 90 mm above ground. The frame is aluminum alloy with carbon fiber plates to save weight. Couplings are steel because frequent motor reversals break weaker ones.
- Electronics are split: an STM32F405RGT6 main controller decodes the remote and computes wheel speeds, then sends them over CAN to four custom drivers, each with an STM32F103C8T6 closing its own speed loop. Driver IDs are 0x01 to 0x04.
- The brushed motor driver is a full bridge of PSMN1R8-40YLC MOSFETs with two IRS21867S half-bridge drivers. The two LIN signals must always be opposite, or the bridge shorts the 24 V supply and burns out. Bootstrap supply is 18.5 V; a higher value allowed a higher maximum duty cycle.
- Overcurrent detection reads a shunt resistor through an LMV611 op amp to catch stalled wheels. The team admits a flaw: op amp offset (1 mV typical, 4 mV maximum) can read as 0 to 0.8 V at zero current, so they set a software threshold above it.
- Power lesson: their first linear 5 V supply overheated and shut down, crashing the control system. They moved to an MP2482DN switching regulator (24 V to 5 V, about 3 A), with an SPX5205M5 linear regulator for a clean 3.3 V.
- The gimbal has only a pitch axis; the team dropped yaw. The shooter uses 60 mm rubber friction wheels. Pitch control is a position loop on the encoder around a speed loop on the MPU6050 gyro, with C code and gains printed.
- They wrote a PC tuning tool with four live plots, PID entry and a 3D attitude view. In their tests cascaded PID settled in about half the time of single-loop PID, and P-only control oscillated badly without the inner loop.
- The pole climber uses only two motors for driving, closing around the pole and climbing. Contact with the pole folds the sides in and permanent magnets lock them. It runs on 12 V with a Freescale MK60 and a HIP4082 / LR7843 bridge.
- Known climber faults: it twists around the pole because the two wheels are not exactly opposite each other, and it climbs slowly.
- Planned improvements: a stiffer frame with bumpers, steel for the parts that broke, a real-time operating system, path planning and obstacle avoidance.

## Where to look

| Pages | Topic |
|---|---|
| 7-8 | System layout and scope of work |
| 9-11 | Comparison of omnidirectional wheel types |
| 11-12 | Mecanum chassis design, dimensions and materials |
| 13-14 | Mecanum kinematics derivation |
| 15-17 | Control system layout, processor, battery and motor choice |
| 18-19 | 5 V and 3.3 V supplies, minimum STM32 circuit |
| 19-20 | Full-bridge motor driver and overcurrent detection |
| 23-25 | Remote decoding, CAN structures, wheel speed code |
| 26-27 | Incremental PID and tuning by trial |
| 29-33 | Pitch gimbal mechanics and cascaded PID code |
| 33-35 | PC tuning tool, serial protocol, PID comparison plots |
| 36-40 | Pole-climbing robot: mechanics, power, code, faults |
| 41-42 | Conclusions, lessons and planned improvements |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
