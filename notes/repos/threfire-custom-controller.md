# Custom-controller: six-joint custom controller firmware, Guizhou University printk, 2026

<!-- source: https://github.com/threfire/Custom-controller -->
<!-- section: mechanical/custom-controller -->
<!-- about: STM32H723 firmware for a six-joint custom controller with ZDT X42 motors, gravity compensation, kinematics and 0x0302 data frames; committed in gravity-only mode. -->

STM32H723 firmware for a six-joint custom controller, the arm an operator moves by hand to command a robot. It reads joint angles, computes gravity compensation torque and sends the angles in 0x0302 frames. Kinematics and joint impedance control are included, but the committed settings run gravity compensation only.

[Repository](https://github.com/threfire/Custom-controller) · C · printk (Guizhou University) · 2026 · license: not stated · last change 2026-05-18

## What you need

- Main controller with STM32H723VGTx (LQFP100, Cortex-M7); the project is named `CtrlBoard-H7_WS1812`, but no board model is stated
- ZDT X42 joint motors using the ZDT X42 V2.0 protocol
- MIT-mode motors, also supported through `CAN_cmd_MIT()`; models not stated
- Two FDCAN buses at 1 Mbps nominal
- WS2812 LED on SPI6 and a buzzer on TIM12 CH2 (PB15)
- Keil MDK-ARM V5.27
- STM32CubeMX for pin, clock and peripheral changes
- STM32 HAL and FreeRTOS with CMSIS-RTOS V1, both included in the repository

## Build and run

1. Open `MDK-ARM/CtrlBoard-H7_WS1812.uvprojx` in Keil MDK-ARM.
2. Wire joints 1 to 3 to FDCAN2 (PB5 RX, PB6 TX) and joints 4 to 6 to FDCAN1 (PD0 RX, PD1 TX).
3. Connect UART7 (PE7 RX, PE8 TX, 115200 bps): it sends the data frames and receives serial servo data. USART1 (PA10 RX, PA9 TX, 921600 bps) sends JustFloat debug data.
4. Check `CONTROLLER_MODE` in `User/APP/servo_mapping.h`. `CONTROLLER_MODE_ZDT` (current) reads ZDT motors and drives them over FDCAN; `CONTROLLER_MODE_SERVO` reads serial servos and reports output in the custom frame.
5. Review joint limits, torque mapping factors and impedance parameters in `User/APP/servo_mapping.h` and `User/APP/servo_mapping.c`.
6. Select the target `CtrlBoard-H7_WS1812` and run Build.
7. Flash `CtrlBoard-H7_WS1812.hex` with Keil Download or a debugger.

## Where things are

| Path | What is there |
|---|---|
| [`User/APP/servo_mapping.c`](https://github.com/threfire/Custom-controller/blob/main/User/APP/servo_mapping.c) | Joint mapping and main control logic; start here |
| [`User/APP/servo_mapping.h`](https://github.com/threfire/Custom-controller/blob/main/User/APP/servo_mapping.h) | Controller mode setting; with the .c file, holds limits, torque factors and impedance parameters |
| [`Core/Src/freertos.c`](https://github.com/threfire/Custom-controller/blob/main/Core/Src/freertos.c) | FreeRTOS task definitions |
| [`User/APP/Gravity_comp.c`](https://github.com/threfire/Custom-controller/blob/main/User/APP/Gravity_comp.c) | Gravity compensation model for the six joints |
| [`User/APP/joint_impedance.c`](https://github.com/threfire/Custom-controller/blob/main/User/APP/joint_impedance.c) | Joint impedance control: position and speed error to torque |
| [`User/APP/kinematics.c`](https://github.com/threfire/Custom-controller/blob/main/User/APP/kinematics.c) | Forward and inverse kinematics, relative tool pose |
| [`User/Devices/ZDT/ZDT_X42_V2.c`](https://github.com/threfire/Custom-controller/blob/main/User/Devices/ZDT/ZDT_X42_V2.c) | ZDT X42 V2.0 motor protocol driver |
| [`User/BSP/bsp_fdcan.c`](https://github.com/threfire/Custom-controller/blob/main/User/BSP/bsp_fdcan.c) | FDCAN send and receive wrapper |
| [`User/APP/crc.c`](https://github.com/threfire/Custom-controller/blob/main/User/APP/crc.c) | CRC checks for the data frame |
| [`CtrlBoard-H7_WS1812.ioc`](https://github.com/threfire/Custom-controller/blob/main/CtrlBoard-H7_WS1812.ioc) | CubeMX pins, clocks and peripherals |
| [`MDK-ARM/CtrlBoard-H7_WS1812.uvprojx`](https://github.com/threfire/Custom-controller/blob/main/MDK-ARM/CtrlBoard-H7_WS1812.uvprojx) | Keil project |

## Good to know

- `only_gravity` is set to `1`, so `ROBOT_TASK` takes the gravity compensation path. The README does not say how well the impedance path has been tested.
- Task periods: joint reading and gravity compensation 3 ms, torque commands 10 ms, data frame 35 ms, LED and buzzer about 1 ms.
- The frame is 39 bytes: header 0xA5, length, sequence, CRC8, command 0x0302, 30 data bytes and CRC16. The data holds online status, air pump status and six joint angles in radians.
- The receiving side is not included: no robot arm firmware or onboard computer code appears in the file list.
- No CAD, wiring diagram, parts list or arm dimensions are listed, so the mechanism cannot be reproduced from this repository alone.
- For a different arm, expect to change the gravity model, kinematics, joint limits, torque factors and impedance parameters.
- TIM6 provides the 1 ms tick for key debouncing, buzzer timing and task rate statistics. Changing its period affects all three.
- A built `.hex` is committed, but it is made for this team's arm and board. The README gives no calibration steps, motor ID settings or measured results.
- No license is stated for the project. The bundled ST, CMSIS and FreeRTOS code has its own license files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
