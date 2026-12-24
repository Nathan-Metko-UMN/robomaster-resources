# DJI RoboMaster Development Board Type C: Embedded Software Tutorial (v1.0, January 2020)

<!-- source: https://bbs.robomaster.com/article/9544 -->
<!-- section: embedded/tutorials -->
<!-- about: DJI's official 2020 course for the Type C board: cubeMX, HAL drivers, CAN motors, FreeRTOS, PID, attitude estimation, and chassis and gimbal control. -->

DJI's official 296-page course for the Type C main controller (STM32F407IG), in 21 chapters from first LED to a full robot program. This copy, shared on the forum in December 2023, has bookmarks. It dates from 2020, so check referee system details against the current protocol.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/05/212942k01113z230s4x80x.attach/RoboMaster%E5%BC%80%E5%8F%91%E6%9D%BFC%E5%9E%8B%E5%B5%8C%E5%85%A5%E5%BC%8F%E8%BD%AF%E4%BB%B6%E6%95%99%E7%A8%8B%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9544) · 296 pages · DJI RoboMaster (official) · 2020

## Key points

- Each chapter follows one pattern: key points, theory, cubeMX setup, code walk-through, flowchart, expected result, and often an advanced section. The toolchain is cubeMX plus Keil MDK-ARM V5 with the HAL library, and FreeRTOS 10.0.1 through the CMSIS V1 interface.
- Base clock setup: 12 MHz external crystal, /M 6, *N 168, /P 2, giving a 168 MHz core. APB1 prescaler is 4 and APB2 is 2. Set Debug to Serial Wire.
- Servo outputs use timers 1 and 8 with prescaler 167 and reload 19999, giving 50 Hz. Pulses of 0.5 to 2.5 ms set the angle. The buzzer is on PD14 (timer 4, channel 3).
- Battery voltage is read on PF10 (ADC3 channel 8) through a 200k/22k divider, so the pin voltage is multiplied by about 10.09. The chip's internal 1.2 V reference is averaged over 200 samples to correct for supply drift.
- The remote receiver arrives on USART3 at 100000 baud in 18-byte frames. The code uses DMA with two buffers and the idle interrupt, then joins bits into 11-bit channels. USART1 at 115200 sends debug text by DMA.
- CAN control: ID 0x200 carries current commands for ESCs 1 to 4, which reply on 0x201 to 0x204. ID 0x1FF drives the yaw, pitch and shooter motors. The M3508 regulates current, hence torque, while the GM6020 takes a voltage command.
- The IMU is heated under PID control because gyro zero drift changes with temperature; a stable temperature keeps the measured offset valid. The chapter also shows simulated plots of badly tuned P, I and D terms.
- Attitude uses the Mahony filter on BMI088 gyro and accelerometer data plus the IST8310 magnetometer, with the sample rate changed from 512 to 1000 Hz. The BMI088 is read over SPI with DMA; the IST8310 uses I2C. Euler formulas are given for yaw-pitch-roll and yaw-roll-pitch gimbals.
- Chassis control covers mecanum kinematics and one speed PID per wheel, with a correction factor for a gimbal mounted off center. Wheels are mounted in the O pattern because the X pattern turns poorly.
- Gimbal control is a cascade: the outer angle loop sets the target for the inner angular speed loop. It has separate modes for gyro angle and motor encoder angle, with software angle limits that protect the hard stops.
- The last chapter outlines the full robot firmware: calibration saved to flash, offline detection, OLED status at 10 Hz, servo, shooter and voltage tasks, and byte-by-byte referee data parsing with CRC checks.

## Where to look

| Pages | Topic |
|---|---|
| 12-24 | Board functions, cubeMX and Keil setup, debugging |
| 25-59 | GPIO, delays, timers and interrupts |
| 60-84 | PWM: LED, buzzer and servos |
| 85-106 | Button interrupts and ADC battery voltage |
| 107-129 | Serial ports, DMA and remote decoding |
| 130-138 | Flash storage and boot modes |
| 139-175 | I2C: IST8310 magnetometer and OLED |
| 176-188 | SPI and the BMI088 IMU |
| 189-207 | CAN bus and RoboMaster motor control |
| 208-223 | FreeRTOS tasks and scheduling |
| 224-240 | IMU temperature control and PID tuning |
| 241-257 | Mecanum chassis control |
| 258-273 | Attitude estimation with Mahony |
| 274-283 | Gimbal cascade PID |
| 284-295 | Full robot firmware structure and referee parsing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
