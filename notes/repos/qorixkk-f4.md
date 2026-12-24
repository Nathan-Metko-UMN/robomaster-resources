# f4: C++20 robot control framework for the DJI C board, set up for a one-board infantry

<!-- source: https://github.com/qorixkk/f4 -->
<!-- section: embedded/frameworks -->
<!-- about: C++20 rewrite of Hunan University's basic_framework for the DJI C board, set up for a one-board infantry, with 20 algorithm modules and no heap use. -->

Embedded control framework for STM32F407 (DJI C board), rewritten in C++20 from Hunan University's basic_framework. It covers chassis, gimbal, shooter and operator commands. The default setup is a standard infantry on one board. Balancing and swerve chassis are listed as unfinished. Team not stated.

[Repository](https://github.com/qorixkk/f4) · C · license: MIT · last change 2026-12-06

## What you need

- DJI C board (STM32F407IGH6)
- Motors: DJI M3508 wheels and M2006 feeder wheel in the default setup; drivers also for DM, HT, LK, servos and ZDT CAN steppers
- DT7/DR16 remote control
- Debug probe: DAPLink, ST-Link or J-Link
- CMake 3.16 or newer (3.22 or newer advised)
- Ninja, any recent version
- arm-none-eabi-gcc / g++ 10.3 or newer advised, for C++20
- OpenOCD and arm-none-eabi-gdb for flashing and debugging
- Optional: VS Code with the CMake Tools extension

## Build and run

1. Install CMake, Ninja, the Arm GNU Toolchain and OpenOCD, and put them on PATH. The project does not use mingw32-make or Msys2.
2. Edit `application/robot_def.hpp`: board macro (`ONE_BOARD`, `CHASSIS_BOARD` or `GIMBAL_BOARD`), vision link (`VISION_USE_VCP` or `VISION_USE_UART`), encoder zero points and chassis dimensions.
3. Configure: `cmake -S . -B build -G Ninja`. Run this again after adding a new source subfolder.
4. Build: `cmake --build build`. This also writes `.hex` and `.bin` files and prints memory use.
5. Flash with a DAPLink: `openocd -f openocd_dap.cfg -c "program build/basic_framework.elf verify reset exit"`.
6. Or press F5 in VS Code: the `DAPlink (cppdbg)` launch entry starts OpenOCD, flashes and stops at `main`. If tools are not on PATH, set `serverpath` and `gdbPath` in `launch.json`.
7. To test one module alone, comment out `RobotInit()` in `Src/main.c`, call `bsp::init()` and the module's `init(config)`, then build and flash.

## Where things are

| Path | What is there |
|---|---|
| `application/robot_def.hpp` | Main configuration: board macros, dimensions, encoder zero points, control modes, message structs |
| `application/robot_task.hpp` | Creates the five FreeRTOS tasks |
| [`application/`](https://github.com/qorixkk/f4/tree/main/application) | Robot code: chassis, gimbal, shoot and cmd folders, plus robot.cpp, which assembles them |
| [`algorithm/`](https://github.com/qorixkk/f4/tree/main/algorithm) | 20 modules, including PID, ADRC, SMC, LQR, MPC, Kalman filters and VQF, each with a study document |
| `modules/motor/` | Common motor base class and drivers for DJI, DM, HT, LK, servo and stepper motors, plus power control |
| `modules/message_center/` | Typed publish/subscribe template mod::Topic |
| [`modules/`](https://github.com/qorixkk/f4/tree/main/modules) | Also IMU, referee system, remote, supercapacitor, board-to-board CAN, buzzer and offline-detection modules |
| [`bsp/`](https://github.com/qorixkk/f4/tree/main/bsp) | C++ wrappers for CAN, USART, SPI, I2C, GPIO, PWM, ADC, USB, flash, timing and logging |
| [`.Doc/`](https://github.com/qorixkk/f4/tree/main/.Doc) | Nine guides: tool setup, architecture, PID tuning, debugging, rules, to-do list and version history |
| [`basic_framework.ioc`](https://github.com/qorixkk/f4/blob/main/basic_framework.ioc) | CubeMX project for pins and peripherals |
| [`CMakeLists.txt`](https://github.com/qorixkk/f4/blob/main/CMakeLists.txt) | Mixed C11 and C++20 build script that collects sources automatically |
| [`openocd_dap.cfg`](https://github.com/qorixkk/f4/blob/main/openocd_dap.cfg) | OpenOCD configuration for DAPLink; openocd_jlink.cfg is the J-Link version |

## Good to know

- For another robot, update `kYawChassisAlignEcd` (2711), `kPitchHorizonEcd` (3412), wheelbase 350 mm, track width 300 mm, wheel radius 60 mm and reduction ratios (wheel 19, feeder wheel 36). Wrong values break attitude and chassis kinematics.
- The README's module table lists mecanum, omni and balancing chassis control, but its plans say the balancing and swerve applications still need work. Treat both as incomplete.
- Attitude and motor control tasks run at 1 kHz, the robot application at 200 Hz and offline detection at 100 Hz. VQF is the default attitude filter; a quaternion EKF is also included.
- No heap use: `malloc` and `new` are banned at run time, and devices are static objects or come from fixed pools. The C++ build disables exceptions and RTTI.
- The chassis, gimbal, shooter and command applications may not include each other or share globals. They exchange data only through `mod::Topic`, which keeps the latest value.
- Changes from the original framework include a non-blocking CAN send queue, referee protocol v2.0.0, ZDT stepper support, a new PID class and CMake with Ninja instead of Makefiles.
- All motor drivers and IMU heating use the new PID class. ADRC, SMC, LQR, MPC and the other controllers are optional, and many are ported from MermaidFAR/H7_BSP.
- The README gives no test results, robot photos or competition record, and names no team or season. A ROS driver for an onboard computer is only planned.
- MIT license. The README and the comments in the algorithm modules are in Chinese. The root folder also holds an unrelated-looking course report on a soy milk maker controller.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
