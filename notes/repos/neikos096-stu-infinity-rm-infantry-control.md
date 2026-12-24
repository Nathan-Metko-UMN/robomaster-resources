# STU Infinity infantry firmware: dual C-board gimbal and chassis code with web console

<!-- source: https://github.com/Neikos096/STU-Infinity-RM-Infantry-Control -->
<!-- section: embedded/robot-code -->
<!-- about: Keil and FreeRTOS firmware for two C boards running an omni wheel infantry robot's gimbal, shooter and chassis, with browser pages for tuning and mouse/keyboard driving. -->

Embedded control firmware by the Infinity team of Shantou University for an infantry robot on the RM2022 Alliance V3 four-omni-wheel platform. One C board runs the two-axis gimbal and shooter, the other the chassis. Browser pages handle tuning, calibration and mouse/keyboard driving. Source only, no prebuilt firmware.

[Repository](https://github.com/Neikos096/STU-Infinity-RM-Infantry-Control) · C · Infinity (Shantou University) · license: GPL-3.0 · last change 2026-12-23

## What you need

- 2x RoboMaster Development Board Type C (STM32F407IGHx), 24 V supply on this platform (board input range 8-28 V DC)
- 2x GM6020 (pitch and yaw), both set to ID 7 on separate CAN1 buses
- 6x M3508 + C620: 4 for wheels (IDs 1-4), 2 for friction wheels (IDs 5 and 6)
- 1x M2006 + C610 for the feeder wheel (ID 8)
- CAN2 link between the boards, through the slip ring or a harness, 1 Mbit/s
- Windows with Git, Keil MDK 5, ARMCC 5.06 update 5 (build 528), Keil.STM32F4xx_DFP 2.13.0, ARM.CMSIS 5.0.1
- SWD debugger supported by Keil
- Desktop Chrome or Edge (Web Serial) and a USB data cable to the gimbal board
- Optional: Pro supercapacitor (read only, CAN ID 0x211), chassis battery rack on I2C2

## Build and run

1. Clone into a short path: `git clone https://github.com/Neikos096/STU-Infinity-RM-Infantry-Control.git RM-Control`, then `cd RM-Control`.
2. Run `.\setup.ps1` to fetch the SDK files from a pinned commit of DJI's C-board examples into `common/sdk/`. Offline: `.\setup.ps1 -Repository <path to local clone>`.
3. In Keil, open `gimbal/CBoard_Gimbal_RTOS.uvprojx` and `chassis/CBoard_Chassis_RTOS.uvprojx`. Keep the default targets for a first build and press F7 in each.
4. Wire with power off: join CAN2 GND, CANH and CANL between boards. Leave the 5 V pin open if each board has its own supply. Keep the two CAN1 motor buses separate.
5. In Flash Download settings choose Erase Sectors, then flash each board over SWD and reset. Gimbal board: 2 blue flashes, 2 beeps. Chassis board: 1 green flash, 1 beep.
6. Lift the wheels, keep motor torque off and give the gimbal room. Keep both boards still at power-up until the IMU is ready. Open `web/index.html` locally and connect to the gimbal board's serial port.
7. Send `PING`, `DUAL?` and `CAL?` to the gimbal board. Expect `imu=1`, `pitch=1`, `yaw=1`, `link=1`, `state=1`, `wheels=15`, `valid=1`. Other serial tools: 115200 8N1, LF or CRLF, DTR high on USB.
8. On first assembly, calibrate pitch (`gimbal/README.md`) and yaw zero (`chassis/README.md`, over the chassis board's own serial port). Check directions before writing zeros and limits.

## Where things are

| Path | What is there |
|---|---|
| `gimbal/control/` | Two-axis closed loop, pitch calibration, friction wheel and feeder wheel control |
| `gimbal/app/` | Startup, task scheduling, IMU sampling, onboard computer protocol |
| `gimbal/app/host_uart_proto.c` | Serial frame implementation, for connecting another onboard computer |
| `gimbal/app/imu_task.c` | IMU task; `sensor_to_body()` sets the BMI088 mounting orientation |
| `chassis/control/` | Omni wheel kinematics, heading correction, yaw zero, control handover |
| `chassis/control/chassis_kinematics.c` | Wheel order and geometry parameters |
| `common/README.md` | Byte-by-byte protocol table and shared driver notes |
| `common/protocol/` | CAN2 frame definitions, encoding, decoding and timeout checks |
| `common/motor/` | C620, M3508 and GM6020 messages and motor control |
| `web/index.html` | Main console: status, calibration wizard, chassis monitor, terminal |
| `web/csgo.html` | Mouse and keyboard driving page |
| `docs/architecture.png` | Two-board architecture diagram; an editable SVG is beside it |

## Good to know

- The yaw motor sits on the chassis board's CAN1. The gimbal board computes its current and sends it over CAN2 every 1 ms; the chassis board forwards it and returns angle, speed and current. Loss of CAN2 therefore breaks yaw control.
- Board-to-board frames are 8 bytes, little-endian: 0x301 and 0x311 (yaw command and feedback) every 1 ms, 0x302 and 0x312 (chassis motion and status) every 10 ms.
- Both boards store calibration in Flash sector 11 from 0x080E0000. A full chip erase deletes it. After re-zeroing pitch, set its upper and lower limits again before powering off.
- `BODY` mode drives relative to the chassis front, `FREE` relative to the gimbal direction. `HOLD` actively brakes at zero speed, `IDLE` removes chassis motor torque. On the driving page, Esc frees the mouse but the gimbal may keep holding; Space sends the global stop.
- The chassis project has 4 targets: default, `_NoGyro` (no heading correction or spinning), `_BrakePD` (currently the same parameters as default) and `_Battery` (drives only after valid battery data). After changing `common/`, rebuild both projects.
- For another robot, check wheel order and geometry in `chassis_kinematics.c`, IMU orientation in `sensor_to_body()`, motor IDs, and the pitch and yaw calibration.
- The main README does not describe referee system integration, power limit or barrel heat control, DJI remote control input, or auto-aim. Check the source before planning match use.
- The main README gives no test results or match record, and its console screenshots were taken with no robot connected. The repository was created and last changed on 2026-12-23.
- Original code is GPL-3.0-or-later. Attitude code is adapted from xrobot-org/MadgwickAHRS (Apache-2.0). SDK parts keep their own licenses, and some USB files use ST SLA0044.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
