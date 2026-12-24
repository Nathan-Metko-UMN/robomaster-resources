# Gaojianguo badminton robot arm: five-axis Damiao arm firmware (STM32F407, FreeRTOS)

<!-- source: https://github.com/zhanpengchen30-ux/badminton-robot-arm -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32F407 and FreeRTOS firmware for a remote-operated badminton arm with five Damiao joint motors and a GM6020 swing axis, using preset hit poses. -->

Embedded control firmware for a five-joint arm that swings at a badminton shuttle, built on a RoboMaster-style gimbal codebase. An operator picks preset hit poses with a DR16 remote; five Damiao motors move the arm and a GM6020 drives the swing. Team and season are not stated.

[Repository](https://github.com/zhanpengchen30-ux/badminton-robot-arm) · C · license: not stated · last change 2026-10-24

## What you need

- STM32F407IGHx board, 168 MHz, 25 MHz crystal
- 5 Damiao joint motors (exact models not stated)
- 1 GM6020 motor for the swing axis
- DR16 receiver and matching remote
- BMI088 IMU on SPI1
- IST8310 magnetometer on I2C3
- Keil MDK with ARMCC V5 and the STM32F4 Device Pack
- STM32CubeMX 6.8.1 configuration, STM32 HAL
- FreeRTOS through the CMSIS-RTOS V1 interface

## Build and run

1. Install Keil MDK with the ARMCC V5 toolchain and the STM32F4 Device Pack, then open `PVT/PVT/MDK-ARM/ShaoBin2.0.uvprojx`.
2. Wire CAN1 to PD0 (RX) and PD1 (TX) at 1 Mbps with a common ground and a 120 ohm terminator at each end of the bus. Connect the DR16 receiver to PC11 (USART3 RX). Connect motor power last.
3. Set Damiao control IDs to `0x301` to `0x305` and feedback IDs to `0x11` to `0x15`. The GM6020 must report on `0x206`; its voltage command is in bytes 2 and 3 of frame `0x1FF`.
4. Check motor IDs, directions, zero points and the remote mapping, then do a full Rebuild. Do not rely on old build output in the repository.
5. For first power-on, remove the load or lift the mechanism clear, and keep a physical emergency stop at hand.
6. Verify DR16 data first, then CAN feedback, then enable the motors one at a time.
7. To operate, set S2 (right switch) to middle to enable motion; any other position zeroes the GM6020 output and disables the Damiao motors. S1 (left switch) selects the pose: up is left, middle is front, down is right.
8. Push the left stick forward (`ch[1]`) to move into the hit pose, move it sideways (`ch[0]`) for yaw offset, and use the top-right dial (`ch[4]`) for the GM6020 swing position.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zhanpengchen30-ux/badminton-robot-arm/blob/main/README.md) | Chinese documentation: pin tables, CAN IDs, remote mapping, tasks, safety behavior and a debugging checklist |
| `PVT/PVT/MDK-ARM/ShaoBin2.0.uvprojx` | Keil project to open and build |
| `PVT/PVT/ShaoBin2.0.ioc` | CubeMX pin and peripheral configuration |
| `PVT/PVT/MDK-ARM/TASK/control_task.c` | Hit motions and GM6020 position control |
| `PVT/PVT/MDK-ARM/User/bsp_can_DM.c` | Damiao and GM6020 CAN commands and feedback parsing |
| `PVT/PVT/MDK-ARM/User/dr16.c` | DR16 remote frame decoding |
| `PVT/PVT/MDK-ARM/BSP/bsp_usart.c` | DR16 DMA reception, online status and callbacks |
| `PVT/PVT/MDK-ARM/TASK/INS_task.c` | BMI088 sampling and attitude estimation |
| `PVT/PVT/MDK-ARM/TASK/Gimbal_control.c` | Older gimbal control path with its own remote data structure |
| `PVT/PVT/MDK-ARM/PID/` | PID controller |
| `PVT/PVT/Core/Src/freertos.c` | Task creation and scheduling setup |
| `PVT/PVT/Core/Src/main.c` | HAL, clock, CAN, DMA and FreeRTOS initialization |

## Good to know

- Motion comes from preset poses scaled by the remote stick. The README describes no camera, shuttle tracking or automatic hitting.
- The GitHub description mentions PVT trajectory planning, but the README does not explain a planner. It only says each Damiao command carries position, speed and torque values.
- `Control_Task` runs every 1 ms, but `Motor_control()` sends to only one Damiao motor per call and cycles through the five.
- On loss of DR16 frames past `RC_TIMEOUT_MS`, gimbal and GM6020 outputs go to zero and the Damiao motors are disabled. The checklist expects all actuators to stop within 100 ms of the remote losing power.
- The GM6020 uses its position at the first valid feedback frame as the standby reference for later swings, so the mechanism's position at startup matters. Output is clamped to `GM6020_VOLTAGE_LIMIT`.
- Missing protections: the README recommends adding CAN feedback timeout, IMU data validity, and motor temperature and error-code checks.
- CAN2 is initialized at 1 Mbps with receive interrupts, but no device IDs are documented. Check the wiring and code before connecting actuators to it.
- For another arm, change the motor IDs, directions, zero points, preset poses such as `FRONT_READY`, and the GM6020 range (about 3200 to 7800 encoder counts). Confirm every target lies inside the hard stops.
- No license is stated. The README gives no mechanical files, arm dimensions, motor models, test results or flashing tool details. The repository was created and last changed on 2026-10-24.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
