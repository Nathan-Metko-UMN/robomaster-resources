# Code guide for the RM development board auto-aim car firmware, college version (2017)

<!-- source: https://github.com/oym1994/RM_Main_Board_Code_College -->
<!-- section: embedded/robot-code -->
<!-- about: Short 2017 guide to STM32 HAL and FreeRTOS firmware for an auto-aim car: tasks, control modes, communication, calibration and gimbal troubleshooting. -->

A 9-page guide dated August 2017 to STM32 firmware that runs the chassis, gimbal and auto-aim shooting of an autonomous car on the RM development board. The repository calls it the official college version. It is old: check the hardware and referee protocol against current ones before reuse.

[Chinese PDF](https://raw.githubusercontent.com/oym1994/RM_Main_Board_Code_College/master/documentation.pdf) · [Repo](https://github.com/oym1994/RM_Main_Board_Code_College) · 9 pages · 2017

## Key points

- The firmware is built on STM32Cube HAL drivers plus FreeRTOS in a Keil project. Custom code must sit between the USER CODE BEGIN and END markers, or Cube overwrites it when the project is regenerated.
- Three tasks run in parallel: Gimbal (gimbal, friction wheels, feeder motor) every 5 ms, Chassis every 10 ms, and Error for offline modules. They exchange data through global variables.
- In auto mode, the gimbal turns the armor plate's X/Y image offset into yaw and pitch corrections. PnP distance and a fitted cubic equation add the pitch compensation. With no image it holds position, then recenters after 2 s.
- Yaw feedback depends on the mode: the motor encoder when relative gimbal position matters, as in auto shooting, or a single-axis gyro module. The onboard MPU6500 gives angular rate feedback, and a PID loop holds the IMU temperature steady.
- Chassis following has a deadband against jitter and cuts its output when the error is too large, which prevents runaway spinning. Wheel outputs are zeroed if the remote signal is lost. The auto_chassis_follow_gim setting selects following during auto shooting.
- Offline detection compares each module's last receive time with a timeout and signals the highest-priority fault by buzzer or LED. Call err_detector_callback() in each module's receive interrupt.
- Serial receive uses DMA with only the UART idle interrupt enabled. MyUartFrameIRQHandler() parses the buffer, drops frames that do not match the protocol and restarts DMA, so a partial frame does not break later parsing.
- After assembling the gimbal, hold it at center and set gAppParam.Gimbal.NeedCali to 1 in the debugger. This saves the center encoder value to flash.
- If the gimbal runs away with unmodified code, suspect positive feedback. Flip the sign of the position loop output first, then the sign of the angular rate feedback. Gyro mounting direction, motors and ESCs are possible causes.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | System structure and chassis control in auto mode |
| 3-4 | Gimbal control in auto mode and pitch compensation |
| 4-5 | Cube-generated code and the bsp driver files |
| 5 | Main function and task creation |
| 5-6 | Gimbal task, modes and PID flow |
| 6-7 | Chassis task, modes and PID flow |
| 8 | Offline detection task and UART receive |
| 8-9 | CAN receive and send |
| 9 | Gimbal center calibration and runaway gimbal fixes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
