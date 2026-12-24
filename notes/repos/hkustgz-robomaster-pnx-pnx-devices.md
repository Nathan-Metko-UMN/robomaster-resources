# pnx_devices: STM32 C++ device drivers for motors, remotes and referee UI, PnX, HKUST(GZ)

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices -->
<!-- section: embedded/drivers -->
<!-- about: C++ drivers from PnX, HKUST(GZ), for STM32H723/F407: DJI, DM and LK motors, DR16/VT03/PS2 remotes, referee UI, LED, RFID and buzzer; needs the team's separate BSP. -->

C++ device layer from team PnX (HKUST Guangzhou) for STM32H723 and STM32F407 boards: DJI, DM and LK motors, DR16/VT03/PS2 remotes, referee system UI, LED, RFID and buzzer. It is a library, not robot firmware, and relies on the team's BSP and config folders, which are not in this repository.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices) · C++ · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: MIT · last change 2026-12-20

## What you need

- Board with STM32H723 (WS2812 LED) or STM32F407 (three GPIO LEDs)
- CMake, STM32 HAL and a CubeMX-initialized project
- The team's BSP (`bsp::usart` etc.) and `configs/` folder, expected beside this one
- ThreadX, according to the index entry; the README only mentions threads
- DJI motors: M3508, M2006, GM6020
- DM motors: DM4310, DM8009P
- LK motors: LK8016, LK9025
- Remotes: DR16, VT03 or PS2 gamepad
- Optional: RFID reader on a serial port, PWM buzzer

## Build and run

1. Place this folder in a project that also has the team's `bsp/` and `configs/` folders, then link it: `target_link_libraries(my_app PRIVATE devices)`.
2. Set UARTs, PS2 SPI and chip select, and timeouts in `configs/user_config.json`. Do not edit the generated `user_config.hpp`. New pins must first be set in CubeMX and exported in the board's `config.hpp`.
3. CMake regenerates the header when the JSON changes. To regenerate it without building firmware, run `cmake -P configs/scripts/generate_config.cmake`.
4. Finish HAL/CubeMX initialization, then initialize the devices from a thread. Serialize all access to one device or a shared bus.
5. Motors: write a CAN send callback, create the brand's manager, call `set_period()` in seconds, then `register_motor()`. For a DJI M3508 the README example uses bus 0 and feedback ID `0x201`.
6. Each control cycle, set `motor_mode` and `cmd`, then call `update()` and `transmit(now_us)`. Pass each complete CAN feedback frame (8 bytes or more) to `receive(bus, feedback_id, data)`.
7. DR16/VT03: set up the UART, start reception with `bsp::usart::start_rx_to_idle()`, assemble full frames, then call `decode()`. Defaults: DR16 on UART5 (H723) or USART3 (F407); VT03 on UART7 or USART6.
8. Referee UI (default USART1): initialize the UART and `ui::canvas`, set the sender and receiver IDs, create objects, then call `update()` periodically. Each call sends at most one frame.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/blob/main/README.md) | Usage guide in Chinese with C++ examples for LED, motors, remotes and UI |
| [`CMakeLists.txt`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/blob/main/CMakeLists.txt) | Build file; applications link the `devices` target |
| [`motor/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/tree/main/motor) | DJI, DM and LK motor drivers and their managers |
| [`remoter/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/tree/main/remoter) | DR16, VT03 and PS2 decoding |
| [`ui/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/tree/main/ui) | Referee system UI canvas and drawing objects |
| [`led/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/tree/main/led) | One LED interface for WS2812 (H723) and GPIO LEDs (F407) |
| [`rfid/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/tree/main/rfid) | Read-only A3 data block request and byte stream decoder |
| [`buzzer/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/tree/main/buzzer) | PWM beep sequences driven by the caller |
| [`LICENSE`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/pnx_devices/blob/main/LICENSE) | MIT license text |

## Good to know

- Not standalone: the README points to `../bsp` and `../configs`, which are outside this repository. It gives no toolchain version, flashing steps or complete example project.
- The library creates no tasks. The application handles initialization order, call timing, send and receive scheduling, remote signal loss and error handling.
- Safety: motor offline and stall states are diagnostic only and never stop a motor. The application must cut the output itself.
- Stall detection is off by default and has no shared default threshold: DM/LK use Nm, DJI uses raw current codes. It gives false alarms on axes that hold against gravity, such as gimbal pitch or an arm.
- M3508 reduction ratio defaults to 3591/187; 268/17 (`xroll_gearbox`) and direct drive are also available. DJI torque feedback stays 0 unless a motor torque constant is supplied. PID gains must be set by the user.
- Logical CAN buses are numbered 0 to 2 and must be mapped to real CAN peripherals in the send callback. The DM `firmware_mode` argument must match the mode set in the motor.
- DR16 frames are 18 bytes at 100000 baud 8E1; VT03 frames are 21 bytes at 115200 baud 8N1. One idle callback may hold a partial frame or several frames.
- PS2 is not configured on F407 by default: SPI2, chip select, board mapping and interrupts must be added. The tested gamepad setup ran at about 82 kHz (PCLK1 21 MHz, divider 256), SPI mode 3, LSB first.
- `remotes::set_enabled(false)` makes DR16, VT03 and PS2 decoding output neutral values. It does not stop reception or clear copies the application has already saved.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
