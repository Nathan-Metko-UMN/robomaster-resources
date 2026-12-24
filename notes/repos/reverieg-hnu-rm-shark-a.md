# HNU_RM_SHARK_A: RT-Thread board support package for the RoboMaster Type A board

<!-- source: https://github.com/reverieg/HNU_RM_SHARK_A -->
<!-- section: embedded/frameworks -->
<!-- about: RT-Thread board support package for the RoboMaster Type A board (STM32F427) with GPIO, UART, CAN and SD card support; SPI, I2C and PWM are not supported yet. -->

RT-Thread port for the RoboMaster Type A development board (STM32F427IIH6). It boots the RTOS with a serial shell; GPIO, UART, CAN and SD card are listed as supported. The README describes no robot control code. The team is not stated.

[Repository](https://github.com/reverieg/HNU_RM_SHARK_A) · C · license: not stated · last change 2023-12-26

## What you need

- RoboMaster Type A board: STM32F427IIH6, 180 MHz, 2048 KB flash, 256 KB RAM
- 24 V DC supply on the XT30 connector
- USB or J-Link connection to a PC
- Keil MDK5, IAR or GCC
- RT-Thread ENV tool (`menuconfig`, `pkgs`, `scons`) to enable more peripherals
- Serial terminal at 115200-8-1-N

## Build and run

1. Power the board with 24 V through the XT30 connector and connect it to the PC by USB or J-Link.
2. Open `project.uvprojx` in Keil MDK5, compile, and download to the board. Check the debugger setting first, because the README leaves the probe name as a placeholder.
3. Check that the green LED (D9, PE14) blinks.
4. Open the board's serial port at 115200-8-1-N and reset the board. The RT-Thread banner and the `msh >` prompt should appear.
5. To enable more peripherals, open the ENV tool in the repository root, run `menuconfig`, then save and exit.
6. Run `pkgs --update` to update the software packages.
7. Run `scons --target=mdk5` to regenerate the project (`mdk4` and `iar` are the other listed targets).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/reverieg/HNU_RM_SHARK_A/blob/master/README.md) | Board resources, peripheral support table, quick start and power warning (Chinese) |
| [`project.uvprojx`](https://github.com/reverieg/HNU_RM_SHARK_A/blob/master/project.uvprojx) | Keil MDK5 project to open first |
| [`project.eww`](https://github.com/reverieg/HNU_RM_SHARK_A/blob/master/project.eww) | IAR workspace |
| [`applications/`](https://github.com/reverieg/HNU_RM_SHARK_A/tree/master/applications) | Application code folder; contents not described in the README |
| [`src/`](https://github.com/reverieg/HNU_RM_SHARK_A/tree/master/src) | Extra source folder; not mentioned in the README |
| [`board/`](https://github.com/reverieg/HNU_RM_SHARK_A/tree/master/board) | Board-level folder; contents not described in the README |
| [`libraries/`](https://github.com/reverieg/HNU_RM_SHARK_A/tree/master/libraries) | Libraries folder; contents not described in the README |
| [`rt-thread/`](https://github.com/reverieg/HNU_RM_SHARK_A/tree/master/rt-thread) | RT-Thread folder kept inside the repository |
| [`.config`](https://github.com/reverieg/HNU_RM_SHARK_A/blob/master/.config) | Saved configuration |
| [`rtconfig.h`](https://github.com/reverieg/HNU_RM_SHARK_A/blob/master/rtconfig.h) | RT-Thread configuration header |
| [`rtconfig.py`](https://github.com/reverieg/HNU_RM_SHARK_A/blob/master/rtconfig.py) | Python configuration file next to the `SConstruct` build script |
| [`CMakeLists.txt`](https://github.com/reverieg/HNU_RM_SHARK_A/blob/master/CMakeLists.txt) | CMake build file; its use is not explained |

## Good to know

- Only GPIO and UART6 are enabled by default. Other functions must be turned on through the ENV tool.
- Supported according to the README: SD card, CAN, GPIO and UART1/3/6/7/8. SPI (SPI5), I2C and PWM are not supported yet, and RTC is not supported.
- The README is inconsistent on storage: the SD card is marked supported, while the SDIO peripheral is marked not yet supported.
- The README strongly advises 24 V power through XT30, since some onboard parts such as CAN may otherwise be unpowered. Its support table also lists USB as a CAN power source.
- 64 KB of the 256 KB RAM is CCM RAM, which the README says is unused.
- The sample boot log shows RT-Thread 4.0.2, built Sep 1 2019. The version actually in `rt-thread/` was not checked.
- The README reads as a generic board guide. It does not explain what was added in `applications/` or `src/`, so open those folders to look for robot code.
- GCC is said to be supported, but no GCC build or flash steps are given. The README's link to a peripheral driver tutorial points outside this repository.
- No license is stated. The repository was created 2023-11-29 and last changed 2023-12-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
