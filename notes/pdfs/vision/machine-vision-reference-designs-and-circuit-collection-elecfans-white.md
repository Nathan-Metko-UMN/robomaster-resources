# Machine Vision Reference Designs and Circuit Collection (Elecfans white paper, 2015)

<!-- source: https://bbs.robomaster.com/article/183 -->
<!-- section: vision/tutorials -->
<!-- about: 2015 Elecfans white paper on industrial machine vision: lighting and camera basics, vendor reference designs, and small circuits for LED dimming, motor drive and sensing. -->

A 50-page industrial machine vision white paper compiled by the Chinese electronics site Elecfans, dated March 2015 and shared here as a repost. It is not about RoboMaster robots, and its chips and market figures are a decade old.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/05/201400e59ouur898s8o59r.attach/%E6%9C%BA%E5%99%A8%E8%A7%86%E8%A7%89%E5%8F%82%E8%80%83%E8%AE%BE%E8%AE%A1%E4%B8%8E%E7%94%B5%E8%B7%AF%E5%9B%BE%E9%9B%86%E9%94%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/183) · 50 pages

## Key points

- Best use is background reading: a primer on vision system parts, vendor reference designs from TI, Xilinx, Lattice and Freescale, then short circuit articles. It has no code and nothing on armor plate detection or auto-aim.
- Lighting primer: backlighting gives high contrast, front lighting is easy to mount, structured light recovers 3D shape from pattern distortion, and strobe lighting must be synchronized with the camera. A shield reduces ambient light.
- LED dimming lesson: PWM at a few hundred to a few thousand hertz looks steady to people but can flicker on high-speed cameras. The fix is PWM at tens of kilohertz or more, or analog dimming.
- The analog dimming circuit feeds a linear constant-current stage from an LM5010 buck converter on a 48 V bus. An LM358 senses the transistor and resistor drop so the buck output tracks the LED string voltage and wastes less heat.
- The line-following car uses a 320x240, 50 Hz black-and-white OV5116 camera, an LM1881 sync separator and a Freescale S12 microcontroller. Low resolution was chosen because the microcontroller's ADC is slow.
- The same car drives an RS-380SH motor through an MC33886 full bridge from a 7.2 V pack. Reverse is used for braking, and the text warns that the current surge when switching direction can reset the microcontroller without a strong 5 V supply.
- The manipulator controller, built on a 2407 DSP, shows common interface circuits: PC817 optocouplers for relay outputs, an LM2904 scaling 0-3.3 V to 0-5 V, and a 74153 selecting among encoder signals from 4 servo motors.
- The ultrasonic parking sensor pairs an MSP430F2274 with a CX20106 receiver chip tuned to 40 kHz. The authors avoided a multi-stage op-amp receiver because it tends to self-oscillate and is hard to debug. Page 27 gives the transmit pulse as 40 Hz, which looks like a typo for 40 kHz.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Machine vision basics: lighting, lenses, cameras, frame grabbers, example uses |
| 8-11 | TI DLP structured-light 3D vision reference design |
| 12-16 | Xilinx Zynq and Artix-7 camera designs |
| 17-19 | Lattice ECP3 USB 3.0 video bridge |
| 20-23 | Freescale DSP and processor options for smart cameras |
| 24-25 | Robot drive circuits built from 555 timers and logic chips |
| 25-31 | MSP430 ultrasonic parking sensor |
| 31-33 | RFID car security and tire pressure system |
| 35 | Camera-guided AGV navigation |
| 36-38 | Analog LED dimming for machine vision |
| 38-40 | Manipulator controller: PWM, relay and encoder circuits |
| 40-41 | Line-following car: camera capture, motor drive, power |
| 42-43 | Vision in self-driving: obstacle and road detection |
| 44-50 | Industry trends and market outlook |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
