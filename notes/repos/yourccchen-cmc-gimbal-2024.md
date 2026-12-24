# cmc_gimbal_2024: hero gimbal firmware for the RoboMaster C board (2024, team not stated)

<!-- source: https://github.com/Yourccchen/cmc_gimbal_2024 -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: 2024 hero gimbal firmware for the RoboMaster C board with DM4310 yaw and pitch motors, M3508 friction wheels, and selectable PID, MATLAB PID or ADRC control. -->

STM32F407 firmware for the gimbal of a 2024 hero robot, published by GitHub user Yourccchen. It controls yaw, pitch, friction wheels and the feeder wheel, and talks to the remote control, the chassis and an onboard computer. The README covers wiring and controls but has no build guide and an empty vision protocol section.

[Repository](https://github.com/Yourccchen/cmc_gimbal_2024) · C · 2024 · license: not stated · last change 2024-07-02

## What you need

- RoboMaster C board (STM32F407IGHx) as main controller
- DM4310 motors for yaw and pitch
- 2 M3508 motors with gearboxes removed for the friction wheels
- M3508 motor for the feeder wheel
- M3508 chassis motors, listed in the hardware section
- CH100 IMU
- 2 scope motors on CAN2, IDs 0x206 and 0x207 (model not stated)
- Remote control receiver on USART3
- Chassis controller that uses the same CAN2 protocol

## Build and run

1. Wire CAN1: left friction wheel 0x201, right friction wheel 0x202, pitch motor send 0x02 and receive 0x03.
2. Wire CAN2: yaw motor send 0x01 and receive 0x00, feeder wheel 0x203, scope motors 0x206 and 0x207. Connect the chassis board to this same bus.
3. Connect the remote control receiver to USART3, the onboard computer to USB, and VOFA+ to UART1 for debugging.
4. Choose the control algorithm (ADRC, PID or MATLAB PID) by changing the `algorithm` entries in the initialization class in `gimbal.h`.
5. Set the motor PID values in `gimbal.h`, and the gimbal PID values for each feedback mode in `Gimbal_ParamChoose()`.
6. On the remote, left switch up turns the friction wheels on, middle turns them off, down selects keyboard and mouse. With the wheels on, push the left dial down to run the feeder.
7. Right switch up is spinning mode, middle makes the chassis follow the gimbal, down is auto-aim.
8. Keyboard: WASD move, left click fire, R auto-aim, F friction wheels, X spinning or follow, V reverse gimbal, G protect mode, B redraw UI, hold Shift to sprint on the supercapacitor, hold Ctrl for free mode.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Yourccchen/cmc_gimbal_2024/blob/master/README.md) | CAN IDs, serial ports, gimbal-to-chassis protocol, algorithm switching, remote and keyboard controls (Chinese) |
| [`User/`](https://github.com/Yourccchen/cmc_gimbal_2024/tree/master/User) | Probably the team's own code; its contents were not listed, so look here first for `gimbal.h` |
| [`PID_stm32/`](https://github.com/Yourccchen/cmc_gimbal_2024/tree/master/PID_stm32) | MATLAB-generated PID; `PIDC.h` defines the input struct `ExtU` and output struct `ExtY` |
| [`cmc_gimbal_2024.ioc`](https://github.com/Yourccchen/cmc_gimbal_2024/blob/master/cmc_gimbal_2024.ioc) | STM32CubeMX project with the pin and peripheral setup |
| [`CMakeLists.txt`](https://github.com/Yourccchen/cmc_gimbal_2024/blob/master/CMakeLists.txt) | CMake build file |
| [`Core/`](https://github.com/Yourccchen/cmc_gimbal_2024/tree/master/Core) | Not described in the README; by its name, the CubeMX-generated startup and peripheral code |
| [`USB_DEVICE/`](https://github.com/Yourccchen/cmc_gimbal_2024/tree/master/USB_DEVICE) | Not described in the README; by its name, the USB device code for the onboard computer link |
| [`STM32F407IGHX_FLASH.ld`](https://github.com/Yourccchen/cmc_gimbal_2024/blob/master/STM32F407IGHX_FLASH.ld) | Linker script for running from flash |

## Good to know

- No build or flash steps, toolchain version or debugger are given. The files show a CMake project with a CubeMX `.ioc` and a CLion-style `.idea/` folder.
- The section on the USB protocol to the onboard computer is only a heading. The message format has to be read from the code before connecting your own auto-aim.
- CAN2 frames between gimbal and chassis: 0x401 has x, y, z speed in percent, chassis mode and auto-aim flag; 0x402 has yaw, pitch, servo, friction wheel, feeder and redraw status.
- Frames 0x405 and 0x407 carry shooting data: cooling rate, heat limit, maximum muzzle speed, team color, a small-or-big flag and firing frequency. The README does not say which board sends each frame.
- PID units: speed loops use real motor speed in rpm and position loops use degrees. Set targets directly in those units.
- The MATLAB PID adds a low-pass filter on the derivative and clamping anti-windup. The author finds it easier to tune than the plain PID. Set the `ExtU` inputs, call `PID_step(1)`, then read `Current` from `ExtY`.
- README warning: do not use spinning or chassis-follow mode while yaw feedback comes from the motor's mechanical angle.
- Remote switch values from top to bottom are 1, 3, 2, not 1, 2, 3. Several controls (Q, E, right mouse button) are marked unused, and Z and C are blank.
- No license is stated and no test results are given. The repository was created and last changed on 2024-07-02, so expect no maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
