# Smart Robot (Shandong Univ. of Science and Technology) technical report, RoboMaster 2015

<!-- source: https://bbs.robomaster.com/article/1136 -->
<!-- section: electrical/motor-drivers -->
<!-- about: 2015 report on a homemade STM32F405 control board with 24 V MOSFET H-bridge chassis drivers, overcurrent protection, and a simple magazine and supply station. -->

July 2015 technical report by team Smart Robot, written before the national finals and later shown by the organizers as an award-winning report. It covers a homemade control and motor driver board for its shooter robots. Old: brushed chassis motors and 2015 rules no longer match current seasons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/21/120239sr5v3n0afg0g3scj.attach/%E5%B1%B1%E4%B8%9C%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6-SmartRobot%20%E4%BC%98%E7%A7%80%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%E5%A5%96%20RM20155578.pdf) · [Forum post](https://bbs.robomaster.com/article/1136) · 37 pages · Smart Robot, Shandong University of Science and Technology · 2015

## Key points

- One board design built around an STM32F405 (Cortex-M4, 168 MHz) serves two shooter robots and one cannon robot. Motor drive and main control sit on separate boards, which the team says made the system much more stable.
- Power tree from a 24 V lithium battery: DC/DC modules make 12 V for the friction wheel ESCs and 5 V for logic, and an AMS1117-3.3 (1 A maximum) makes 3.3 V for the microcontroller. The brushed chassis motors run directly from 24 V.
- Each chassis motor has a discrete H-bridge: IRF4905 P-channel MOSFETs on the high side driven by TLP250, and IRF3205 N-channel on the low side driven by IR4426. The team rates it at 40 A but shows no load test.
- Overcurrent protection uses four parallel 0.5 ohm resistors and an LM2903 comparator. The microcontroller DAC sets the trip level, found by experiment; a trip blocks the bridge signals in hardware and also alerts the firmware.
- Servo power is switched by an AO3401 P-channel MOSFET from pin PB5. It stays off at power-up and is cut again if a servo stalls or draws too much current.
- The report describes incremental PID with encoder feedback for wheel speed, with upper and lower limits on each output step. A complementary filter on MPU6050 data gives gimbal angles. No gains, plots or measured errors are given.
- The regional magazine was a funnel with a 20 cm opening for 100 projectiles. When the finals limit rose to 200, they changed to a PVC pipe 100 mm in diameter and 10 cm high, with a 3D-printed feeder and a servo lid to stop balls bouncing out.
- Their T-shaped supply station loads two shooter robots at once, because robots started the first round with no ammo. A robot presses a limit switch, and a servo opens the tray under the funnel.
- The appendix code is partial: clock, pin, PWM, timer and DAC setup plus the main loop. The PID, motor control and filter functions are called or described but not printed. The team also admits its mechanical structure had flaws.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | Hardware overview, microcontroller resources, power tree |
| 7-8 | 12 V, 5 V, 3.3 V and switched 5 V supply circuits |
| 9-11 | H-bridge, drive logic, overcurrent protection |
| 11 | Servo and feeder motor control, board photo |
| 12-14 | PID theory and speed control |
| 14-15 | Complementary filter for gimbal attitude |
| 16-17 | Magazine redesign and supply station |
| 17-19 | Generic Keil uVision4 introduction (skip) |
| 22-23 | Full schematics: microcontroller, drive logic, H-bridge |
| 24-37 | Partial C source: main loop and peripheral setup |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
