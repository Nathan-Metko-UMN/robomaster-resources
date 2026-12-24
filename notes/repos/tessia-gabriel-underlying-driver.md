# underlying_driver: C++ CAN, PID and motor driver layer for the Type C board (2024)

<!-- source: https://github.com/Tessia-Gabriel/underlying_driver -->
<!-- section: embedded/drivers -->
<!-- about: C++ CAN, PID and motor driver layer for the Type C board on FreeRTOS, with one shared base class for DJI, DAMIAO, LK and Haitai motors. -->

A C++ rewrite of Liao Jincheng's earlier embedded base code for the RoboMaster Type C board. It covers CAN, PID and drivers for DJI, DAMIAO, LK and Haitai motors. It is a driver base with a blinking LED and a motor test task, not a full robot program. The author says it still has shortcomings.

[Repository](https://github.com/Tessia-Gabriel/underlying_driver) · C · 2024 · license: not stated · last change 2024-09-22 · **[Code tour](../code-tours/tessia-gabriel-underlying-driver.md)**

## What you need

- RoboMaster Type C board (STM32F407IGHx)
- DJI, DAMIAO, LK or Haitai motors (exact models not stated)
- FreeRTOS
- STM32CubeMX project file `underlying_driver.ioc` (version not stated)
- CMake; the file list also has STM32CubeIDE-style project files

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Tessia-Gabriel/underlying_driver/blob/master/README.md) | Short Chinese overview: folder layout and the reasoning behind the motor class design |
| [`User_Driver/`](https://github.com/Tessia-Gabriel/underlying_driver/tree/master/User_Driver) | Motor drivers and PID; the README says the background (implicit) tasks are also here |
| [`BSP/`](https://github.com/Tessia-Gabriel/underlying_driver/tree/master/BSP) | Hardware layer: CAN receive and transmit configuration |
| [`Task/`](https://github.com/Tessia-Gabriel/underlying_driver/tree/master/Task) | FreeRTOS tasks: LED blink and motor test, the place to look for example use |
| [`underlying_driver.ioc`](https://github.com/Tessia-Gabriel/underlying_driver/blob/master/underlying_driver.ioc) | CubeMX configuration for pins and peripherals |
| [`CMakeLists.txt`](https://github.com/Tessia-Gabriel/underlying_driver/blob/master/CMakeLists.txt) | CMake build file |
| [`st_nucleo_f4.cfg`](https://github.com/Tessia-Gabriel/underlying_driver/blob/master/st_nucleo_f4.cfg) | Board configuration file, by its name for OpenOCD; check it against your debug probe |
| [`STM32F407IGHX_FLASH.ld`](https://github.com/Tessia-Gabriel/underlying_driver/blob/master/STM32F407IGHX_FLASH.ld) | Linker script for running from flash; a RAM version is next to it |

## Good to know

- Every motor type is a subclass of `motor_dev` and overrides its virtual functions, so calls such as `motor_set_speed()` and `motor_set_rounds()` have the same name for all motors.
- Motor direction is handled once in the parent class. User code calls the parent function, which applies the direction and then calls the subclass's virtual function. A new motor driver only has to handle forward rotation.
- The class design replaces function pointers used in the earlier code by Liao Jincheng, which the author found hard to read.
- The README gives no build or flash steps, no toolchain versions, and no CAN ID or PID setup guide. Expect to work these out from the source.
- For the IO pin setup, the README only points to the Type C board user manual on the RoboMaster website.
- The README names DJI, DAMIAO and LK motors. Haitai support appears only in the GitHub description, so check the source before relying on it.
- No test results, control loop rates or list of tested motor models are given.
- Serial servo support is listed as a possible later addition, not as a present feature.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The last change was on 2024-09-22.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
