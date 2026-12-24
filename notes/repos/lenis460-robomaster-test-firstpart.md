# robomaster-test_firstpart: GM6020 sine tracking on the RoboMaster C board (recruit test)

<!-- source: https://github.com/Lenis460/robomaster-test_firstpart -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Recruit test firmware for the RoboMaster C board that makes a GM6020 follow sine speed and position targets at 1 kHz, using cascaded PID with speed feedforward. -->

Firmware that makes one GM6020 motor follow a sine speed curve or a sine position curve at a 1 kHz control rate. It is a submission for part one of an embedded control recruit test, not code for a complete robot. Both modes are shown with plots and videos.

[Repository](https://github.com/Lenis460/robomaster-test_firstpart) · C · license: not stated · last change 2026-10-16

## What you need

- RoboMaster C board (STM32F407IGH6)
- GM6020 motor set to ID 1 (feedback frame 0x205, control frame 0x1FF)
- 120 ohm termination resistor between CANH and CANL on CAN1
- 24 V battery through an adapter board to the C board XT30 input
- DAPLink probe on the SWD port (SWDIO, SWCLK, GND, 3V3)
- arm-none-eabi-gcc (Arm GNU 13.2)
- CMake 3.22 or newer, and Ninja
- Ozone for flashing, live tuning and plots, or CubeProgrammer for flashing only

## Build and run

1. Set the motor DIP switch to ID 1. Connect its CAN cable to the 2-pin CAN1 port with the 120 ohm resistor, and its power cable to the C board XT30 output.
2. Choose the mode with the `CONTROL_MODE` macro at the top of `C_board_src/ControlTask.cpp`: `MODE_SPEED` or `MODE_POSITION`. Rebuild after each change.
3. Configure: `cmake -S . -B build/Debug -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake -DCMAKE_BUILD_TYPE=Debug`
4. Build: `cmake --build build/Debug`
5. Flash `build/Debug/C_project.elf` with Ozone or CubeProgrammer.
6. To tune, edit `dbg_kp`, `dbg_ki`, `dbg_kff` and `dbg_akp` in the Ozone Watch window; changes apply at once. Plot `dbg_ref` against `dbg_fdb` with Data Sampling at 1 kHz.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Lenis460/robomaster-test_firstpart/blob/main/README.md) | Wiring, build commands, control diagram, gains and protection logic (Chinese) |
| [`C_board_src/`](https://github.com/Lenis460/robomaster-test_firstpart/tree/main/C_board_src) | Application code |
| `C_board_src/ControlTask.cpp` | Control task source, with the speed/position mode macro at the top |
| `docs/speed_curve.png` | Ozone plot of speed tracking |
| `docs/position_curve.png` | Ozone plot of position tracking |
| `docs/demo_speed.mp4` | Video of speed mode |
| `docs/demo_position.mp4` | Video of position mode |
| [`C_project.ioc`](https://github.com/Lenis460/robomaster-test_firstpart/blob/main/C_project.ioc) | STM32CubeMX project file |
| [`CMakeLists.txt`](https://github.com/Lenis460/robomaster-test_firstpart/blob/main/CMakeLists.txt) | Main build file |
| [`cmake/`](https://github.com/Lenis460/robomaster-test_firstpart/tree/main/cmake) | CMake support files, including the ARM GCC toolchain file |

## Good to know

- Reported results: the speed target 5 sin(2 pi t) rad/s is matched closely in amplitude and phase. For the 0.5 Hz position target, the motor reaches +/-3.08 of +/-3.14 rad, which the author calls about 95% tracking.
- Speed gains: Kp 730, Ki 100, Kd 0, output limit +/-25000, feedforward 670 counts per rad/s. Theory gave 470 for the feedforward; the author blames friction and supply resistance for the gap. Angle loop: Kp 10, output limit +/-12 rad/s.
- Feedforward supplies most of the voltage and the PID corrects what is left. With P control alone, the speed loop went unstable near Kp 820, which the author attributes to high gain combined with loop delay.
- Position mode puts an angle loop around the same speed loop and feedforward. Encoder zero crossings are counted to track angle over several turns.
- Safety: a watchdog resets the board after about 0.8 s without a refresh (frozen while debugging). If motor feedback stops for more than 20 ms, output goes to zero and the PID state is reset. CAN bus-off is checked every 100 ms and the bus is restarted.
- Position error is wrapped to +/-pi so that lost CAN frames cannot cause a full-turn chase. The motor therefore goes to the nearest equivalent angle, so change this for any axis that needs true multi-turn position.
- Limits named by the author: voltage control leaves a steady-state error when load changes; the sine is based on the power-on zero, with no phase compensation or acceleration feedforward. Suggested: angle Kp of 12 to 15, and current control through frame 0x1FE.
- The gains come from this one test setup. Retune them for a loaded gimbal axis, and change the CAN IDs if the motor is not ID 1.
- No license is stated, so reuse terms are unclear. Team and season are not named.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
