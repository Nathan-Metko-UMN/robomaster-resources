# RT-Thread_RM_board: RT-Thread Nano 3.1.3 port for RoboMaster type A and C boards

<!-- source: https://github.com/luoxiaopin/RT-Thread_RM_board -->
<!-- section: embedded/tutorials -->
<!-- about: Port of RT-Thread Nano 3.1.3 to the RoboMaster type A and type C boards, with one LED-blink Makefile project per board, porting steps and board schematics. -->

Example port of the RT-Thread Nano 3.1.3 real-time operating system to DJI's RoboMaster type A and type C development boards, by GitHub user luoxiaopin. Each board has its own project, which only blinks the onboard LEDs. It contains no robot control code.

[Repository](https://github.com/luoxiaopin/RT-Thread_RM_board) · C · license: Apache-2.0 · last change 2021-06-01

## What you need

- RoboMaster development board type A (STM32F427) or type C (STM32F407)
- RT-Thread Nano 3.1.3 source archive, if repeating the port by hand
- STM32CubeMX 6.2.1
- STM32CubeMX F4 package 1.26.1
- arm-none-eabi-gcc 9.3.1
- make 4.2
- Ozone or J-Flash to load the firmware

## Build and run

1. Install the compiler and make; the setup note is `doc/readme/arm_none_eabi_gcc.md`.
2. Open a terminal in the folder that holds the Makefile for your board and run `make -j`.
3. Load the built firmware onto the board with Ozone or J-Flash.
4. Check the LEDs: type A toggles green (PF14) and red (PE11) every 500 ms; type C steps through three TIM5 PWM channels at 500 ms intervals.
5. For your own CubeMX project, disable `HardFault_Handler`, `PendSV_Handler` and `SysTick_Handler`; copy RT-Thread `components`, `include`, `src` and cortex-m4 `libcpu` files to `Middlewares/Third_Party/RT_Thread/`.
6. Copy `board.c` and `rtconfig.h` from the RT-Thread `bsp` folder to `RT_Thread/`, then add the C sources, include paths and `context_gcc.S` to the Makefile.
7. Add `-Wa,-mimplicit-it=thumb` to `ASFLAGS`, add the `.S` file to `OBJECTS` and `vpath`, add a `.S` build rule, and make the assembly rules use `ASFLAGS` instead of `CFLAGS`.
8. In the startup file (near line 100), change `bl main` to `bl entry`. On type C, also start TIM5 and PWM channels 1 to 3 by hand in the timer source file.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/luoxiaopin/RT-Thread_RM_board/blob/master/README.md) | Porting steps, Makefile changes and LED test code (Chinese) |
| [`rm_deve_board_a_rt_thread/`](https://github.com/luoxiaopin/RT-Thread_RM_board/tree/master/rm_deve_board_a_rt_thread) | LED-blink project for the type A board |
| [`rm_deve_board_c_rt_thread/`](https://github.com/luoxiaopin/RT-Thread_RM_board/tree/master/rm_deve_board_c_rt_thread) | LED-blink project for the type C board |
| `doc/readme/arm_none_eabi_gcc.md` | Setup note for the Makefile and arm-none-eabi-gcc toolchain |
| `doc/schematic/` | Schematic PDFs for the type A and type C boards |
| [`LICENSE`](https://github.com/luoxiaopin/RT-Thread_RM_board/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The startup code calls RT-Thread's `entry` instead of `main`. `entry` starts the kernel and runs `main` as a thread, so `main` can call `rt_thread_mdelay` directly.
- The README describes only LED output. It mentions no drivers for CAN, motors, IMU, remote control or the referee system, so a team would have to add these.
- The three interrupt handlers must be left out of the CubeMX output when porting by hand. Check this setting before regenerating code.
- The README also points to RT-Thread's official guide for installing Nano as a CubeMX package, and calls that route convenient too. It avoids copying the files by hand.
- Type C LEDs are on PH10, PH11 and PH12, driven by TIM5 channels 1, 2 and 3. Type A LEDs are plain GPIO pins.
- The repository was created and last changed on 2021-06-01, so its tool versions date from then. The README does not discuss newer versions.
- No team or season is named, and the README gives no timing, memory or reliability measurements.
- The repository is licensed under Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
