# Hobby Servo Basics: how RC servos work, Arduino control, continuous-rotation mod (2016)

<!-- source: https://bbs.robomaster.com/article/2816 -->
<!-- section: learning/electrical-courses -->
<!-- about: Beginner tutorial on hobby servos: structure, PWM control with Arduino, continuous-rotation modification and two small example builds. -->

A 13-page beginner tutorial on small hobby (RC) servos, shared as a forum post and dated November 2016. No author or team is named. It is general hobby electronics, not tied to any RoboMaster robot or rule set.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201611/06/171158hhz8mp7f8mm7mo3o.attach/%E8%88%B5%E6%9C%BA%E7%9F%A5%E8%AF%86%E5%9F%BA%E7%A1%80.pdf) · [Forum post](https://bbs.robomaster.com/article/2816) · 13 pages

## Key points

- A servo combines a DC motor, reduction gears, a potentiometer and a control circuit. The circuit reads the potentiometer's resistance as shaft angle and drives the motor until it reaches the commanded angle, within 0 to 180 degrees.
- Reference figures at 5 V: a standard servo gives about 5.5 kg-cm (75 oz-in) and takes 0.2 s per 60 degrees. The micro servo used here, a HexTronik HXT500, is rated 0.8 kg and 0.10 s and cost under 4 USD.
- Wiring: black or brown is ground, red is +5 V, and yellow, white or orange is signal. Micro, standard and high-torque sizes all use this three-wire interface.
- Control is PWM: a high pulse of 1000 us is one end of travel and 2000 us the other, repeated about every 20 ms (50 Hz). If the pulses stop, the servo may not hold position.
- Hand-timed pulses waste most of the Arduino's time in delays. The built-in Servo library uses a hardware timer instead and runs two servos on pins 9 and 10.
- Continuous-rotation mod: remove the metal and plastic hard stops, then replace the 5 kOhm potentiometer with two equal resistors totaling about 5 kOhm. A pair of 2.2 kOhm parts works.
- After the mod, find each servo's stop value by experiment, because resistors never match exactly. The author's two servos stopped at 83 and 91 instead of the ideal 90.
- Two example builds: a two-servo pan-tilt webcam commanded by two serial bytes (pan, then tilt, each 0-180), and a drawing robot with two modified servos, a 9 V battery and an Arduino.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Servo structure and closed-loop control |
| 3 | Sizes, torque and speed |
| 3-5 | Mounting and servo horns |
| 5-7 | Wiring, PWM signal and Arduino control |
| 7-9 | Pan-tilt webcam example |
| 9-11 | Continuous-rotation modification |
| 11-13 | Drawing robot example with code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
