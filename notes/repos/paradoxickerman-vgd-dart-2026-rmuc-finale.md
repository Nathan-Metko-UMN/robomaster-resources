# VGD dart launcher firmware, VGD (Chang'an University), season 2026

<!-- source: https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale -->
<!-- section: embedded/dart-drone-control -->
<!-- about: C firmware for VGD's 2026 dart launcher with timing belt stall detection, DM4310 control, referee door-state handling and a PC software link; the README is only a change log. -->

C firmware for a RoboMaster dart launcher by team VGD of Chang'an University, used with Beijing Institute of Technology's open-source PC software. It covers dart feeding, timing belt drive, yaw and pitch feedback and an automatic mode tied to the referee system. The last logged version is V2.0.0 (2026-08-01).

[Repository](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale) · C · VGD (Chang'an University) · 2026 · license: not stated · last change 2026-08-01

## What you need

- DM4310 motor (speed-position mode added in V1.2.0)
- Yaw and pitch axis motors with feedback (models not stated)
- Timing belt drive with current-based stall detection (motor not stated)
- Remote controller (model not stated)
- Referee system link for the dart launcher door state
- Beijing Institute of Technology open-source PC software (no link in the README)
- Keil MDK-ARM and STM32CubeMX, inferred from `MDK-ARM/` and `dengzu.ioc`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/blob/main/README.md) | Version log from V1.0.0 to V2.0.0 with changes and open problems, in Chinese |
| [`dengzu.ioc`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/blob/main/dengzu.ioc) | STM32CubeMX project; open it to find the chip, pins and peripherals |
| [`MDK-ARM/`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/tree/main/MDK-ARM) | Keil project folder |
| [`Application/`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/tree/main/Application) | By its name, application tasks and control logic; contents not listed |
| [`Devices/`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/tree/main/Devices) | By its name, device drivers; contents not listed |
| [`Bsp/`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/tree/main/Bsp) | By its name, board support code |
| [`Vision/`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/tree/main/Vision) | By its name, vision-related code; the README does not mention it |
| [`USB_DEVICE/`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/tree/main/USB_DEVICE) | USB device code |
| [`Core/`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/tree/main/Core) | By its name, CubeMX-generated startup and peripheral code |
| [`dengzu.jdebug`](https://github.com/ParadoxicKerman/VGD-dart-2026-RMUC-finale/blob/main/dengzu.jdebug) | SEGGER Ozone debug project, judging by the extension |

## Good to know

- The README is only a change log. It gives no build, flash, wiring or configuration steps, and names no main controller board or mechanical design.
- V1.0.0 and V1.0.1 log that the PC software works only while the remote controller is on; no later entry says this was fixed. The link carries heartbeat replies, commands and simple dart status, with live yaw and pitch motor feedback added in V1.0.1.
- V1.1.0 to V1.1.3 list an open problem: the DM4310 control was not tuned, so darts sometimes failed to hook on. V1.2.0 adds `dm_4310.c` and `dm_4310.h` with a speed-position mode, but does not confirm a fix.
- V1.1.0 filters the door state received from the referee system, improves referee-based control in `AUTO_MODE`, and fixes a bug where the timing belt could run down quickly after reaching the top.
- V1.1.2 changes top-of-travel detection from AND to OR logic, accepts speed below 5 (unit not given) instead of exactly 0, and lowers the stall current threshold. The team reports stable running in tests.
- V1.1.2 also replaces `VTaskDelay` with timestamp checks. V1.1.0 raises the `StartDATRTask` task to `osPriorityHigh`.
- V1.1.1 PC button handling was marked untested. V1.1.3 improves the development mode run from the PC software and adds step-by-step control.
- V2.0.0 is described only as the code from before the launcher's pre-inspection check-in. It lists no changes or known problems, and no accuracy or hit-rate results are given.
- No license is stated, so ask the team about reuse terms. For another launcher, expect to recheck the belt stall and speed thresholds and the motor settings.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
