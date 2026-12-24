# Robomaster-for-VS-Code-Studying: STM32F407 example projects for the RoboMaster Type C board

<!-- source: https://github.com/RUOLINGDADA/Robomaster-for-VS-Code-Studying -->
<!-- section: embedded/tutorials -->
<!-- about: Separate STM32F407 HAL example projects for the RoboMaster Type C board, built with CMake in VS Code, covering GPIO, PWM, CAN, DBUS remote, BMI088, IST8310, flash and OLED. -->

A set of separate learning projects in C for the RoboMaster Type C development board (STM32F407), each covering one peripheral, sensor or protocol. Built with VS Code, CMake and STM32CubeMX by GitHub user RUOLINGDADA; no team is named. It is not a complete robot program.

[Repository](https://github.com/RUOLINGDADA/Robomaster-for-VS-Code-Studying) · C · license: not stated · last change 2026-10-23

## What you need

- RoboMaster Type C development board (STM32F407)
- VS Code; suggested extensions are CMake Tools, clangd or C/C++, and Cortex-Debug
- STM32CubeMX, to open and edit the .ioc files
- CMake 3.22 or newer
- Ninja
- Arm GNU Toolchain (arm-none-eabi-gcc)
- STM32CubeProgrammer for flashing
- Debug probe: ST-Link, J-Link or CMSIS-DAP (DAPLink)
- OpenOCD, optional, for command line flashing and DAPLink debugging

## Build and run

1. Check the tools: `cmake --version`, `ninja --version`, `arm-none-eabi-gcc --version`.
2. Enter one example folder, for instance `cd LED`. Do not build from the repository root.
3. Configure with `cmake --preset Debug` (or `cmake --preset Release`).
4. Build with `cmake --build --preset Debug`. Output goes to `build/Debug/` as `.elf` and `.map`; some modules also produce `.hex`.
5. Find the firmware name with `Get-ChildItem build\Debug\*.elf`; it follows the project name in that module's `CMakeLists.txt`.
6. Flash the `.elf` or `.hex` with STM32CubeProgrammer, the method the README recommends.
7. Or flash with OpenOCD: `openocd -f interface/cmsis-dap.cfg -f target/stm32f4x.cfg -c "program build/Debug/led.elf verify reset exit"`
8. To debug, open the module folder itself in VS Code, correct the tool paths in `.vscode/launch.json` if the module has one, then use Run and Debug.

## Where things are

| Path | What is there |
|---|---|
| [`LED/`](https://github.com/RUOLINGDADA/Robomaster-for-VS-Code-Studying/tree/main/LED) | Smallest project: GPIO output and delay. Use it first to prove the toolchain and flashing work. |
| botton/ and key/ | Button input with GPIO and external interrupts, then a struct-based key abstraction with state handling. The folder name botton is a typo for button. |
| buzzer/, servo/, tim_light/, aRGB_LED/ | Timer and PWM examples: buzzer tone, 50 Hz servo pulses, light effects, multi-channel RGB. |
| [`usart/`](https://github.com/RUOLINGDADA/Robomaster-for-VS-Code-Studying/tree/main/usart) | Basic serial communication and debug output. |
| hardware_dbm_uart_dma_dbus/ and ping-pong_uart_dma_dbus/ | Two projects for the DBUS remote receiver over UART with DMA; the names suggest hardware double-buffer and ping-pong buffer versions. |
| can/, can_example/, can_examp1e/ | Basic CAN wrapper, then communication with common RoboMaster CAN devices. can_examp1e is not explained in the README. |
| spi_bmi088/ and ist8310/ | BMI088 accelerometer and gyroscope over SPI; IST8310 magnetometer over I2C. |
| adc/, flash/, oled/ | Analog sampling, SPI flash erase/write/read, and an I2C OLED display driver. |
| FreeRTOS/, imu_temperature_control_task/, yuntai/ | Not described in the README. By name: an RTOS example, IMU temperature control, and gimbal (yuntai) code. |
| Reference documents folder (Chinese name) | Type C board manual, schematic and component location drawing, STM32F4 reference manual, CAN material, motor and ESC documents, BMI088 and IST8310 material. |
| Notes folder (Chinese name) | Study notes on the path from source code to running firmware, and on C strings and string literals. |

## Good to know

- Each folder is an independent STM32 project with its own CubeMX file, HAL drivers, startup file and linker script. A fix in one is not carried over to the others.
- The README is behind the file list. It uses `uart_dma_dbus`, which is not at the top level; the two folders there are `hardware_dbm_uart_dma_dbus` and `ping-pong_uart_dma_dbus`.
- FreeRTOS, imu_temperature_control_task, yuntai and can_examp1e are missing from the README, so their purpose and state must be checked in the code.
- Suggested study order: LED, buttons, PWM examples, USART and DBUS, then ADC, flash and OLED, then the sensors, and CAN last.
- Debug setups differ by module: LED is said to have only a J-Link configuration, and some modules may have none. The sample OpenOCD path is a `D:/` Windows path that must be changed.
- Before regenerating code in STM32CubeMX, keep your own code inside the `USER CODE BEGIN` / `USER CODE END` blocks or in separate files.
- The README gives no pin tables, wiring steps, motor models or test results. Pin settings have to be read from each `.ioc` file and the board schematic.
- The root has no license file, so reuse terms for the author's code are not stated. The README says ST HAL, CMSIS and vendor material follow their own licenses.
- Commands are written for Windows PowerShell. The repository was created 2026-04-12 and last changed 2026-10-23.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
