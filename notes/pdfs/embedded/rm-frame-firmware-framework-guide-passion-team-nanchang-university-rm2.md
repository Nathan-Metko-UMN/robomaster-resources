# RM_Frame firmware framework guide, Passion team (Nanchang University), RM2021

<!-- source: https://github.com/gao-yun-hai/RM2021_frame -->
<!-- section: embedded/frameworks -->
<!-- about: Guide to a 2021 FreeRTOS firmware template for the RoboMaster Type A board, covering CubeMX pitfalls, serial DMA, motor drivers, PID tuning and offline detection. -->

Guide to RM_Frame, a FreeRTOS firmware template for the RoboMaster Development Board Type A (STM32F427IIH6), written by a Passion team member for the 2021 season. The cover is dated December 2020. Check its referee system decoding against the current protocol, since later seasons changed it.

[Chinese PDF](https://raw.githubusercontent.com/gao-yun-hai/RM2021_frame/main/rm_frame/%E7%A8%8B%E5%BA%8F%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3%E5%8F%8A%E9%99%84%E4%BB%B6/%E7%A8%8B%E5%BA%8F%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Repo](https://github.com/gao-yun-hai/RM2021_frame) · 31 pages · Passion, Nanchang University · 2021

## Key points

- It is a template, not finished robot code: the tasks are created but hold no control logic, so each robot type must fill them in. Vision sending, referee sending and chassis power limiting were also unfinished.
- Toolchain: Keil MDK-ARM 5.26.2.0, STM32CubeMX 5.5.0, STM32Cube FW_F4 1.24.2 and FreeRTOS 10.0.1. The author advises turning off CubeMX automatic updates.
- The code has three layers: low-level setup, modules and tasks. Algorithm, application, motor driver and communication modules are meant to be copied into other projects as .c/.h pairs; on another board, redo only the CubeMX setup.
- After regenerating with CubeMX, check that the critical section calls in main.c are still in place and comment out the generated timer callback, because offline_check.c defines its own. Keep custom code between the USER CODE markers.
- Serial receive uses DMA plus the idle-line interrupt. The handler clears the idle flag, stops DMA, resets the count (usually twice the expected data length), restarts DMA, decodes, then wakes the task with a FreeRTOS notification.
- Snail friction wheel motors run on PWM with a 20 ms period and 5-10% duty. ESC calibration at startup holds 10% for 2 s, then 5% for 1 s; a ramp function then raises the speed.
- Wireless PID tuning works with an open-source PC program from Nanjing University of Science and Technology. Comment out the motor PID init calls first; tuned values are lost on reset or power-off. It was tested on USART2, which conflicts with serial printing.
- Offline detection compares the last update time of each task and peripheral with the current time. A fault prints a message and blinks an LED; a low-priority task blinks a green LED every 1 s, so a stopped LED means another task has hung.
- For a 512-line external encoder, pulses feed a timer's external clock input and an external interrupt sets the count direction. Input capture is discouraged because it would fire 512 interrupts per turn.
- The author calls the mecanum and offline-detection code simple and suggests improving them from DJI's Type C board example or the 2019 official infantry code. Several sections are marked as to be continued, and the coding style chapter is only a heading.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Tool versions and CubeMX regeneration pitfalls |
| 8-9 | Framework layers and folder structure |
| 10-13 | Resource table and how to add a FreeRTOS task |
| 13-17 | Vision serial receive: DMA, idle interrupt, task notification |
| 17-19 | Referee system decoding flowchart |
| 19-20 | Wireless PID tuning |
| 21-23 | PWM friction wheel motors and ESC calibration |
| 23-24 | CAN motor driver and motor numbering |
| 24-25 | CRC check explained with an example |
| 26-27 | External encoder reading by timer |
| 28 | Offline detection, mecanum and power limit status |
| 28-29 | Adding the ARM math library in Keil |
| 30 | Board support files: init, CAN filter, DMA receive |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
