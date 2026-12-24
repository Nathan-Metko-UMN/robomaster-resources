# GimbalJointDebugging: STM32H723 firmware for a mecanum chassis and two-axis gimbal

<!-- source: https://github.com/iceandwatersoul0104/GimbalJointDebugging -->
<!-- section: embedded/robot-code -->
<!-- about: STM32H723 firmware for a mecanum chassis with a 360-degree yaw and pitch gimbal, with LQR+PID+MIT control and USB-C links for auto-aim and navigation. -->

Embedded control firmware for a RoboMaster robot with four mecanum wheels, a 360-degree yaw axis and a pitch axis. It covers manual driving, spinning, auto-aim tracking and navigation commands over USB-C. The README describes no shooter or referee system support. Team and season are not stated.

[Repository](https://github.com/iceandwatersoul0104/GimbalJointDebugging) · C · license: not stated · last change 2026-12-23

## What you need

- CtrBoard-H7 V1.0 main controller (STM32H723VGT6), FreeRTOS control task at 1 kHz
- 4x DJI M3508 motors with C620 ESCs on FDCAN1
- Damiao DM-J8006-2EC V1.1 yaw motor with slip ring, FDCAN1, motor ID 5
- DJI GM6020 pitch motor on FDCAN2
- HiPNUC HI14R2 IMU (HI91 protocol, 921600 baud) on USART10
- DJI DT7 remote with DR16 receiver on UART5
- Horco DAP_WL wireless debug probe (SWD plus UART7 telemetry)
- Keil MDK-ARM v5 to build, pyOCD to flash, Python for the tools
- Onboard computer on USB-C for auto-aim or navigation

## Build and run

1. Check that wiring, CAN IDs and serial ports match the hardware table in `README.md`.
2. Build `MDK-ARM/GimbalJointDebugging.uvprojx` with Keil MDK-ARM v5. `FLASH_GUIDE.md` covers the command-line build.
3. Flash `MDK-ARM/GimbalJointDebugging/GimbalJointDebugging.hex` with pyOCD, target `stm32h723xx`. Freeze the `IWDG1` watchdog first, verify by reading back, then let it run again.
4. Run the offline protocol self-test on a PC: `python _tools/mock_radar_nav_host.py --self-test`.
5. Learn the emergency stop first: left switch at `HL` cuts both 24 V XT30 outputs and requests that all motors be disabled.
6. Drive manually with the left switch at `CL`: right switch up is normal driving, middle is spinning.
7. For navigation, set left `CL` and right switch down, then send velocity frames over USB-C. For auto-aim, set left `OFF` and send `0x01` target frames.
8. To tune gains on the real robot, follow `_tools/autotune_mcp/README.md`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/README.md) | Hardware table, switch modes, status LED codes, control design and protocol overview |
| [`CHASSIS.md`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/CHASSIS.md) | Mecanum chassis, yaw calibration and remote switch positions |
| [`FLASH_GUIDE.md`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/FLASH_GUIDE.md) | Keil command-line build and pyOCD flashing with the DAP_WL probe |
| [`STM32_PROTOCOL_SPEC.md`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/STM32_PROTOCOL_SPEC.md) | USB protocol for auto-aim, frames 0x01 and 0x81 |
| [`RADAR_NAV_PROTOCOL_V2.md`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/RADAR_NAV_PROTOCOL_V2.md) | Navigation protocol V2: stop, hold and patrol modes, separate chassis spin, feedback frames 0x83 and 0x84 |
| [`RADAR_NAV_PROTOCOL.md`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/RADAR_NAV_PROTOCOL.md) | Navigation protocol V1, with C/C++ and Python examples |
| [`USB_CDC.md`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/USB_CDC.md) | USB text diagnostic commands, used when VISION_USB_PROTOCOL_ENABLE=0 |
| `_tools/autotune_mcp/` | Gain auto-tuning tool for the real robot, with its own README |
| `_tools/mock_radar_nav_host.py` | Simulated navigation host with an offline protocol self-test |
| [`GimbalJointDebugging.ioc`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/GimbalJointDebugging.ioc) | STM32CubeMX pin and peripheral configuration |
| [`MDK-ARM/`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/tree/main/MDK-ARM) | Keil project |
| [`CtrBoard-H7_V1.0-240124.pdf`](https://github.com/iceandwatersoul0104/GimbalJointDebugging/blob/main/CtrBoard-H7_V1.0-240124.pdf) | PDF document for the CtrBoard-H7 V1.0 board |

## Good to know

- No license is stated, so ask the author about reuse terms before copying code.
- The repository was created 2026-12-19 and last changed 2026-12-23. The README shows no match use.
- Chassis control has three layers: LQR holds heading, PID corrects for friction, off-center weight and battery sag, and a 1 kHz software MIT loop on the M3508s resists single-wheel slip and brakes.
- The README reports IMU delays of 50 ms (heading) and 58 ms (angular rate). A 64 ms delay-aligned buffer is used to stop a 3.2 Hz yaw oscillation.
- Gains are tuned for one robot, for example LQR heading gain 1950 RPM/rad, PID 2.30/34.0/0.035 and an 18.5 ms spin phase lead. Expect to retune for different mass, wheels, motors or IMU.
- In auto-aim mode the chassis motors get zero current, so this mode does not aim while driving. The gimbal has soft limits and a 200 ms protection for a lost USB link.
- Navigation V1 (0x02) and V2 (0x03) commands are mutually exclusive. The robot brakes if V1 commands stop for more than 200 ms.
- USB frames use header 0xA5 and CRC-16/CCITT-FALSE. Axes follow ROS REP 103: +X forward, +Y left, +Z counterclockwise.
- Auto-aim detection and navigation planning are not described as included; an onboard computer must send the targets and velocities.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
