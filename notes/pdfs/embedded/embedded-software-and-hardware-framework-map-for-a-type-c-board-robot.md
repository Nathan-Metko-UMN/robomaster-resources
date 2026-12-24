# Embedded software and hardware framework map for a Type C board robot (RobomasterRobotCode)

<!-- source: https://github.com/aldington-david/RobomasterRobotCode -->
<!-- section: embedded/frameworks -->
<!-- about: One-page map of Type C board firmware: peripheral and DMA allocation, interrupts, and FreeRTOS task flows for gimbal, shooter, chassis, attitude and referee data. -->

One-page mind map of the firmware in the GitHub repository aldington-david/RobomasterRobotCode, dated 2024-06-13. It covers peripheral allocation, interrupts and every FreeRTOS task for infantry, hero and sentry robots on the RoboMaster Type C board. Team and season are not stated.

[Chinese PDF](https://raw.githubusercontent.com/aldington-david/RobomasterRobotCode/infantry2/ROBOMASTER%20%E5%B5%8C%E5%85%A5%E5%BC%8F%E8%BD%AF%E7%A1%AC%E4%BB%B6%E6%A1%86%E6%9E%B6.pdf) · [Repo](https://github.com/aldington-david/RobomasterRobotCode) · 1 page

## Key points

- Hardware covered: four 3508 chassis motors, 6020 yaw and pitch motors, a 3508 or 2006 feeder motor, and friction wheels driven by either 3508 motors (CAN) or Snail motors (PWM on TIM1).
- Serial ports: the DBUS remote uses UART3. USART1 and USART6 use double-buffered DMA in both directions; USART6 serves the referee system, and USART1 serves the vision computer or a Matlab link, chosen by a global macro.
- Receive pattern: the UART idle interrupt stops DMA, computes the length, swaps buffers, pushes data to a FIFO and notifies a parser task. Referee packets are then parsed byte by byte with a CRC8 header check and a CRC16 full check.
- Transmit pattern: tasks put content and length in FIFOs, then notify a send task for that port. A flag handles the case where the DMA interrupt returns early, and the scheduler is paused while DMA is loaded.
- Attitude: BMI088 and IST8310 data are read by DMA, corrected for gyro drift and rotated to the gimbal body frame. One unscented Kalman filter corrects the magnetometer against a World Magnetic Model vector; a second estimates the quaternion.
- Gimbal: angle and speed PID loops, a first-order Kalman filter on motor current and a second-order one on vision commands. Stick or mouse input is blended with vision, and vision weight drops as manual input grows.
- Shooter: a state machine covers stop, spin-up, ready, single shot and continuous fire. A single shot turns an 8-slot feeder by 1/8 turn. It skips shots that would exceed barrel heat, and uses preset muzzle speeds if the referee system is offline.
- Chassis power: motor current is scaled down when the referee power buffer passes its limit. If the referee system is offline, the code uses the last limit received, or a fixed programmed value if none ever arrived.
- The sentry has its own chassis branch: it finds its allowed angle range, then moves randomly inside it by varying the angle step and its frequency. The mecanum chassis branch has follow-gimbal, no-follow, spinning, locked and no-force modes.
- Calibration is started from the remote with buzzer prompts: gimbal center and end stops (with or without a yaw hard stop), gyro, magnetometer and chassis motor ID reset. Results are kept in flash and loaded at boot.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Whole document: a single large mind map with pin and DMA allocation, interrupt flows, and flowcharts for each FreeRTOS task |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
