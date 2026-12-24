# Brushed DC motor PWM drive for a quadrotor, Shanghai University master's thesis excerpt

<!-- source: https://bbs.robomaster.com/article/54 -->
<!-- section: electrical/motor-drivers -->
<!-- about: Short thesis excerpt on a one-MOSFET PWM driver for 30 W brushed quadrotor motors, with part choices and resistor calculations. -->

Four-page excerpt (section 3.2.6) of a Shanghai University master's thesis by a student of the 2001 intake, shared in a forum post of quadrotor papers. It designs a simple one-MOSFET driver for a small four-motor aircraft. Not a RoboMaster document, and old: it uses brushed motors.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/16/182402tuksj7wswiw8f23p.attach/3.2.6%E7%94%B5%E6%9C%BA%E9%A9%B1%E5%8A%A8%E6%A8%A1%E5%9D%97%E8%AE%BE%E8%AE%A1.pdf) · [Forum post](https://bbs.robomaster.com/article/54) · 4 pages

## Key points

- Circuit: the microcontroller drives an NPN transistor (S9013) through a base resistor. The transistor pulls down the gate of an IRF3205 N-channel MOSFET, which switches the low side of the motor.
- The gate is pulled up to 7.5 V through 10 kΩ, because the 3.3 V logic output is too low to drive this MOSFET well. The transistor also limits the current drawn from the microcontroller pin.
- The logic is inverted: a high pin turns the motor off and a low pin turns it on. Firmware must invert the duty cycle.
- Base resistor sizing: collector current is 7.5 V / 10 kΩ = 0.75 mA. With a worst-case gain of 60, saturation needs 0.0125 mA, so the resistor must be below 216 kΩ. The author picks 100 kΩ, giving 0.027 mA.
- The IRF3205 was chosen for low-voltage, high-current motors of 30 W each. Listed ratings: 55 V, 110 A, 8 mΩ on-resistance, ±20 V maximum gate voltage, 2 to 4 V threshold.
- A flyback diode sits across the motor so that its inductance does not damage the MOSFET at turn-off.
- PWM was chosen over linear drive because linear stages waste power as heat and suit only very small motors. A hardware PWM pin was chosen over software PWM to save CPU time and over a dedicated chip to save board weight.
- Our caution: the excerpt gives no PWM frequency, switching-loss estimate or test result. A 10 kΩ gate pull-up turns a large MOSFET on slowly, so check heating or use a gate driver before copying it.

## Where to look

| Pages | Topic |
|---|---|
| 1 | End of the sensor filter section; motor choice and speed control methods |
| 2 | PWM principle, average voltage, four ways to generate PWM |
| 3 | Transistor and MOSFET ratings, driver schematic (figure 3-21) |
| 4 | Resistor calculations, on/off logic, start of microcontroller selection (C8051F021) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
