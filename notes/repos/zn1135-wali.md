# WaLi (WallE): mecanum infantry robot firmware on STM32G474, IMCA, 2026 season

<!-- source: https://github.com/zn1135/WaLi -->
<!-- section: embedded/robot-code -->
<!-- about: STM32G474 FreeRTOS firmware for a 2026 mecanum infantry robot with DM J4310 gimbal, lift, power limiting, supercapacitor and mini PC auto-aim link. -->

Main controller firmware for an infantry robot with mecanum chassis, two-axis gimbal, lift mechanism, friction wheel shooter, supercapacitor and auto-aim link. The code uses the name IMCA; the university is not stated. The README describes a full control loop but gives no test results.

[Repository](https://github.com/zn1135/WaLi) · C · 2026 · license: not stated · last change 2026-07-25

## What you need

- STM32G474RET6 main controller (Cortex-M4F, 170 MHz) with 3 FDCAN buses
- DJI M3508 x6: 4 wheels, 1 lift, 1 left friction wheel
- DJI M2006 x2: feeder wheel and right friction wheel
- DM J4310 x2 for gimbal yaw and pitch, MIT mode on CAN3
- External IMU module on UART 5 (model not stated)
- Mini PC for auto-aim on LPUART1
- Supercapacitor module on CAN3, ID 0x108
- DJI remote on UART 2, referee system on UART 3
- arm-none-eabi-gcc, CMake 3.28+, CLion or VSCode, STM32CubeMX

## Build and run

1. Install arm-none-eabi-gcc and CMake 3.28 or newer, then open the project in CLion or VSCode. The README gives no build commands; `CMakeLists.txt` and `CMakePresets.json` are in the root.
2. Open `G474_Example.ioc` in STM32CubeMX to check or change pins and peripherals.
3. Check motor numbering and the global macros in `IMCA/User/user_lib.h`, such as `INFANTRY` and `IMU_UPDATA` (both default to 1).
4. Match the CAN IDs: wheels 0x201 to 0x204 on CAN1; lift, right friction, left friction and feeder 0x205 to 0x208 on CAN2; yaw 0x01 and pitch 0x02 on CAN3.
5. Select the control source with the remote's upper left switch: up for remote, middle for PC keyboard and mouse, down to disable all motors.
6. For debugging, view waveforms in Vofa+ over serial or use the USB-CDC virtual serial port. Ctrl+R resets the controller.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zn1135/WaLi/blob/New/README.md) | Hardware, CAN IDs, tasks, modes and protection thresholds (Chinese) |
| `IMCA/User/user_lib.h` | Motor list, global macros, shared types |
| `IMCA/Task/ControlTask.c` | Main control loop, mode selection, lift limit state machine |
| `IMCA/Task/ChassisControl.c` | Mecanum kinematics; follow, separate and spinning modes |
| `IMCA/Task/ShootControl.c` | Friction wheels, feeder wheel, barrel heat and jam handling |
| `IMCA/Tool/PowerLimit.c` | Chassis power model and current scaling |
| `IMCA/Tool/Vision_interact.h` | Mini PC auto-aim packet definitions |
| `IMCA/Judge/` | Referee system parsing and operator UI drawing |
| `Core/Src/app_freertos.c` | Creation of the 5 FreeRTOS threads |
| [`identify_gimbal_dynamics.m`](https://github.com/zn1135/WaLi/blob/New/identify_gimbal_dynamics.m) | MATLAB script for gimbal identification |
| [`yaw_auto_lqr_tune.m`](https://github.com/zn1135/WaLi/blob/New/yaw_auto_lqr_tune.m) | MATLAB script for yaw LQR tuning |
| [`yaw-auto-controller-portable.md`](https://github.com/zn1135/WaLi/blob/New/yaw-auto-controller-portable.md) | Yaw auto controller document, not described in the README |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- The README has no flashing steps. `G4Dap.cfg` in the root looks like a debug probe configuration, but its use is not explained.
- Power limiting models each wheel motor from current and speed, with current averaged over 20 samples. A PID then outputs a 0 to 1 factor that scales all four wheel currents. Extra power is added when the supercapacitor is at 16 V or more and its status is normal.
- The README says the friction wheels are off in remote mode, so test shooting in PC mode. A left click of 10 to 300 ms fires one shot; holding longer fires continuously. Fire rate drops, then stops, as barrel heat rises.
- Jam handling: feeder current above 8000 mA for 200 ms reverses the feeder wheel. Lift current above 8000 mA for 50 ms stops the lift. Feeding is blocked while the friction wheels are below 4000 rpm.
- The friction wheels are listed with different motors: M2006 on the right and M3508 on the left. The README does not explain this, so check it against the code.
- Auto-aim link: the robot sends 32 bytes (quaternion, yaw, yaw rate, pitch, color) and receives 27 bytes (yaw and pitch angle, rate, acceleration, fire flag). LPUART1 is also listed for the PC keyboard and mouse link, so check how they share the port.
- The README describes cascaded position and speed PID. The LQR yaw tuning script is not mentioned there, so whether LQR runs on the robot is unclear.
- For another robot, expect to change CAN IDs, motor parameters, PID gains, power model constants and the lift logic, which relies on two GPIO limit switches.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
