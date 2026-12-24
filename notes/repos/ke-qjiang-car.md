# CAR: RT-Thread board support package and robot code for RoboMaster Board Type C

<!-- source: https://github.com/Ke-Qjiang/CAR -->
<!-- section: embedded/drivers -->
<!-- about: RT-Thread BSP for the RoboMaster Board Type C (STM32F407) with Keil and IAR projects, plus undocumented robot code in `src/`; no onboard IMU support in the BSP. -->

RT-Thread 4.1.1 board support package (BSP) for the DJI RoboMaster Development Board Type C (STM32F407), with robot code added in `src/`. The README covers only the BSP; it does not say which robot the code runs, how complete it is, or which team wrote it.

[Repository](https://github.com/Ke-Qjiang/CAR) · C · license: not stated · last change 2025-07-10

## What you need

- RoboMaster Development Board Type C (STM32F407IGH6TR, 168 MHz, 1024 KB flash, 192 KB RAM)
- ST-Link, J-Link or DAPLink on the board's MX1.25 4-pin SWD port
- Keil MDK5 or IAR (projects included), or GCC
- RT-Thread (startup log in the README shows 4.1.1)
- RT-Thread ENV tool, for `menuconfig`, `pkgs` and `scons`
- Serial terminal such as MobaXterm or Xshell, 115200-8-1-N
- XT30 or USB power for CAN, 5 V servo output and IMU heater

## Build and run

1. Connect the debugger to the board's MX1.25 4-pin debug port. Power the board from the debug port (3.3 V), micro USB or XT30. The board has no power LED.
2. Open `project.uvprojx` in Keil MDK5, build, and download. The project is set to ST-Link by default.
3. Check that the LED blinks blue, which the README gives as the sign that the system is running.
4. Open the console on the 4-pin port labelled UART2 on the case (it is UART1 in software) at 115200-8-1-N, then reset. The RT-Thread banner and `msh >` prompt should appear.
5. To enable more peripherals, open the ENV tool in the repository root, run `menuconfig`, save and exit.
6. Run `pkgs --update` to fetch the selected software packages.
7. Regenerate the IDE project with `scons --target=mdk5` (or `mdk4`, `iar`).

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/Ke-Qjiang/CAR/tree/master/src) | Robot-specific code, according to the README |
| [`README.md`](https://github.com/Ke-Qjiang/CAR/blob/master/README.md) | BSP guide in Chinese: pins, peripheral support, build and flash steps |
| [`project.uvprojx`](https://github.com/Ke-Qjiang/CAR/blob/master/project.uvprojx) | Keil MDK5 project to open first |
| [`project.eww`](https://github.com/Ke-Qjiang/CAR/blob/master/project.eww) | IAR workspace |
| [`applications/`](https://github.com/Ke-Qjiang/CAR/tree/master/applications) | Application folder; contents not described |
| [`board/`](https://github.com/Ke-Qjiang/CAR/tree/master/board) | Board folder; contents not described |
| [`libraries/`](https://github.com/Ke-Qjiang/CAR/tree/master/libraries) | Libraries folder; contents not described |
| [`rt-thread/`](https://github.com/Ke-Qjiang/CAR/tree/master/rt-thread) | RT-Thread folder kept inside the repository |
| [`Kconfig`](https://github.com/Ke-Qjiang/CAR/blob/master/Kconfig) | Configuration options used by `menuconfig` |
| [`rtconfig.h`](https://github.com/Ke-Qjiang/CAR/blob/master/rtconfig.h) | RT-Thread configuration header |
| [`rtconfig.py`](https://github.com/Ke-Qjiang/CAR/blob/master/rtconfig.py) | Build configuration for SCons |
| [`src.zip`](https://github.com/Ke-Qjiang/CAR/blob/master/src.zip) | Archive named after `src/`; its relation to that folder is not explained |

## Good to know

- The README does not describe the code in `src/`: no robot type, motor list, CAN IDs, wiring, control design or test results. You must read the source to judge it.
- The BSP does not support the onboard BMI088 IMU or IST8310 magnetometer. The README notes that a software package exists for the BMI088.
- Listed as supported: GPIO, UART1 (console), UART3 (DBUS), UART6, CAN1/2, SPI2, software I2C (SDA PF0, SCL PF1), and PWM on TIM1 CH1-4, TIM4 CH3, TIM5 CH1-3, TIM8 CH1-3.
- The README says only GPIO and UART1 are on by default and the rest is enabled through ENV. Check `.config` and `rtconfig.h`, since this copy may differ after the robot code was added.
- The README lists both the green and blue LEDs on PH11, so at least one entry is probably wrong. Check the board manual before using these pins.
- SCons can generate CMake files for use in CLion. The README links to an RT-Thread forum article for the steps but gives no GCC build commands.
- The README credits the open-source embedded control framework of the Hunan University YueLu team, `HNUYueLuRM/basic_framework`, as its main reference.
- The README's link to the STM32 peripheral driver guide points to `../docs`, outside this repository, so it will not work here.
- No license is stated. The repository was created and last changed on 2025-07-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
