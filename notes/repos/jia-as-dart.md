# dart_mcu: dart launcher firmware for the RoboMaster A board (STM32F427), team not stated

<!-- source: https://github.com/jiA-AS/dart -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Dart launcher firmware for the RoboMaster A board (STM32F427) with FreeRTOS, motor, air pump, launch speed and referee system drivers, and no ROS 2 dependency. -->

Embedded controller firmware for a RoboMaster dart launcher, with four states: boot, protect, remote and match. It is a port of the `dart_mcu` part of `dart-ros2-workspace` with the ROS 2 link removed. The README names no team and reports no tests or match use.

[Repository](https://github.com/jiA-AS/dart) · C · license: not stated · last change 2026-08-04

## What you need

- RoboMaster A board (STM32F427IIH6)
- Motors with drivers in the code: DM4310, GM6020, M2006, M3508
- Air pump, solenoid valve and PWM servo
- DBUS remote control receiver
- Referee system connection
- Micro switches and a launch speed sensor read by timer input capture
- Optional: SSD1306 OLED on SPI, WS2812 LED strip
- FreeRTOS (CMSIS-RTOS v2)
- arm-none-eabi-gcc, CMake 3.28 or newer, OpenOCD with an ST-Link

## Build and run

1. To use the OLED, first enable its SPI port and the DC, RST and CS pins in `dart_mcu.ioc`, then call `ssd1306_init()` in the `USER CODE BEGIN 2` section of `main.c`.
2. Create the build folder: `mkdir build && cd build`
3. Configure: `cmake .. -DCMAKE_BUILD_TYPE=Debug -DCMAKE_TOOLCHAIN_FILE=../arm-none-eabi.cmake`. That toolchain file is not in the top-level file list, so you may have to supply it.
4. Compile: `make -j$(nproc)`
5. Flash: `openocd -f stlink.cfg -c "program dart_mcu.elf verify reset exit"`. `stlink.cfg` is in the repository root, so adjust its path if you run this from `build`.
6. After power-on the firmware stays in Boot until all motors are online.
7. Select the state with the right switch on the remote: up = Protect (motors locked at zero), middle = Remote (manual testing), down = Match.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/jiA-AS/dart/blob/main/README.md) | Chinese overview: hardware, file list, states, build commands, origin of each file |
| `Core/Inc/state_machine.h` | State machine for Boot, Protect, Remote and Match, based on OpenFSM |
| `Core/Inc/dart_config.h` | Launch parameter macros |
| `Core/Inc/dart_protocol.h` | Structs for launcher parameters, launcher status and green light; the reserved onboard computer interface |
| `Core/Inc/dm_driver.h` | DM4310 driver in position-speed mode |
| `Core/Inc/motor_rm.h` | Driver for GM6020, M2006 and M3508 motors |
| `Core/Inc/velocity_meter.h` | Launch speed measurement by timer input capture |
| `Core/Inc/judge_receive.h` | Referee system protocol parser |
| `Core/Inc/air_pump.h` | Air pump and solenoid valve driver |
| `Core/Src/` | Source files with names matching the headers |
| [`dart_mcu.ioc`](https://github.com/jiA-AS/dart/blob/main/dart_mcu.ioc) | STM32CubeMX project with the pin and peripheral setup |
| [`Doc/`](https://github.com/jiA-AS/dart/tree/main/Doc) | Documentation folder; the README does not describe its contents |

## Good to know

- No onboard computer link works out of the box. micro-ROS was replaced by local structs in `dart_protocol.h`, and the ROS side is left for later.
- To reconnect ROS, the author suggests keeping the struct fields unchanged and writing a bridge node that converts structs to messages, so the control logic stays as it is.
- The README's CMake command uses `arm-none-eabi.cmake`, which is missing from the top-level file list. A `build.py` is present but not explained.
- The README gives no wiring diagram, CAN IDs, motor roles, tuning values or mechanical design. Look in `dart_mcu.ioc` and the source for these.
- No launch speed, accuracy or reliability results are given.
- The OLED page refreshes at about 2 Hz and shows the current state, which motors are online and two lines of scrolling log. Add log lines with `oled_log_push()`.
- Most drivers were carried over from the earlier ROS 2 workspace with cleaned-up names. The protocol header and the OLED driver are new.
- No license is stated, so reuse terms are unknown. Ask the author before copying code.
- Created and last changed on 2026-08-04, with 0 stars, so there is no sign of later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
