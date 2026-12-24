# DJI_RoboMaster_Motor: STM32F407 CAN driver and PID library for M3508, M2006, GM6020

<!-- source: https://github.com/YLING-O1/DJI_RoboMaster_Motor -->
<!-- section: embedded/drivers -->
<!-- about: STM32F407 C firmware that drives M3508, M2006 and GM6020 motors over CAN with torque, speed and cascaded angle control and a full-featured PID module. -->

C firmware by GitHub user YLING-O1 that drives DJI M3508, M2006 and GM6020 motors over CAN from an STM32F407, with open-loop, voltage, current, torque, speed and cascaded angle modes. It is a motor-control base, not a full robot program; the README names no team or robot.

[Repository](https://github.com/YLING-O1/DJI_RoboMaster_Motor) · C · license: MIT (stated in README) · last change 2026-12-13

## What you need

- Board with STM32F407IGH6 (Cortex-M4, 168 MHz, 12 MHz external crystal)
- M3508 motor with C620 ESC, M2006 with C610 ESC, or GM6020 (built-in ESC)
- CAN bus at 1 Mbps with a 120 ohm termination resistor at both ends
- ST-Link, J-Link or DAP-Link debug probe
- `arm-none-eabi-gcc` toolchain and CMake
- CLion (the author's IDE)
- STM32CubeMX, to change the pin or peripheral setup
- STM32F4xx HAL and CMSIS (listed as included in `Drivers/`)

## Build and run

1. Clone: `git clone https://github.com/YLING-O1/DJI_RoboMaster_Motor.git`
2. Wire the ESC CAN bus to CAN1 (PD0 = RX, PD1 = TX) and connect a common ground.
3. Build in CLion, or run `mkdir build && cd build`, `cmake .. -DCMAKE_BUILD_TYPE=Debug`, `make -j$(nproc)`.
4. Flash `build/DJI_RoboMaster_Motor.elf` with the debug probe.
5. In `main.c`, call `DJI_M3508_Init` for each motor with CAN handle, motor struct, CAN ID, control mode, reduction ratio and maximum torque. Then call `PID_Init` for each motor.
6. Call `CAN_Init(&hcan1, DJI_RM_CAN_Callback)`. In that callback, pass each feedback ID to the matching motor's `..._CAN_RxCpltCallback`.
7. In the TIM8 interrupt, call each motor's PID callback, then `TIM_CAN_PeriodElapsedCallback()`. Call the alive check every 50 ms. Start TIM8 last with `HAL_TIM_Base_Start_IT(&htim8)`.
8. Set a target, for example `DJI_M3508_Set_Target_Omega(&LF_M3508, 10.0f)` for 10 rad/s.

## Where things are

| Path | What is there |
|---|---|
| [`HLY/`](https://github.com/YLING-O1/DJI_RoboMaster_Motor/tree/master/HLY) | The author's motor-control library, split into `Inc/` and `Src/`; start here |
| `HLY/Src/dvc_DJI_M3508.c` | M3508 driver (C620 ESC) |
| `HLY/Src/dvc_DJI_M2006.c` | M2006 driver (C610 ESC) |
| `HLY/Src/dvc_DJI_GM6020.c` | GM6020 driver |
| `HLY/Src/alg_PID.c` | PID controller |
| `HLY/Src/drv_can.c` | CAN send, receive, filters and buffers |
| `HLY/Inc/drv_math.h` | Math helpers: limits, absolute value, byte order, sinc |
| `Core/Src/main.c` | Main program, where motors are set up |
| [`DJI_RoboMaster_Motor.ioc`](https://github.com/YLING-O1/DJI_RoboMaster_Motor/blob/master/DJI_RoboMaster_Motor.ioc) | STM32CubeMX project: pins, clocks, timers |
| [`CMakeLists.txt`](https://github.com/YLING-O1/DJI_RoboMaster_Motor/blob/master/CMakeLists.txt) | Top-level build file |
| [`MicroLink_F4.cfg`](https://github.com/YLING-O1/DJI_RoboMaster_Motor/blob/master/MicroLink_F4.cfg) | Config file not explained in the README; by its name, probably for a debug probe |

## Good to know

- Feedback IDs in the README: M3508 0x201 to 0x204, M2006 0x205 to 0x208, GM6020 0x209 to 0x20B. That is up to 4 + 4 + 3 motors per CAN bus. Check your ESC ID settings against these ranges.
- The hardware table lists only CAN1 pins (PD0, PD1). CAN2 is described as a supported extension, but the README gives no CAN2 pins or example.
- The PID has feedforward, variable-rate integral, integral separation, derivative on measurement, a dead zone, and integral and output limits. Angle mode feeds the angle loop output into the speed loop.
- The example M3508 speed loop uses Kp 500 with Ki, Kd and feedforward at 0, an integral limit of 4000, an output limit of 16384 and a 0.001 s period. No tuning results are given, so tune for your own load.
- The M3508 example uses a 3591/187 reduction ratio (about 19.2:1) and a 2.5 maximum torque argument. Change both if your gearbox differs.
- The README examples are shortened: PID setup, the CAN callback and the timer callback do not cover all four motors. Repeat those calls for every motor you use.
- The only full usage example is M3508 speed control. There is no worked example for M2006, GM6020, torque mode or angle mode, and no test data.
- The README says MIT License, but no license file appears at the top level and GitHub reports none. HAL and CMSIS parts are under their own license in `Drivers/`.
- For another board, change the clock, CAN pins and timer in the `.ioc` file. A different STM32 chip also needs a new startup file and linker script.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
