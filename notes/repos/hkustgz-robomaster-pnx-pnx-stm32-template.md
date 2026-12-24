# pnx_stm32_template: STM32H723 and F407 firmware template, PnX (HKUST Guangzhou)

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template -->
<!-- section: embedded/frameworks -->
<!-- about: CMake and ThreadX firmware template for STM32H723 (MC02) and DJI C-board, with IMU attitude, referee system parsing, UI and device drivers, and wiring set in one JSON file. -->

C/C++ firmware base from team PnX for two boards, `h723_mc02` and `f407_cboard`. It supplies drivers, IMU attitude, referee system parsing, operator UI, motor and remote support on ThreadX. It is not tied to one robot type, and the README describes no chassis, gimbal or shooter control.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template) · C · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: MIT · last change 2026-12-23

## What you need

- Board: MC02 with STM32H723 (`h723_mc02`) or DJI C-board with STM32F407 (`f407_cboard`)
- IMU: BMI088 (onboard); external BMI270 or Damiao DMIMU are also supported
- CMake 3.22 or newer
- Ninja
- ARM GNU Toolchain (`arm-none-eabi-gcc`, `arm-none-eabi-g++`) on `PATH`
- Optional: VS Code with the CMake Tools and C/C++ extensions
- Optional devices: referee system link, RFID reader, PS2 or other remote control

## Build and run

1. Get the repository including its submodules. `bsp`, `libs`, `devices` and `modules` are not in the main file list and a `.gitmodules` file exists, so they are probably submodules.
2. Install CMake, Ninja and the ARM GNU Toolchain, add them to `PATH`, then restart the editor.
3. Edit `configs/user_config.json` to match your wiring: serial ports, CAN, PS2, remote control choice, IMU and heater settings. Use resource names defined in the board's `config.hpp`; `none` means not connected.
4. From the repository root, configure with `cmake --preset h723_mc02`. For the C-board use `f407_cboard` here and in the build step.
5. Build with `cmake --build --preset h723_mc02`. Output goes to `build/h723_mc02/`.
6. To refresh only the generated header without building firmware, run `cmake -P configs/scripts/generate_config.cmake`.
7. In application code, start only what you need: `imu::start_bmi088(output)`, `imu::start_bmi270(output)` or `imu::start_dmimu(output, mutex)`, `referee::init(user_config::referee)`, and `rfid::init()`.
8. In VS Code, run `C/C++: Select a Configuration` and pick the board. Choose the same board in `CMake: Select Configure Preset`; the two settings are independent.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/README.md) | Folder roles, configuration fields, tool setup and build commands (Chinese) |
| [`configs/user_config.json`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/configs/user_config.json) | The one file for wiring and parameters: ports, IMU, heater, referee system, UI, PS2 |
| [`configs/scripts/generate_config.cmake`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/configs/scripts/generate_config.cmake) | Checks the JSON and generates the C++ configuration header |
| [`configs/include/user_config.hpp`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/configs/include/user_config.hpp) | Generated header; do not edit by hand |
| [`boards/README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/boards/README.md) | Documentation for the board layer |
| [`boards/cubemx/f407_cboard/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/tree/main/boards/cubemx/f407_cboard) | CubeMX project for the C-board, with HAL, CMSIS and ThreadX sources |
| `modules/README.md` | How to start the IMU, referee system and RFID services, with examples; linked from the README, not in the main file list |
| `devices/README.md` | LED, motor, remote control and referee UI use; linked from the README, not in the main file list |
| [`.gitmodules`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/.gitmodules) | Submodule sources; check it if `bsp`, `libs`, `devices` or `modules` are empty |
| [`CMakePresets.json`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/CMakePresets.json) | CMake presets at the repository root |
| [`.vscode/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/tree/main/.vscode) | Editor, task and debug launch settings |
| [`AGENTS.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_stm32_template/blob/main/AGENTS.md) | Top-level file not described in the README |

## Good to know

- Services start only when the application calls them. Device drivers create no background threads, while the IMU, referee system and RFID services run their own.
- Attitude comes from an error-state Kalman filter (ESKF). Sampling period, sensor bias and filter values are in the `ahrs` section of the JSON. Each IMU needs its own `imu::attitude::output` object.
- Referee system data can be read from a cache with `referee::read(sample<T>&)` or handled in typed callbacks. Callbacks run in the receive thread and must not block. The default stack of that thread is 2048 bytes.
- The application must provide the control mapping and the response to a lost remote signal. It must also manage ownership and locking of shared buses.
- RFID can block remote control input at the decoding layer, but the application must handle control targets it cached earlier. If RFID is never started, remote input is allowed.
- The UI port is set to USART1 only as an example, so change it to match your wiring. The IMU position offset in the JSON is not applied automatically. Builds detect JSON changes and regenerate the header.
- The README gives no flashing steps, wiring diagram, test results or list of supported motors. `.vscode/launch.json` exists, but its debug probe settings were not checked.
- This note is based on the README and a partial file list; source code was not read. The repository was created 2026-07-16, last changed 2026-12-23, and has 0 stars.
- The repository is under the MIT license. The bundled ST HAL, CMSIS and ThreadX code has separate license files, including `LICENSED-HARDWARE.txt` for ThreadX.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
