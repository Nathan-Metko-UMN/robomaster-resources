# hcyhappy/Robomaster: CMake firmware framework for DM-MC02 (H723) and Type C (F407) boards

<!-- source: https://github.com/hcyhappy/Robomaster -->
<!-- section: embedded/frameworks -->
<!-- about: ThreadX and CMake firmware framework for DM-MC02 (H723) and Type C (F407) boards with IMU attitude, referee, UI, motor, remote and RFID services. -->

C/C++ embedded framework for a campus contest, built on ThreadX. It provides IMU attitude, referee system parsing, client UI, motor, remote and RFID code for two STM32 boards. The README describes services that an application starts, not a finished robot program. Team not stated.

[Repository](https://github.com/hcyhappy/Robomaster) · C · license: MIT · last change 2026-11-18

## What you need

- Main controller: `h723_mc02` (DM-MC02, STM32H723) or `f407_cboard` (Type C, STM32F407)
- IMU: onboard BMI088, or a DMIMU module over CAN
- CMake 3.22 or newer
- Ninja
- ARM GNU Toolchain (`arm-none-eabi-gcc`, `arm-none-eabi-g++`) on `PATH`; no version given
- Optional: VS Code with the CMake Tools and C/C++ extensions
- Optional: PS2 or other supported remote, RFID reader

## Build and run

1. Clone with submodules, for example `git clone --recurse-submodules https://github.com/hcyhappy/Robomaster`. The README omits this step, but the repository has a `.gitmodules` file.
2. Install CMake, Ninja and the ARM GNU Toolchain, add them to `PATH`, then restart the editor.
3. Edit `configs/user_config.json` to match your wiring: AHRS device, serial ports, CAN, PS2 and remote. Use `none` for anything not connected.
4. Configure from the repository root: `cmake --preset h723_mc02` (or `f407_cboard`).
5. Build: `cmake --build --preset h723_mc02` (or `f407_cboard`). Output goes to `build/<preset name>/`.
6. In application code, start the IMU with `imu::start_bmi088()` or `imu::start_dmimu()` and subscribe to attitude at `imu::attitude::output`.
7. Start the referee service with `referee::init(user_config::referee)`, then read parsed data with `referee::read(sample<T>&)`. Call `rfid::init()` only if you use RFID.

## Where things are

| Path | What is there |
|---|---|
| `configs/user_config.json` | The one user configuration file: board resources, AHRS, DMIMU, heater, referee, UI, PS2 and remote settings |
| `configs/scripts/` | CMake scripts that validate the JSON, check for resource conflicts and generate the C++ header |
| `configs/include/user_config.hpp` | Generated header, committed to the repository; do not edit by hand |
| [`boards/`](https://github.com/hcyhappy/Robomaster/tree/main/boards) | CubeMX projects, board resource mapping and startup entry; handwritten code sits in wrappers |
| [`bsp`](https://github.com/hcyhappy/Robomaster/blob/main/bsp) | GPIO, SPI, CAN, UART and PWM access |
| [`libs`](https://github.com/hcyhappy/Robomaster/blob/main/libs) | Math, control, messaging and CRC code |
| [`devices`](https://github.com/hcyhappy/Robomaster/blob/main/devices) | LED, motor, remote and referee UI drivers; its README covers resource selection and usage |
| `modules/imu` | BMI088 and DMIMU services, attitude output, ESKF and BMI088 heater control; has its own README |
| `modules/referee` | Referee receive thread, protocol parser, typed cache and optional callbacks |
| `modules/rfid` | RFID reading, buzzer prompt and remote input lockout |
| [`CMakePresets.json`](https://github.com/hcyhappy/Robomaster/blob/main/CMakePresets.json) | Build presets for the two boards |

## Good to know

- The README gives no flashing or debugging instructions and names no supported robot type, tested hardware or measured results.
- The index notes say core code comes from HKUST(GZ) PnX submodules. `bsp`, `devices`, `libs` and `modules` are listed without a trailing slash, which fits submodules, so a plain clone may leave them empty.
- Services do not start on their own: the application must start each one. Device drivers create no background threads.
- Referee callbacks run in the receive thread and must not block. The receive thread stack defaults to 2048 bytes.
- Without `rfid::init()`, remote input is allowed. With RFID active, the lockout acts at remote decoding, so the application must still clear control targets it cached earlier.
- The UI port is set to USART1 only as an example; change it to match your wiring. `application.imu_offset` is stored, but the device service does not apply position compensation.
- The build regenerates the config header when the JSON changes. To refresh it without building, run `cmake -P configs/scripts/generate_config.cmake`.
- VS Code IntelliSense and the CMake preset are selected separately; keep both on the same board. The README advises disabling the clangd extension in this workspace.
- MIT license at the top level; check the license of each submodule separately. The repository is very new: created 2026-11-16, last changed 2026-11-18, 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
