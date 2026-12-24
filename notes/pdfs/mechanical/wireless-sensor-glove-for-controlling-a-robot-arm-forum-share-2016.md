# Wireless sensor glove for controlling a robot arm (forum share, 2016)

<!-- source: https://bbs.robomaster.com/article/2494 -->
<!-- section: mechanical/custom-controller -->
<!-- about: Short 2016 overview of a gyroscope glove that controls a servo robot arm by radio, using MPU6050, STM32F103 and NRF24L01 parts. -->

Eight-page project summary, dated April 2016, of a glove with gyroscopes that makes a servo robot arm copy the wearer's hand. The author's team is not stated, and it is a general project, not a RoboMaster robot. It predates current custom controller rules, so check those first.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201604/28/160529o66km602fxpvpq1x.attach/%E6%9C%BA%E6%A2%B0%E8%87%82%E6%97%A0%E7%BA%BF%E6%93%8D%E6%8E%A7%E6%89%8B%E5%A5%97.pdf) · [Forum post](https://bbs.robomaster.com/article/2494) · 8 pages · not stated

## Key points

- Signal chain: MPU6050 sensors on the glove, an STM32F103 (Cortex-M3) that computes angles, an NRF24L01 radio link, then a second STM32 that drives the arm's servos with PWM.
- Angle estimation is simple: read the MPU6050 over I2C in a timer interrupt matched to the sample rate, apply a Kalman filter, then integrate angular rate. The document does not discuss integration drift.
- The radio is connected over SPI. The glove side sends processed angles, and the arm side replies with an acknowledgment and outputs PWM to the servos.
- Stated specifications: 7.4 V supply, 0 to 15 m working range, error within plus or minus 5%, room-temperature use. No test method or data backs these numbers.
- The authors say the arm has the same degrees of freedom as a human arm, which is why it can follow the operator. They do not explain how glove angles map to joints. A screen shows status and buttons add extra control.
- It gives no code, circuit schematic, sensor count or placement, filter settings, latency figure or mechanical drawings, only block diagrams. Use it as a concept overview, not a build guide.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Background and motivation |
| 3 | Overall working principle |
| 4 | Servo, gyroscope, main controller and radio choices |
| 5 | Hardware block diagram |
| 5-6 | Software flow |
| 6-7 | Specifications |
| 7-8 | Conclusion and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
