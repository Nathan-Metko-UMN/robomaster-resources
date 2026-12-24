# HNU_RM_SHARK_C: RT-Thread 4.1.1 firmware and board support for the RoboMaster Type C board

<!-- source: https://github.com/Solonix-Chu/HNU_RM_SHARK_C -->
<!-- section: embedded/frameworks -->
<!-- about: RT-Thread 4.1.1 board support and robot code for the STM32F407 RoboMaster Type C board, with Keil, IAR and GCC builds; the robot code itself is undocumented. -->

RT-Thread port for DJI's RoboMaster Type C board (STM32F407), with robot code added in `src/`. The README documents only the board support, not which robot the code drives or how complete it is. The README jokes that this team and Hunan University's YueLu team are both "HNU", but never gives this team's full university name.

[Repository](https://github.com/Solonix-Chu/HNU_RM_SHARK_C) · C · license: not stated · last change 2024-04-22

## What you need

- RoboMaster Type C board (STM32F407IGH6TR, 168 MHz, 1024 KB flash, 192 KB RAM including 64 KB CCM)
- ST-Link, J-Link or DAPLink debugger with an MX1.25 4-pin SWD cable
- Keil MDK5 (the README's example), IAR, or a GCC toolchain
- RT-Thread ENV tool, for `menuconfig`, `pkgs` and `scons`
- RT-Thread 4.1.1 (a copy is in `rt-thread/`)
- Serial terminal such as MobaXterm or Xshell
- XT30 or USB power for CAN, 5 V servo output and IMU heater

## Build and run

1. Connect the debugger to the board's MX1.25 4-pin SWD port. Power the board from the debug port's 3.3 V, micro USB or XT30. The board has no power LED.
2. Open `project.uvprojx` in Keil MDK5, build, and download. The project is set up for ST-Link by default.
3. Check that the blue LED blinks periodically. This is the result the README describes for a successful flash.
4. Open a terminal at 115200 8-N-1 on the 4-pin port labeled UART2 on the case (UART1 in software). Reset the board and look for the RT-Thread banner and the `msh >` prompt.
5. To enable more peripherals, open the ENV tool in the repository root, run `menuconfig`, then save and exit.
6. Run `pkgs --update` to fetch the selected software packages.
7. Regenerate the IDE project with `scons --target=mdk5` (or `mdk4`, `iar`).

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/tree/master/src) | Robot-specific code, 75 files; start here to judge the robot software |
| [`applications/main.c`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/applications/main.c) | Application main source file |
| [`board/board.c`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/board/board.c) | Board-level source, with `board.h` beside it |
| [`board/Kconfig`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/board/Kconfig) | Board options for `menuconfig` |
| [`board/CubeMX_Config/CubeMX_Config.ioc`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/board/CubeMX_Config/CubeMX_Config.ioc) | STM32CubeMX pin and peripheral configuration |
| [`board/linker_scripts/`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/tree/master/board/linker_scripts) | Linker scripts for IAR (`link.icf`), GCC (`link.lds`) and Keil (`link.sct`) |
| [`libraries/HAL_Drivers/`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/tree/master/libraries/HAL_Drivers) | RT-Thread drivers for STM32 peripherals, including `drv_can.c` and `drv_pwm.c` |
| [`rt-thread/`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/tree/master/rt-thread) | Bundled RT-Thread source, 2081 files |
| [`project.uvprojx`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/project.uvprojx) | Keil MDK5 project |
| [`project.eww`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/project.eww) | IAR workspace |
| [`rtconfig.py`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/rtconfig.py) | SCons build and toolchain settings |
| [`.config`](https://github.com/Solonix-Chu/HNU_RM_SHARK_C/blob/master/.config) | Saved `menuconfig` configuration |

## Good to know

- The README does not explain the code in `src/`: no robot type, motor list, CAN IDs, wiring, control design or test results. Expect to read the source to learn these.
- The README lists the onboard BMI088 IMU (a software package exists) and IST8310 magnetometer as not yet supported. The library index lists IMU, magnetometer and HT/LK motor modules in `src/`. Check the source before relying on either statement.
- Peripherals listed as supported: GPIO, UART1 (console), UART3 (DBUS receiver), UART6, CAN1, CAN2, SPI2, software I2C (SDA PF0, SCL PF1), and PWM on TIM1, TIM4, TIM5 and TIM8.
- The README says only GPIO and UART1 are on by default and the rest need `menuconfig`. The repository has its own `.config`, so check what it actually enables.
- The README gives PH11 for both the green and blue LEDs, so at least one is wrong. Check the pin in the CubeMX file or DJI's board manual.
- The README credits Hunan University YueLu's `basic_framework` (https://github.com/HNUYueLuRM/basic_framework) as its main reference. Compare the two before choosing one.
- SCons can also generate CMake files for developing in CLion. The README recommends this and links to a Chinese guide on the RT-Thread forum.
- The advanced driver guide is linked as `../docs/`, which is outside this repository, so that link will not work here.
- No license is stated for the team's code, so ask the authors about reuse. The last change was on 2024-04-22, and no season is given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
