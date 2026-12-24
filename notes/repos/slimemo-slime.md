# slimemo/slime: copy of the RoboMaster Development Board Type C examples and tutorial (2021)

<!-- source: https://github.com/slimemo/slime -->
<!-- section: embedded/tutorials -->
<!-- about: 2021 copy of the RoboMaster Development Board Type C example projects, from LED basics to a full robot program, with the Chinese tutorial PDF. -->

A 2021 copy of the embedded C example set for the RoboMaster Development Board Type C, with its Chinese tutorial PDF. Numbered projects go from lighting an LED to chassis, attitude and gimbal tasks, ending in a full robot program. The uploader's team is not stated.

[Repository](https://github.com/slimemo/slime) · C · license: see repository · last change 2021-07-19

## What you need

- RoboMaster Development Board Type C (STM32F4 series)
- Keil MDK-ARM V5
- STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1
- STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1 with CMSIS-RTOS 1.02
- Peripherals for specific examples: remote control, OLED, servo, CAN motors, Snail PWM motors

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/slimemo/slime/blob/master/readme.md) | Tool versions and an index of all examples |
| [`0.new_cubemx_program/`](https://github.com/slimemo/slime/tree/master/0.new_cubemx_program) | Empty CubeMX starting project; the README also links a prebuilt `user_program.bin` here |
| [`8.USART_receive_and_send/`](https://github.com/slimemo/slime/tree/master/8.USART_receive_and_send) | Serial port send and receive |
| [`9.remote_control_dma/`](https://github.com/slimemo/slime/tree/master/9.remote_control_dma) | Remote control reception using DMA |
| [`11.ist8310/`](https://github.com/slimemo/slime/tree/master/11.ist8310) | IST8310 magnetometer reading |
| [`13.spi_bmi088/`](https://github.com/slimemo/slime/tree/master/13.spi_bmi088) | BMI088 IMU reading, over SPI according to the folder name |
| [`14.CAN/`](https://github.com/slimemo/slime/tree/master/14.CAN) | Motor control over CAN; `14.PWM_SNAIL/` covers PWM motor control |
| [`15.freeRTOS_LED/`](https://github.com/slimemo/slime/tree/master/15.freeRTOS_LED) | First FreeRTOS task example |
| [`17.chassis_task/`](https://github.com/slimemo/slime/tree/master/17.chassis_task) | Chassis control task |
| [`18.ins_task/`](https://github.com/slimemo/slime/tree/master/18.ins_task) | Attitude estimation task |
| [`19.gimbal_task/`](https://github.com/slimemo/slime/tree/master/19.gimbal_task) | Gimbal control task |
| [`20.standard_robot/`](https://github.com/slimemo/slime/tree/master/20.standard_robot) | Full robot program, the last example in the series |

## Good to know

- The README gives no build, flashing, wiring or configuration steps. It lists only tool versions and links to the examples; any further instructions would have to come from the Chinese PDF, which was not read for this note.
- The tutorial PDF in the top folder is in Chinese and is the companion document to the numbered examples. Its file name is also Chinese.
- The repository was created and last changed on 2021-07-19, so it shows no later fixes. Look for the original or a newer version of the example set before starting new work.
- The README link for example 12 (OLED) points to `11.ist8310` by mistake. Open `12.oled/` directly.
- Some numbers are used twice: 4, 5, 9 and 14 each have two folders, for example `9.remote_control_dma/` and `9.remote_control_printf_pc/`.
- The README does not say which robot type, motors or chassis layout examples 17 to 20 assume. Check motor IDs, dimensions and control gains in the code before running them on another robot.
- GitHub does not recognize the license as a standard one. Read `license.txt` before reusing the code; its terms were not checked for this note.
- The README does not describe any changes from the original example set, and reports no test results.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
