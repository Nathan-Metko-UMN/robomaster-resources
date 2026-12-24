# Hero2023: STM32F407 hero robot firmware, TOE (Dalian Jiaotong University), season 2023

<!-- source: https://github.com/TOE-Hero/Hero2023 -->
<!-- section: embedded/robot-code -->
<!-- about: 2023 hero firmware in C for the STM32F407 with FreeRTOS from TOE (Dalian Jiaotong University), covering chassis, gimbal, shooter and PC link, built with a Makefile in VS Code. -->

C firmware for the embedded controller of TOE's 2023 hero. It runs chassis, gimbal and shooter control on FreeRTOS, reads the remote and the referee system, and computes auto-aim targets from PC data. The README explains the code structure in detail, lists one unsolved CAN bug and says little referee system code was written.

[Repository](https://github.com/TOE-Hero/Hero2023) · C · TOE (Dalian Jiaotong University) · 2023 · license: not stated · last change 2023-06-30

## What you need

- STM32F407IG main controller (README calls it the C board)
- DJI M3508 motors; `dji_motor.c` decodes encoders and its header holds exact reduction ratios for different gearboxes
- BMI088 IMU and IST8310 magnetometer
- PC connected over virtual USB serial
- RoboMaster red laser module (driver in `laser`)
- J-Link probe with SEGGER Ozone for debugging
- VS Code, arm-gcc and make
- STM32CubeMX for the `.ioc` file
- FreeRTOS and STM32 HAL; static libraries `libAHRS.a` and `libarm_cortexM4lf_math.a`

## Build and run

1. Put the project in a path whose folder names contain no spaces.
2. Add the flashing tools to the system PATH, or edit their paths in `.vscode/tasks.json`.
3. Set the `ROBOT_ID` macro in `Mode_Switch.h` to the robot you are building for. The README shows the values `SUN` and `MOON`.
4. Build with the root `Makefile` or the tasks in `.vscode/tasks.json`. The `.bin`, `.elf`, `.hex` and `.map` files go to `./build`, intermediate files to `./build/temp`.
5. After changing `ROBOT_ID`, run `make remake`. A normal build does not pick up the change.
6. Flash with the VS Code task that calls `Jlink.exe` with the script in `.JLink/`.
7. Debug in Ozone with the project files in `.Ozone/`. To see the stack use of each FreeRTOS task, check that `Inc/FreeRTOSConfig.h` has `#define configRECORD_STACK_HIGH_ADDRESS 1`.
8. Before regenerating code with CubeMX, back up the `Makefile` with a `.bak` suffix, because CubeMX may empty it. Add any new source and header paths by hand.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/TOE-Hero/Hero2023/blob/master/readme.md) | Setup notes, code tour, learning path and design notes, in Chinese |
| [`application/`](https://github.com/TOE-Hero/Hero2023/tree/master/application) | Robot code. The hero folder holds bsp, Mode, Thread, Variables and Devices modules; None_robot is a stub that builds without robot control |
| Mode (in the hero folder) | `Mode_Switch` for mode control, `Monitor` for frame rates and buzzer alarms, `Chassis.c`, `Gimbal.c`, `Shoot.c` |
| Devices (in the hero folder) | `nuc_interface` for PC data and auto-aim targets, `laser`, and `RM_Judge` for referee system data |
| Thread/ConfigTask (in the hero folder) | Creates and manages the threads; `RobotTaskInit()` is called from `MX_FREERTOS_Init` in `freertos.c` |
| [`bsp/`](https://github.com/TOE-Hero/Hero2023/tree/master/bsp) | Board support: `bsp_can.c` (CAN setup and sending), `bsp_remote.c` (double-buffer DMA remote receiver), `bsp_usart.c`, `bsp_adc.c` |
| [`components/`](https://github.com/TOE-Hero/Hero2023/tree/master/components) | `devices` (IMU, magnetometer, motors, printf, STMGood) and `algorithm` (PID, ramp, Kalman filter, CRC, Mahony AHRS) |
| [`Thread/`](https://github.com/TOE-Hero/Hero2023/tree/master/Thread) | Official C board threads: `INS_task` for IMU data, `adc_task`, `calibrate_task`, `detect_task`, `led_flow_task` |
| [`.vscode/`](https://github.com/TOE-Hero/Hero2023/tree/master/.vscode) | `tasks.json` for build and flash, `c_cpp_properties.json` for code indexing |
| .instruction/ and .Serial_debug_tools/ | Documents, tutorials and program block diagrams; two serial debugging tools that need no installation |
| [`UI/`](https://github.com/TOE-Hero/Hero2023/tree/master/UI) | Operator interface code, built separately with Keil |
| [`Hero2023-vscode.ioc`](https://github.com/TOE-Hero/Hero2023/blob/master/Hero2023-vscode.ioc) | CubeMX pin and peripheral configuration |

## Good to know

- No license is stated.
- Open bug: `Chassis_task`, `Gimbal_task` and `Shoot_task` must run at `osPriorityHigh`, otherwise sending on `can2` returns `HAL_ERROR`. The author does not know the cause.
- One project serves several robots through `ROBOT_ID`. Motor IDs must match on both robots unless the motor models differ.
- For another robot type, add a folder beside the hero one, list its `.c` files and header paths in the `Makefile`, and set the `ROBOT` parameter to the folder name. Enable extra peripherals in CubeMX, such as PWM pins for infantry.
- Control is flag based: the remote or keys set flags, and the flags select the mode. Most data processing is kept out of interrupts.
- PC link: receive code must go in `CDC_Receive_FS` in `usbd_cdc_if.c`; send with `CDC_Transmit_FS`.
- The operator interface code was not moved to the Makefile build. The author calls it messy and still builds it with Keil.
- The author's environment setup guide is on an external ONES wiki, and the README warns that the link may stop working.
- The README gives no wiring diagram, CAN ID table, chassis type, mechanical data or measured performance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
