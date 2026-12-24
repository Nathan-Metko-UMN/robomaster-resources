# Robmaster-: dart launcher firmware for RMUC on STM32F407 (team and season not stated)

<!-- source: https://github.com/knell-hua/Robmaster- -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F407 and FreeRTOS firmware for a rubber-band dart launcher, with single shots by remote and vision-aligned automatic firing of 4 darts. -->

Embedded control firmware for a RoboMaster University Championship dart launcher that stores energy in rubber bands. It fires single darts by remote, or aligns yaw from vision offsets and fires 4 in a row. Published by GitHub user knell-hua; the README does not say whether it was used in a match.

[Repository](https://github.com/knell-hua/Robmaster-) · C · license: not stated · last change 2026-12-22

## What you need

- STM32F407 main controller (exact board not stated)
- Keil MDK 5
- FreeRTOS
- Remote control with serial receiver
- Vision mini PC that sends angle offsets (link type not stated; the README lists USART and CAN)
- Motor-driven slide with rubber bands and a metal latch
- Servo for latch release
- Rotating dart magazine and a pusher blade for dart feed
- Limit sensors for mechanism position

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/knell-hua/Robmaster-/blob/main/README.md) | Chinese overview: two firing modes, launch sequence, protections and tuning notes |
| [`test.ioc`](https://github.com/knell-hua/Robmaster-/blob/main/test.ioc) | STM32CubeMX project file; check pin, clock and peripheral setup here |
| [`MDK-ARM/`](https://github.com/knell-hua/Robmaster-/tree/main/MDK-ARM) | Keil MDK project folder |
| [`Task/`](https://github.com/knell-hua/Robmaster-/tree/main/Task) | By its name, the FreeRTOS tasks; contents not listed |
| [`Robot/`](https://github.com/knell-hua/Robmaster-/tree/main/Robot) | By its name, robot-level code; contents not listed |
| [`Referee/`](https://github.com/knell-hua/Robmaster-/tree/main/Referee) | By its name, referee system code; the README does not describe it |
| [`Core/`](https://github.com/knell-hua/Robmaster-/tree/main/Core) | By its name, the CubeMX-generated core code |
| [`USB_DEVICE/`](https://github.com/knell-hua/Robmaster-/tree/main/USB_DEVICE) | By its name, the USB device code; the README does not mention USB use |

## Good to know

- The README gives no build, flash, wiring or configuration steps. It names Keil MDK 5, and the repository has an `MDK-ARM/` folder and `test.ioc`, so those are the places to start.
- Launch sequence: a motor pulls the slide to stretch the rubber bands, a metal latch holds it, and a servo releases the latch. For dart feed, the magazine rotates and a blade presses down. Limit sensors report mechanism position.
- In automatic mode the vision computer finds the guide light, confirms the dart gate is open, then sends the angle offset. The launcher fires 4 darts once yaw is within tolerance; the tolerance is not given.
- Yaw control weights the error by its square before the PID, for fast correction of large errors and less overshoot near the target. No gains or accuracy figures are given.
- A 10 ms vision timeout wrongly marked a slow mini PC as offline, so the authors changed the threshold. The new value is not in the README; set it to suit your vision computer's send rate.
- Protections: a watchdog covers task faults, motor disconnection and program lockup, and a vision timeout prevents unintended action when communication fails. Serial receive uses DMA and frames carry a CRC.
- Motor models, ESCs, CAN IDs, the serial frame format, range and hit rate are not stated. The README links no vision code or mechanical drawings.
- No license is stated, so ask the author about reuse terms. The repository was created and last changed on 2026-12-22 and has 0 stars.
- The README says motor drivers are wrapped separately from the firing logic to ease debugging and changes. The README is in Chinese; a top-level log file with a Chinese name was not read for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
