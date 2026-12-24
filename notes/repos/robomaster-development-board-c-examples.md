# Development Board C Examples: official RoboMaster Type C board example projects

<!-- source: https://github.com/RoboMaster/Development-Board-C-Examples -->
<!-- section: embedded/tutorials -->
<!-- about: Official RoboMaster example projects for the Type C board, from LED and CAN motor basics to chassis, attitude and gimbal tasks and a complete robot program. -->

Official RoboMaster set of numbered embedded C example projects for the Development Board Type C, with a PDF tutorial. The examples go from lighting an LED to chassis, attitude and gimbal tasks, and end with a complete robot program in example 20.

[Repository](https://github.com/RoboMaster/Development-Board-C-Examples) · C · DJI RoboMaster (official) · license: see repository · last change 2022-09-03 · **[Code tour](../code-tours/robomaster-development-board-c-examples.md)**

## What you need

- RoboMaster Development Board Type C (STM32F4 family)
- MDK-ARM V5 (Keil)
- STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1
- STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1
- CMSIS-RTOS 1.02

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/RoboMaster/Development-Board-C-Examples/blob/master/readme.md) | Tool versions and a linked list of all examples |
| [`0.new_cubemx_program/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/0.new_cubemx_program) | New STM32CubeMX project; also holds the prebuilt `user_program.bin` |
| [`8.USART_receive_and_send/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/8.USART_receive_and_send) | Serial port send and receive |
| [`9.remote_control_dma/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/9.remote_control_dma) | Remote control reception using DMA |
| [`13.spi_bmi088/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/13.spi_bmi088) | Reading the BMI088 IMU |
| [`14.CAN/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/14.CAN) | Motor control over CAN |
| [`14.PWM_SNAIL/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/14.PWM_SNAIL) | Motor control by PWM |
| [`16.imu_temperature_control_task/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/16.imu_temperature_control_task) | IMU temperature control task |
| [`17.chassis_task/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/17.chassis_task) | Chassis control task |
| [`18.ins_task/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/18.ins_task) | Attitude estimation task |
| [`19.gimbal_task/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/19.gimbal_task) | Gimbal control task |
| [`20.standard_robot/`](https://github.com/RoboMaster/Development-Board-C-Examples/tree/master/20.standard_robot) | Complete robot program |

## Good to know

- The README gives no build, flash, wiring or configuration steps. It lists tool versions and links only, so look for instructions in the PDF tutorial.
- The tutorial is a PDF in the repository root with a Chinese file name. It is described as Chinese, so expect to need translation.
- Examples are numbered by topic, and some numbers cover two projects: 4, 5, 9 and 14 each have two folders.
- Basic peripheral examples also cover timers, PWM, a buzzer, a servo, key interrupts, ADC supply voltage, flash read and write, the IST8310 magnetometer and an OLED display.
- The README link for example 12 (OLED) points to `11.ist8310` by mistake. Open `12.oled/` directly.
- The README does not say which motors, chassis type or robot dimensions examples 17, 19 and 20 assume. Check the code before running them on your own robot.
- The last change was on 2022-09-03 and the listed tools are old, such as STM32CubeMX 5.2.1. The README does not say whether newer versions work.
- GitHub does not recognize the license as a standard one. Read `license.txt` before reusing the code.

## Known problems and fixes

- **19.gimbal_task: is the sign of error_delta wrong in gimbal_PID_calc, where motor_gyro is passed in?** By the PID formula, yes: the derivative of the error is minus the angular rate, so -motor_gyro fits. The reply agrees you may add the minus, but notes that similar angle loop code usually passes it as positive. No test reported, so check the sign with a low KD. ([issue 3](https://github.com/RoboMaster/Development-Board-C-Examples/issues/3))
- **The buzzer example stutters with the short HAL_Delay in the loop.** Use a longer delay. The asker found HAL_Delay(100) works. The reply advises more than 250 ms: Timer 4 runs at 84 MHz, so the lowest buzzer frequency is 84 MHz/(1000+1)/(20000+1), about 4.19 Hz. ([issue 2](https://github.com/RoboMaster/Development-Board-C-Examples/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
