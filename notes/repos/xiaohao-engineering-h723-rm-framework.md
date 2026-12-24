# h723-rm-framework: RoboMaster firmware framework for STM32H723 and Damiao DM-MC-Board02

<!-- source: https://github.com/XiaoHao-Engineering/h723-rm-framework -->
<!-- section: embedded/frameworks -->
<!-- about: STM32H723 port of Hunan University YueLu's basic_framework for the Damiao DM-MC-Board02, with FDCAN, DJI and Damiao motor drivers, DBUS and shooter control; referee link untested. -->

C firmware that ports basic_framework by Hunan University's YueLu team from F4/bxCAN to STM32H723/FDCAN. It has command, gimbal, shooter and chassis apps, set up for a mecanum chassis with a gantry-style gimbal. The author reports most drivers tested on hardware; the referee system link is not.

[Repository](https://github.com/XiaoHao-Engineering/h723-rm-framework) · C · license: MIT for the ported and new parts; original framework copyright stays with YueLu · last change 2026-12-23

## What you need

- Damiao DM-MC-Board02 (MC02) with STM32H723VGT6 and onboard BMI088 IMU
- Chassis: 4 x M3508 with mecanum wheels on CAN1
- Gimbal: M3508 (X axis) and M2006 (Y axis) on CAN2
- Shooter: 2 x M3508 friction wheels and 1 x M3508 feeder wheel on CAN2
- Claw: Damiao DM4310 on CAN3
- DT7 remote with a DBUS receiver on UART5 / PD2
- arm-none-eabi-gcc 13 or newer (15.2.1 verified)
- CMake 3.22 or newer, plus Ninja
- OpenOCD 0.12 or newer with a DAPLink or ST-Link probe

## Build and run

1. Wire the buses: CAN1 on PD0/PD1 (chassis), CAN2 on PB5/PB6 (gimbal and shooter), CAN3 on PD12/PD13 (claw). Swapped CAN_H and CAN_L give constant ACK errors.
2. Set bus assignment, motor IDs and enable switches in `application/rm_example/rm_config.h`.
3. Configure the full robot firmware: `cmake --preset Debug -DUSE_RM_EXAMPLE=ON -DUSE_MINIMAL_TEST=OFF`
4. Build: `cmake --build --preset Debug`
5. Flash: `openocd -f openocd_dap_faed.cfg -c "init" -c "program build/Debug/RM.elf verify reset exit"`
6. Read `application/rm_example/cmd/robot_cmd.md` for wiring, operation and the wheels-off-ground test. To arm after power-up or an emergency stop: release the mouse buttons, center the right stick, set the right switch to middle.
7. Drive with the DT7 connected to a PC and mouse forwarding on: hold left button for forward, right for reverse, release or press both to stop. The right stick works when the mouse is idle. Right switch down is emergency stop.
8. Read logs over RTT, or view the 8 telemetry channels in VOFA+ (JustFloat) on USART1 / PA9 at 115200 baud: friction wheel speed and current, feeder rpm and status bits.

## Where things are

| Path | What is there |
|---|---|
| `application/rm_example/rm_config.h` | Bus assignment, motor IDs, PID tuned gates, claw and DM8009P switches |
| `application/rm_example/` | Robot apps: cmd, gimbal, shoot, chassis |
| `application/rm_example/cmd/robot_cmd.md` | Wiring, operation and wheels-off-ground test guide |
| `application/robot.c` | Main entry: `RobotInit()` and `RobotTask()` |
| `application/demo/` | Board self-check app: IMU, LED, buzzer, voltage |
| [`modules/`](https://github.com/XiaoHao-Engineering/h723-rm-framework/tree/main/modules) | Motor drivers, DBUS remote, IMU, daemon, VOFA telemetry, message center |
| [`bsp/`](https://github.com/XiaoHao-Engineering/h723-rm-framework/tree/main/bsp) | Board layer: FDCAN, USART with DMA, SPI, PWM, ADC, flash, USB, crash dump |
| `bsp/usart/bsp_usart.c` | D-Cache invalidation before parsing UART DMA data |
| [`docs/`](https://github.com/XiaoHao-Engineering/h723-rm-framework/tree/main/docs) | Porting notes, bug log and experiment manual |
| [`tools/`](https://github.com/XiaoHao-Engineering/h723-rm-framework/tree/main/tools) | `irq_audit.py`, `ioc_audit.py` and other helper scripts |
| [`RM.ioc`](https://github.com/XiaoHao-Engineering/h723-rm-framework/blob/main/RM.ioc) | CubeMX project for pins, clocks and peripherals |
| [`CMakeLists.txt`](https://github.com/XiaoHao-Engineering/h723-rm-framework/blob/main/CMakeLists.txt) | Build definition, used with `CMakePresets.json` |

## Good to know

- Motors without identified parameters are held at zero current: `GIMBAL_*_PID_TUNED`, `FRICTION_PID_TUNED` and `LOADER_PID_TUNED` default to 0. Expect to tune before the gimbal or shooter moves. The DM4310 claw keeps tuned parameters.
- Not yet verified, per the README: the referee system link, long steady running at 6000 rpm, muzzle speed calibration, and MIT-mode tuning of the small pitch axis.
- H7 cache fix: 32-byte cache lines are invalidated before UART DMA data is parsed, and the `memset` after reception was removed because its write-back overwrote new DMA data.
- Damiao motors reply with their Master ID (factory 0), not the CAN ID, so the driver listens on several ID aliases. Enable frame IDs depend on mode: ID for MIT, 0x100+ID for position, 0x200+ID for speed.
- A runaway watchdog forces a latched stop after 300 ms if current stays at 90% of maximum or more with near-zero target speed, or if the wheel turns against its command. An explicit stop clears it.
- Single shot uses a feeder angle loop with a 1.5 degree arrival threshold and 250 ms cooldown, which replaced a timed method that caused double and missed shots.
- Reported figures: 175 KB of 1 MB flash, motor task at 1 kHz, robot task at 100 Hz, three FDCAN buses at 1 Mbps with classic frames.
- Another board needs new pins in `bsp`. Another robot needs new IDs and tuning in `rm_config.h`. The README says it supplies no complete robot parameters or match strategy.
- Ported and new parts are MIT. The README says the original framework remains the copyright of the YueLu team and asks users to keep its attribution and the acknowledgements section.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
