# xym-ee/0000: RT-Thread firmware project for the RoboMaster A board (STM32F427)

<!-- source: https://github.com/xym-ee/0000 -->
<!-- section: embedded/drivers -->
<!-- about: RT-Thread project for the RoboMaster A board (STM32F427) from a small unmanned vehicle project, with Keil MDK5 and IAR project files; the vehicle code is undocumented. -->

Embedded code for a small unmanned ground vehicle project by GitHub user xym-ee, built on an RT-Thread board support package for the RoboMaster A board. The README is the board package's documentation and describes no vehicle, robot type or team, so how complete the vehicle code is remains unknown.

[Repository](https://github.com/xym-ee/0000) · C · license: not stated · last change 2023-06-25

## What you need

- RoboMaster A board (STM32F427IIH6, 180 MHz, 2048 KB flash, 256 KB RAM)
- 24 V DC supply through the XT30 connector (strongly recommended)
- USB or J-Link connection to a PC
- Keil MDK5 or IAR; GCC is also listed as supported
- RT-Thread (the sample boot log shows 4.0.2)
- RT-Thread ENV tool, for changing the configuration
- Serial terminal at 115200 baud, 8-1-N

## Build and run

1. Power the board from 24 V through the XT30 connector and connect it to the PC by USB or J-Link.
2. Open `project.uvprojx` in Keil MDK5, check the debug probe setting, then build and download.
3. Check that the green LED blinks.
4. Open the board's serial port at 115200-8-1-N and reset the board. The RT-Thread banner and the `msh >` prompt should appear.
5. To enable more peripherals, open the ENV tool in the project folder, run `menuconfig`, then save and exit.
6. Run `pkgs --update` to update the software packages.
7. Regenerate the project with `scons --target=mdk5` (`mdk4` and `iar` are the other listed targets).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xym-ee/0000/blob/main/README.md) | Board package guide in Chinese: peripheral support table, build and configuration steps |
| [`applications/`](https://github.com/xym-ee/0000/tree/main/applications) | By name, the application code; contents not listed |
| [`imu/`](https://github.com/xym-ee/0000/tree/main/imu) | By name, IMU code; not mentioned in the README |
| [`board/`](https://github.com/xym-ee/0000/tree/main/board) | By name, board-level configuration; contents not listed |
| [`libraries/`](https://github.com/xym-ee/0000/tree/main/libraries) | By name, supporting libraries; contents not listed |
| [`rt-thread/`](https://github.com/xym-ee/0000/tree/main/rt-thread) | By name, a copy of the RT-Thread source |
| [`project.uvprojx`](https://github.com/xym-ee/0000/blob/main/project.uvprojx) | Keil MDK5 project, the entry point the README uses |
| [`project.eww`](https://github.com/xym-ee/0000/blob/main/project.eww) | IAR workspace |
| [`rtconfig.h`](https://github.com/xym-ee/0000/blob/main/rtconfig.h) | RT-Thread configuration header |
| [`Kconfig`](https://github.com/xym-ee/0000/blob/main/Kconfig) | Option definitions for `menuconfig` |
| [`SConstruct`](https://github.com/xym-ee/0000/blob/main/SConstruct) | SCons build entry point |

## Good to know

- Supported per the README: GPIO, UART1/3/6/7/8, CAN and SD card. Not yet supported: SPI (SPI5), I2C and PWM. RTC is not supported.
- The README contradicts itself on storage: the SD card is listed as supported, but SDIO is listed as not yet supported.
- Only GPIO and UART6 are enabled by default, according to the README. Other peripherals must be turned on with `menuconfig`.
- Without 24 V on the XT30 connector, some onboard peripherals such as CAN may have no power. The support table also mentions USB power for CAN, but the README strongly recommends XT30.
- The 256 KB of RAM includes 64 KB of CCM RAM that the package leaves unused.
- The README leaves the debug probe name as a placeholder (`xxx`), so check the probe setting in the project before downloading.
- The README covers only the board package. It does not document the vehicle, its motors, wiring or control code, or the `imu/` folder, so the source must be read for those.
- GCC is listed as supported, but no GCC build or flash steps are given.
- No license is stated for the repository. The last change was on 2023-06-25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
