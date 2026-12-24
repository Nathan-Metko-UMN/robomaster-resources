# OMNI_C: mecanum infantry embedded control firmware, Hebei university team, 2025

<!-- source: https://github.com/Cofallen/OMNI_C -->
<!-- section: embedded/robot-code -->
<!-- about: STM32 and FreeRTOS firmware in C for a mecanum infantry from a Hebei university team, with a useful fault log but no build guide and unfinished auto-aim. -->

STM32 firmware in C for a mecanum wheel infantry robot from an unnamed university in Hebei, China. It covers chassis, gimbal, shooter, referee system and vision link. A complete-form review version was committed on 2025-03-27, with auto-aim still having large problems.

[Repository](https://github.com/Cofallen/OMNI_C) · C · 2025 · license: not stated · last change 2025-05-24

## What you need

- STM32 main controller (exact chip not stated in README; open `OMNI_C.ioc` to find it)
- Keil MDK-ARM
- STM32CubeMX, to open `OMNI_C.ioc`
- FreeRTOS
- Mecanum wheel infantry robot with CAN bus motors (models not stated)
- Gyroscope read over SPI
- Onboard computer called "nx" in the README, for vision
- VOFA, used by the authors to watch fitted parameters live

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Cofallen/OMNI_C/blob/main/README.md) | Naming rules, dated log, to-do list, Git workflow and a list of faults the authors hit (Chinese) |
| [`OMNI_C.ioc`](https://github.com/Cofallen/OMNI_C/blob/main/OMNI_C.ioc) | STM32CubeMX project: chip, pins, clocks and peripherals |
| [`MDK-ARM/`](https://github.com/Cofallen/OMNI_C/tree/main/MDK-ARM) | Keil project folder |
| [`Core/`](https://github.com/Cofallen/OMNI_C/tree/main/Core) | By its name, the CubeMX-generated application core |
| [`Bsp/`](https://github.com/Cofallen/OMNI_C/tree/main/Bsp) | By its name, board support code |
| [`JUDGE/`](https://github.com/Cofallen/OMNI_C/tree/main/JUDGE) | By its name, referee system code |
| [`UI/`](https://github.com/Cofallen/OMNI_C/tree/main/UI) | By its name, operator interface code |
| [`LIB/`](https://github.com/Cofallen/OMNI_C/tree/main/LIB) | By its name, shared library code |
| [`USB_DEVICE/`](https://github.com/Cofallen/OMNI_C/tree/main/USB_DEVICE) | By its name, the USB device stack setup |
| [`Middlewares/`](https://github.com/Cofallen/OMNI_C/tree/main/Middlewares) | By its name, third-party middleware |
| [`OMNI_C_RTOS`](https://github.com/Cofallen/OMNI_C/blob/main/OMNI_C_RTOS) | Not explained in the README; the name suggests the FreeRTOS version |
| Folder with a Chinese name meaning "key files" | Last item in the top level; contents not explained in the README |

## Good to know

- The README has no build, flash, wiring or configuration steps, and does not name the board, motors or motor IDs. Expect to work these out from the CubeMX project and the source.
- Last log entry (2025-03-27): auto-aim has large problems, ramp jump control works well. On 2025-02-16 the authors switched to a different code base, apparently an older one, and began testing it item by item.
- Checked off in the to-do list: shooter rewrite, chassis power allocation, spinning, SPI gyroscope, vision link, referee system, and FreeRTOS in place of timers. Still open: cleanup of `chassis.c`, `top.c` and `pid.c`, and status lights.
- Referee data fault 1: the serial DMA was set to circular mode in CubeMX while the ported code also released the buffer, and the two conflicted.
- Referee data fault 2: data was clean with no load but garbled once several loads were connected. The authors are almost certain the cause is a shared ground with the power wiring. For loose connections, they say to always fit new power and signal wires.
- CAN fault: with the CAN_L wire broken, motors could still be driven open loop, which hides the fault. Their check: CAN_H and CAN_L each about 2.5 V to ground, 0 V between them, or measure the termination resistance.
- Vision link: the onboard computer drops bytes of value 0x13, so the README says to remove 0x13 from all check fields in the packet. It can still occur in the computed data.
- Vision tracking needs its own PID gains, tuned from zero and separate from remote control. The angle loop output is negated because the motors are mounted reversed; check this sign on another robot.
- No license is stated. The README says the kinematics code was passed down within the lab and does not give its origin.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
