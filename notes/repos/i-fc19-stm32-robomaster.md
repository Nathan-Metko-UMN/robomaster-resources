# STM32-RoboMaster: STM32 tutorial code, DJI device manuals and old infantry firmware

<!-- source: https://github.com/i-FC19/STM32-RoboMaster -->
<!-- section: embedded/tutorials -->
<!-- about: STM32 tutorial projects for RoboMaster (GPIO, interrupts, UART, DMA, PWM, CAN motors) with DJI device manuals and infantry code from 2016 and 2019. -->

Example projects for the Alchemic Ronin blog series that teaches STM32 programming for RoboMaster, from GPIO to CAN motor control. It also collects DJI manuals, textbooks, the official 2016 and 2019 infantry code and XJTLU's 2019 infantry code. It is learning material, not one complete robot project.

[Repository](https://github.com/i-FC19/STM32-RoboMaster) · C · license: MIT · last change 2025-07-29

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/i-FC19/STM32-RoboMaster/blob/master/README.md) | Index in Chinese: links to each blog post, plus lists of textbooks, manuals and collected code |
| RoboMaster01/ to RoboMaster06/ | Tutorial projects in 13 folders (04 has 4 parts, 05 has 5). The README does not map folders to lessons |
| [`RM Device Doc/`](https://github.com/i-FC19/STM32-RoboMaster/tree/master/RM%20Device%20Doc) | DJI manuals: C620 and C615 ESCs, M3508, 6623 and Snail 2305 motors, A and B boards, OLED, remote receiver, MC02 main controller |
| [`Development Board Examples/`](https://github.com/i-FC19/STM32-RoboMaster/tree/master/Development%20Board%20Examples) | Official RoboMaster sample code for the development boards |
| [`RM2019 Official Infantry Open Source Code/`](https://github.com/i-FC19/STM32-RoboMaster/tree/master/RM2019%20Official%20Infantry%20Open%20Source%20Code) | Code for the infantry robot given to teams by the competition organizer in 2019 |
| [`RM2016 Official Infantry Open Source Code/`](https://github.com/i-FC19/STM32-RoboMaster/tree/master/RM2016%20Official%20Infantry%20Open%20Source%20Code) | Official main controller program for the 2016 infantry |
| [`2019 XJTLU Infantry/`](https://github.com/i-FC19/STM32-RoboMaster/tree/master/2019%20XJTLU%20Infantry) | 2019 embedded control code from Xi'an Jiaotong-Liverpool University |
| [`Textbook/`](https://github.com/i-FC19/STM32-RoboMaster/tree/master/Textbook) | C and C++ books, Mastering STM32, STM32F4 HAL and LL driver description, STM32F429 HAL guides, datasheet and reference manual |
| [`Music/`](https://github.com/i-FC19/STM32-RoboMaster/tree/master/Music) | Not explained in the README |

## Good to know

- Lesson order: introduction, GPIO, interrupts, UART/USART, DMA, clock tree, timers and PWM, CAN. The explanations are in the blog posts at alchemicronin.github.io, not in the README.
- Exercises: button-driven running lights, LED control from a PC, one-key message sending by DMA (polling, interrupt and UART-specific methods), keyboard echo, color and breathing LEDs, servo control, one-way and two-way motor control, CAN motor control and feedback.
- The README gives no build, flash or wiring steps, and does not name the IDE, toolchain or target board for the examples. Check the project files in each folder or the blog posts.
- The textbooks cover STM32F4 HAL and STM32F429, and the manuals cover the A and B boards. The README lists no C board manual, so expect to change pins and clock settings for newer hardware.
- The collected robot code dates from 2016 and 2019. Check it against current rules and referee system protocol before reuse.
- The M3508 documents include the user guide, maintenance manual, mixed-control tutorial and accessory kit guide. The README marks the C620 manual, M3508 user guide and accessory guide as Chinese, English and Japanese.
- The repository is under the MIT license. It also holds DJI manuals, textbooks and code from other sources, and the README states no separate terms for them.
- The repository was created and last changed on 2025-07-29 and has 0 stars. The README does not say how the account that hosts it relates to the blog author.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
