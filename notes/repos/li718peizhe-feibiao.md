# feibiao: dart launcher firmware, MuJoCo simulation and test logs (2027 season)

<!-- source: https://github.com/li718peizhe/feibiao -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F407 LibXR firmware for a rubber-band dart launcher with referee-driven firing, host unit tests, a MuJoCo simulation and real-robot logs; the reload arm is disabled. -->

Working archive for a rubber-band RoboMaster dart launcher: STM32F407 firmware, a MuJoCo simulation, task plans and real-robot debug logs. The team is not named. Homing, cocking, firing and referee-driven match flow are written; the reload arm and pusher are currently switched off.

[Repository](https://github.com/li718peizhe/feibiao) · C · 2027 · license: not stated · last change 2026-12-23

## What you need

- DJI RoboMaster C board (STM32F407) with LibXR / XRobot 1.0
- Sliders: 2x M3508 (19:1, S3M 40-tooth pulleys) on can1
- Pitch: M3508 with 2 mm lead screw on can1; yaw: M2006 + C610 with 4 mm lead screw on can2
- Lock: PM60S 270 degree servo; CNMYE1-P25/29K electromagnet with SRD-03VDC-SL-C relay
- 2 RS485 Modbus RTU tension sensors at 9600 bps on usart1
- DR16 receiver on usart3; referee system serial at 115200 bps on usart6
- Reload hardware, disabled now: GM6020 arm and TD-8130MG pusher servo
- Firmware tools: CMake, OpenOCD, CMSIS-DAP probe; g++ with C++17 for host tests
- Simulation: Python and MuJoCo (versions not stated)

## Build and run

1. Host tests: in `dart-fw/Modules/local/DartLauncher`, create `build-host`, then compile `test/host_test.cpp` with all `src/*.cpp` using `g++ -std=c++17 -Wall -Wextra -Werror -O1 -Isrc` and run the resulting `host_test.exe`.
2. Build firmware: `cd dart-fw`, then `cmake --build --preset debug`. Output is `build/debug/DevC.elf`.
3. Before flashing, check that the slider is not holding an unlocked shooter, no dart is loaded, and hands are clear of the gripper.
4. Flash from `dart-fw`: `openocd -f interface/cmsis-dap.cfg -f target/stm32f4x.cfg -c "program build/debug/DevC.elf verify reset exit"`.
5. Home on the DR16: right switch middle, left switch up, hold the dial fully up for 2 s. This homes pitch, yaw and both sliders. With both switches in the middle, the same dial hold homes only the sliders.
6. Cock or decock: with all installed axes homed, set both switches to middle and hold the dial fully down for 2 s.
7. Fire: right switch up, then left switch middle to up for a single shot, or middle to down for automatic homing and a salvo.
8. Simulation: `python simulation/dart.py build` generates the model from CAD exports, `python simulation/dart.py console --darts` opens the console and 3D view, `python simulation/dart.py demo --darts` runs four shots headless.

## Where things are

| Path | What is there |
|---|---|
| `dart-fw/Modules/local/DartLauncher/README.md` | Detailed hardware and process documentation for the launcher module |
| `dart-fw/Modules/local/DartLauncher/src/` | C++17 control logic; the hw/ subfolder connects it to LibXR hardware |
| `dart-fw/Modules/local/DartLauncher/test/host_test.cpp` | Unit tests that run on a PC without hardware |
| `dart-fw/User/RobotConfig/artisans_dart.yaml` | Peripheral setup and CAN, UART and PWM pin assignments |
| `dart-fw/Modules/QDU-Robomaster/Referee/` | Referee system module with 3 local patches |
| `simulation/dart.py` | Entry point for the MuJoCo model build, console and demo |
| [`handoff.md`](https://github.com/li718peizhe/feibiao/blob/main/handoff.md) | Project status, safety rules and calibration values from the real robot |
| `plans/tasks/` | Task plans and final records for stages 2h to 4l, plus diagnostics data |
| `plans/rules-2027-dart.md` | Document on the 2027 dart rules |
| `plans/vision-protocol-v1.0-20261031.md` | Vision protocol v1.0 |
| [`DartLauncher_calib_0401-0403.md`](https://github.com/li718peizhe/feibiao/blob/main/DartLauncher_calib_0401-0403.md) | One of several real-robot log records in the top folder |
| [`SYNC_MANIFEST.md`](https://github.com/li718peizhe/feibiao/blob/main/SYNC_MANIFEST.md) | Snapshot list of 30 nested Git repositories, with exclusions and sync limits |

## Good to know

- Do not cut power while the slider holds an unlocked shooter: the rubber bands can fire it. First clear the fault (right switch down for at least 1 s, then middle), then decock or return to the top.
- In that state the firmware keeps the slider in closed-loop hold through faults, cancels, no-force mode and remote loss. It applies when the slider is homed, the latch is not locked and the slider is over 10 mm below its park position.
- The reload arm and pusher are off in the current configuration (`kArmInstalled=false`, `kCrankInstalled=false`). Their earlier calibration values are kept.
- Feedback and axis control run at 1 kHz. Remote mapping and the firing state machine update every 10 ticks. Status logs go out over USB CDC.
- Yaw finds both end stops and returns to the midpoint; measured travel is 43.375 rev. The lock servo is calibrated at 1469 us closed and 2166 us open. The electromagnet holds with power off and releases when powered, for 3 s at most.
- Match mode parses referee commands `0x0001`, `0x0105` and `0x020A`. Moving the right switch down during a match latches an emergency stop.
- For another launcher, change the pin map, CAN IDs, travel limits, servo pulse widths and `k...Installed` flags.
- The README commands contain one developer's Windows paths for MinGW and OpenOCD, so replace them. It gives no toolchain versions, CMake configure step or simulation package list.
- No license is stated, and the README gives no dart accuracy or range results. The documentation is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
