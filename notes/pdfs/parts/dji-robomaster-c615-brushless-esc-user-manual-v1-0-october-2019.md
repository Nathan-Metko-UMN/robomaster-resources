# DJI RoboMaster C615 Brushless ESC User Manual, V1.0 (October 2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811031 -->
<!-- section: parts/escs-boards -->
<!-- about: Official DJI manual for the C615 brushless ESC: wiring, PWM calibration, beep codes, DJI Assistant 2 setup and electrical limits. -->

DJI's official 6-page manual for the C615, a small PWM-controlled brushless ESC meant to pair with the Snail 2305 motor. It covers wiring, setup, beep codes and ratings. It dates from 2019, so check the current season's rules before choosing this ESC.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/533606c5dddd448da2c6c508b088b0e51760862240171/RoboMaster%20C615%20%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA%E8%B0%83%E9%80%9F%E5%99%A8%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811031) · 6 pages · DJI RoboMaster

## Key points

- Ratings: 24 V DC nominal, 26 V maximum, 3S-6S LiPo. Phase current is 15 A continuous and 20 A peak for 3 s; never run above 20 A. These are theoretical figures at 24 V and 25 °C without added cooling, so adjust run time to your temperature and cooling.
- Control input is PWM up to 500 Hz with a pulse range of 400-2200 μs, adjustable in DJI Assistant 2. The manual describes no CAN connection.
- Wiring: black is ground and red is positive on the power lead. On the signal lead, black is GND, gray is TX and white is PWM/RX. The three motor phases are soldered to pads on the board.
- To reverse the motor, swap any two phase wires, change the setting in DJI Assistant 2, or use the PWM procedure. The PWM method only works if the quick direction setting is enabled in the software first.
- PWM setup: power up with the pulse at maximum. The motor alternates two beeps and three beeps, 2 s apart. Drop to minimum within 2 s of the double beep to calibrate travel, or of the triple beep to flip direction. A 1 s tone confirms.
- Fault beeps: a continuous run of beeps means the pulse is not at minimum. Slow, separated single beeps mean there is no PWM signal.
- A USB-to-serial adapter (3.3-5 V logic) on the signal lead connects the ESC to DJI Assistant 2 for firmware updates, active braking, timing advance, direction, startup sound, PWM travel and output frequency. Unplug other serial devices first.
- Output PWM frequency defaults to 16 kHz and can go up to 48 kHz. Top speed is 40,000 rpm with a 7-pole-pair motor, or 280,000 rpm with 1 pole pair. Stall protection shuts off phase output.
- Listed weight is 9.7 g and the operating range is -10 to 40 °C. One heat-shrink sleeve is included; the size drawing on page 3 shows the board without it. Listed compatible motors include the Snail 2305, 2216 and 2312.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes, introduction and features |
| 3 | Box contents, wire colors, motor soldering, board dimensions |
| 4 | DJI Assistant 2 setup, PWM calibration and direction change |
| 5 | Beep codes, Snail 2305 performance curves, specifications |
| 6 | Test conditions and current operating zones |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
