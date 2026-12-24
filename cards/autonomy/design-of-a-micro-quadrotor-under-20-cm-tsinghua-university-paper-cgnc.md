# Design of a Micro Quadrotor Under 20 cm (Tsinghua University paper, CGNCC 2012)

<!-- source: https://bbs.robomaster.com/article/1948 -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: Short 2012 Tsinghua paper on a 30 g micro quadrotor: parts, thrust data, Kalman attitude filter, and a rubber-band mount that cut vibration noise. -->

A 4-page 2012 conference paper by Tsinghua University researchers on a palm-size quadrotor of about 30 g, shared on the RoboMaster forum in 2016. It is not about a RoboMaster drone; the parts are dated, but the vibration and attitude-filter lessons still apply.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/05/221130i9pessmz0sxwp0iz.attach/%E5%BE%AE%E5%9E%8B%E5%9B%9B%E6%97%8B%E7%BF%BC%E9%A3%9E%E8%A1%8C%E5%99%A8%E7%9A%84%E8%AE%BE%E8%AE%A1%E4%B8%8E%E5%AE%9E%E7%8E%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/1948) · 4 pages · Tsinghua University (research paper, not a RoboMaster team)

## Key points

- Weight budget: electronics and board 2.7 g, 300 mAh 3.7 V LiPo 10.3 g, each 7 x 16.5 mm coreless motor with 45 mm propeller 3 g. The total is about 30 g and flight time is about 5 minutes.
- Thrust: at 4 V PWM one motor's pull rises almost linearly with duty cycle, about 0.2 g per percent. Four motors give a little over 80 g, which leaves ample control margin over the 30 g weight.
- Motor drive: hobby motors and ESCs were too big, so each coreless motor is switched by a SOT-23 MOSFET. The authors asked for over 1 A continuous and tens of milliohms on-resistance; SI2302 and PMV31XN both worked.
- Electronics: an STM32 Cortex-M3 at 72 MHz reads an L3G4200 gyro, an MMA8452/8451 accelerometer and an HMC5883 compass over I2C at 200 Hz. The parts table prints different accelerometer numbers (MMA5842/5841), probably a typo.
- Attitude filter: each axis runs its own small Kalman filter with two states, angle and gyro bias. The accelerometer and compass supply the measured angle. Tuning values are 0.001 for both process noise terms and 50 for measurement noise.
- Vibration was the main problem. With motors running on a level frame, accelerometer-only pitch had nearly 100 degrees of noise, and the filtered angle still swung about 5 degrees, which the authors call barely good enough to fly.
- Fix: they hung the main circuit board on rubber bands to isolate it from the frame. Filtered pitch error fell to about 2 degrees, good enough for attitude control.
- Control: they chose PID because adaptive methods need a model whose parameters are hard to obtain. In tests, PD alone was workable. No gains are given.
- Remote control uses a Bluetooth serial module, and the craft was flown by tilting a host device that has an accelerometer. The paper gives no protocol details, code or schematic.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Background, features of micro quadrotors, main design difficulties |
| 2-3 | Parts list, motors, MOSFET drive, thrust curve, weight |
| 3 | Sensors, Kalman filter equations and tuning values |
| 3-4 | Vibration noise before and after rubber-band mounting |
| 4 | Attitude tracking test, PID control, Bluetooth link, references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
