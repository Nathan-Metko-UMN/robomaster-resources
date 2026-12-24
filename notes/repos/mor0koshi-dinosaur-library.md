# dinosaur_library: STM32 HAL C library for M3508/M2006 motors, SBUS, encoders and CAN

<!-- source: https://github.com/mor0koshi/dinosaur_library -->
<!-- section: embedded/drivers -->
<!-- about: C library for STM32 F4/F7 CubeMX projects that runs M3508/M2006 motors by speed or angle and handles SBUS, encoders and CAN; not yet tested on hardware. -->

C library for STM32CubeMX projects that wraps SBUS remote input, quadrature encoders, CAN messaging and M3508/M2006 speed or angle control behind one init and one update call per part. It is a general parts library, not robot firmware. Builds were checked on two chips; hardware tests are still to come.

[Repository](https://github.com/mor0koshi/dinosaur_library) · C · license: not stated · last change 2026-12-23

## What you need

- STM32 F4 or F7 board; builds checked on F446RE and F767ZI
- STM32CubeMX project with the CMake toolchain and HAL
- VS Code with CMake; Git optional
- M3508 with C620 ESC, or M2006 with C610 ESC, ESC IDs 1 to 8
- CAN transceiver, 1 Mbps bus, 120 ohm termination at both ends
- SBUS receiver; F446RE also needs an external signal inverter circuit
- Quadrature encoder on a timer in Encoder Mode (only for the encoder part)

## Build and run

1. Clone next to your own project, in a path with only plain ASCII characters and no spaces: `git clone https://github.com/mor0koshi/dinosaur_library.git`. If you use the ZIP, rename the folder to `dinosaur_library`.
2. In CubeMX choose the CMake toolchain, turn on separate .c/.h files per peripheral (recommended), and generate code.
3. For CAN: set 1 Mbps, enable the RX0 and TX interrupts, use Normal mode for motors, and remove any `HAL_CAN_ConfigFilter` call of your own.
4. For SBUS: UART at 100000 baud, 9 bits, even parity, 2 stop bits, RX DMA in Normal mode (Circular makes `sbus_init` fail), UART interrupt on, RX inversion on for F767ZI.
5. From your project folder run `..\dinosaur_library\tools\stm32_init.bat` on Windows or `bash ../dinosaur_library/tools/stm32_init.sh` on Linux. It creates `loop.c` and `loop.h` and edits `main.c` and `CMakeLists.txt`.
6. In VS Code run `CMake: Delete Cache and Reconfigure`, then build.
7. In `setup()` call `can_init`, `robomas_init`, then `robomas_add(&rm, ROBOMAS_M3508, 1)`. In `loop()` call `robomas_set_rpm` or `robomas_set_angle`, and always `robomas_update(&rm)`.
8. For the first spin, lift the wheels off the floor, lower the limit with `robomas_set_current_limit`, and command about 10 rpm.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/mor0koshi/dinosaur_library/blob/main/README.md) | Japanese manual: setup, CubeMX settings, examples and common mistakes for each part, plus a function list |
| [`include/`](https://github.com/mor0koshi/dinosaur_library/tree/main/include) | Public headers; `dinosaur_library.h` is the one to include |
| [`src/`](https://github.com/mor0koshi/dinosaur_library/tree/main/src) | Library source code |
| [`examples/`](https://github.com/mor0koshi/dinosaur_library/tree/main/examples) | Usage examples |
| [`tools/`](https://github.com/mor0koshi/dinosaur_library/tree/main/tools) | `stm32_init.bat` and `stm32_init.sh`, which add the library to a CubeMX project |
| [`CMakeLists.txt`](https://github.com/mor0koshi/dinosaur_library/blob/main/CMakeLists.txt) | Library build file, pulled in with `add_subdirectory` |
| [`docs/`](https://github.com/mor0koshi/dinosaur_library/tree/main/docs) | Documentation folder; contents not seen for this note |
| [`test/`](https://github.com/mor0koshi/dinosaur_library/tree/main/test) | Test folder; contents not seen for this note |

## Good to know

- No license is stated on the repository, so ask the author before reusing the code. The README is in Japanese, not Chinese, and explains basic C terms for beginners.
- The README says only builds were checked on F446RE and F767ZI, and tests on real hardware are still to come.
- Motor commands and readings refer to the output shaft. The library applies the gear ratio itself: about 19.2 for M3508 and 36 for M2006.
- `robomas_update` calculates and sends once per 1 ms however often it is called. Do not use `HAL_Delay` in `loop()` with motors, because control stops during it. While SBUS is lost, call only `robomas_stop_all`; a later `robomas_set_rpm` cancels the stop.
- The README advises at most 4 motors per CAN bus: about 65% bus load with 4 and about 91% with 5. Put more motors on CAN2.
- A motor stops if its ESC is silent for 100 ms. If the rotor turns more than half a turn while feedback is lost, the angle can be wrong; re-zero with `robomas_reset_angle`.
- `sbus_ok` turns false after 200 ms without data or on a receiver failsafe, and sticks and switches then read 0. Update stored switch states only while it is true, or a one-shot action can fire twice.
- `robomas_set_accel_limit` (output rpm/s, off by default) affects speed control only. `robomas_set_current_limit` applies to all modes: 0 to 16384 for M3508 (about 20 A), 0 to 10000 for M2006 (about 10 A).
- The README text available for this note was cut in the motor section, so gain tuning, error handling and the function list were not reviewed. GM6020 does not appear in the text seen.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
