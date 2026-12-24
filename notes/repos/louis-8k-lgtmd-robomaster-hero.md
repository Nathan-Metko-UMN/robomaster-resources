# Robomaster_hero: STM32H723 swerve chassis firmware for a hero robot (team not stated)

<!-- source: https://github.com/louis-8k-lgtmd/Robomaster_hero -->
<!-- section: embedded/chassis-control -->
<!-- about: ThreadX and CMake firmware for STM32H723 and F407 boards, with a hero swerve chassis app for the H723 whose motor feedback, PID and driving are untested. -->

CMake and ThreadX embedded framework for the h723_mc02 and f407_cboard boards. The H723 application reads a DR16 receiver and drives a swerve chassis of GM6020 and M3508 motors for a hero. IMU, referee and UI modules are included. Motor feedback, PID and driving are logged as untested.

[Repository](https://github.com/louis-8k-lgtmd/Robomaster_hero) · C · license: MIT · last change 2026-11-17

## What you need

- Main controller: H723 MC02 (STM32H723) or F407 C Board
- Motors for the H723 app: GM6020 and M3508
- DR16 remote receiver
- IMU choice in the config: onboard BMI088, DMIMU or `none`
- CMake 3.22 or newer
- Ninja
- ARM GNU Toolchain (`arm-none-eabi-gcc`, `arm-none-eabi-g++`) on `PATH`
- Optional: VS Code with the CMake Tools and C/C++ extensions

## Build and run

1. Clone the repository. It has a `.gitmodules` file that the README does not explain, so check whether any submodules need fetching.
2. Install CMake, Ninja and the ARM GNU Toolchain, add their executable folders to `PATH`, then restart the editor.
3. Set the AHRS device, serial, CAN and remote choices for your board in `configs/user_config.json`. The UI example uses USART1; change it to match your wiring.
4. Set wiring, calibration, PID, speed limits and scheduling for the H723 app in `app/config.hpp`.
5. From the repository root, configure with `cmake --preset h723_mc02`. For the C Board, use `f407_cboard` here and in the build command.
6. Build with `cmake --build --preset h723_mc02`. Output goes to `build/h723_mc02/`.
7. Follow the bring-up steps and live-watch variables in `app/LOG.md` before driving.

## Where things are

| Path | What is there |
|---|---|
| [`app/`](https://github.com/louis-8k-lgtmd/Robomaster_hero/tree/main/app) | H723 application: `app.cpp` entry, `remote.cpp` DR16 mapping, `chassis.cpp` chassis control |
| `app/config.hpp` | Wiring, calibration, PID, speed limits and scheduling parameters |
| `app/LOG.md` | Bring-up steps and variables to watch on the running robot |
| `configs/user_config.json` | Board resources, AHRS, DMIMU, heater, referee, UI and remote settings |
| `configs/scripts/` | CMake scripts that validate the JSON and generate the C++ header |
| [`boards/`](https://github.com/louis-8k-lgtmd/Robomaster_hero/tree/main/boards) | CubeMX projects, board resource mapping, startup wrappers |
| [`bsp/`](https://github.com/louis-8k-lgtmd/Robomaster_hero/tree/main/bsp) | GPIO, SPI, CAN, UART and PWM drivers |
| `devices/README.md` | Use of LED, motor, remote and referee UI drivers |
| `modules/README.md` | Module integration, with referee cache and callback examples |
| `modules/imu/README.md` | IMU setup, ESKF attitude output and shared CAN startup order |
| [`libs/`](https://github.com/louis-8k-lgtmd/Robomaster_hero/tree/main/libs) | Math, control, messaging and CRC code |
| [`CMakePresets.json`](https://github.com/louis-8k-lgtmd/Robomaster_hero/blob/main/CMakePresets.json) | Build presets for the two boards |

## Good to know

- The project log marks motor feedback, PID and driving as untested. Treat the chassis code as unproven on a robot.
- The application covers only the H723 swerve chassis. No gimbal or shooter control is described, so it is not complete hero firmware.
- The README gives no flashing command, debugger choice or prebuilt firmware instructions.
- The root `h723_mc02/` folder is old and not built. Edit pins and peripherals in the `.ioc` under `boards/cubemx/h723_mc02/`.
- One control thread runs remote input, motor feedback, input mapping, then chassis solving and output. UART and CAN interrupts only queue data.
- Linking a module does not start it. The application must call functions such as `imu::start_bmi088()` or `referee::init(user_config::referee)` after hardware and ThreadX are initialized.
- Referee callbacks run in the receive thread and must not block. That thread has a default stack of 2048 bytes.
- Do not edit `configs/include/user_config.hpp`: it is regenerated from the JSON. Do not copy `build/` between computers, because the CMake cache holds local paths.
- MIT license. The README is in Chinese and names no team or season. The repository was created and last changed on 2026-11-17.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
