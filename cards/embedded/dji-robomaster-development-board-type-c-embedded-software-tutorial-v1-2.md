# DJI RoboMaster Development Board Type C: Embedded Software Tutorial (v1.0, 2020)

<!-- source: https://github.com/RoboMaster/Development-Board-C-Examples -->
<!-- section: embedded/tutorials -->
<!-- about: DJI's official Type C board course, from cubeMX setup and STM32 peripherals to CAN motors, FreeRTOS, attitude estimation, and chassis and gimbal control. -->

DJI's official 296-page course for the Type C board (STM32F407IG), going from a first LED to a full infantry-style robot program. It accompanies the Development-Board-C-Examples code. Written in 2020, so its referee system parsing and tool versions are dated; check the current protocol.

[Chinese PDF](https://raw.githubusercontent.com/RoboMaster/Development-Board-C-Examples/master/RoboMaster%E5%BC%80%E5%8F%91%E6%9D%BFC%E5%9E%8B%E5%B5%8C%E5%85%A5%E5%BC%8F%E8%BD%AF%E4%BB%B6%E6%95%99%E7%A8%8B%E6%96%87%E6%A1%A3.pdf) · [Repo](https://github.com/RoboMaster/Development-Board-C-Examples) · 296 pages · DJI RoboMaster (official) · 2020

## Key points

- The course has 21 chapters (0-20). Most follow one pattern: basics, cubeMX setup, code walkthrough, flowchart, expected result, then deeper theory. Tools are cubeMX, Keil MDK-ARM V5, the HAL library and FreeRTOS 10.0.1 through CMSIS-RTOS V1.
- Clock recipe for the board: 12 MHz external crystal, /M 6, *N 168, /P 2, APB1 divider 4, APB2 divider 2. That gives 168 MHz for timers on APB2 and 84 MHz for timers on APB1, the base for every timer calculation in the course.
- Timer rate is clock / ((PSC+1) x (ARR+1)). Worked cases: 16799 and 4999 give 2 Hz; the buzzer (PD14, TIM4 channel 3) with 0 and 20999 gives 4 kHz; servo outputs on TIM1 and TIM8 with 167 and 19999 give 50 Hz.
- Battery voltage is read on PF10 (ADC3 channel 8) through a 200k/22k divider, so the reading is scaled by about 10.09. The code averages 200 samples of the chip's internal 1.2 V reference to correct for supply drift.
- The remote receiver (DBUS) uses USART3 at 100000 baud with 18-byte frames and 11-bit channels. Reception uses DMA with two buffers plus the idle interrupt, which keeps CPU load low; USART1 at 115200 prints the decoded values.
- Motor CAN: ID 0x200 carries current commands for ESCs 1-4, which reply on 0x201-0x204; the gimbal and feeder frame uses 0x1FF. M3508 commands span -16384 to 16384. The bit timing example uses a 42 MHz APB1 clock with prescaler 3.
- M3508 and GM6020 respond differently: the M3508 ESC closes a current loop, so the command sets torque, while the GM6020 command sets voltage. An unloaded M3508 therefore speeds up quickly even with a small command.
- The IMU is held at a set temperature under PID control because gyro zero drift changes with temperature; a stable temperature keeps the measured offset valid. Simulated plots show steady-state error from low P, slow settling or overshoot from a badly sized I, and oscillation from high D.
- Attitude estimation ports the open-source Mahony filter at 1000 Hz, fusing the BMI088 gyro and accelerometer with the IST8310 magnetometer. SPI uses DMA. The Euler formula must match the gimbal axis order, yaw-pitch-roll on RoboMaster robots.
- The chassis chapter derives mecanum wheel speeds, recommends the O-type wheel layout because the X-type turns poorly, and adds a correction factor for a gimbal mounted off center. Each wheel has its own speed PID.
- The gimbal uses cascaded PID: an outer angle loop sets the target for an inner angular rate loop. Angle limits protect the hard stops, and startup raises pitch slowly before centering yaw to avoid mechanical damage.
- The last chapter outlines the full robot program: calibration saved to flash, offline device detection with buzzer alarms, OLED status, servo, shooter, battery estimate and referee system parsing with CRC checks.

## Where to look

| Pages | Topic |
|---|---|
| 12-24 | Factory demo, cubeMX project setup, Keil settings and debugging |
| 25-59 | GPIO, LEDs, delays, timers, interrupts and clock calculations |
| 60-84 | PWM: LED color, buzzer and servos |
| 85-106 | Button interrupts; ADC battery voltage reading |
| 107-129 | Serial ports, DMA and remote control decoding |
| 130-138 | Flash storage and boot modes |
| 139-175 | I2C: IST8310 magnetometer and OLED display |
| 176-188 | SPI and the BMI088 IMU |
| 189-207 | CAN bus, motor commands and feedback, bit timing |
| 208-223 | FreeRTOS tasks and scheduling |
| 224-240 | IMU temperature control and PID tuning |
| 241-257 | Chassis task and mecanum kinematics |
| 258-273 | Attitude estimation: Mahony filter and quaternions |
| 274-283 | Gimbal task and cascaded PID |
| 284-295 | Full robot software structure, offline detection, referee system parsing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
