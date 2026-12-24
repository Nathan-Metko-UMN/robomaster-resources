# M3508-2006-PID: STM32F407 example of M3508 motor speed control over CAN

<!-- source: https://github.com/Taffy-forever-child/M3508-2006-PID -->
<!-- section: embedded/drivers -->
<!-- about: STM32F407 HAL example that runs PID speed loops for four M3508 motors with C620 ESCs over CAN1; the user code folder may be missing. -->

Small STM32 HAL project that runs independent PID speed loops for four DJI M3508 motors through C620 ESCs on CAN1, with forward, backward and stop functions for a chassis. It is a motor control example, not full robot firmware. Author's team and target robot are not stated.

[Repository](https://github.com/Taffy-forever-child/M3508-2006-PID) · C · license: not stated · last change 2026-04-13

## What you need

- STM32F407VETx microcontroller board
- Up to four DJI RoboMaster M3508 brushless motors
- One DJI RoboMaster C620 ESC per motor
- 24 V motor supply (README recommendation)
- CAN bus with termination resistors fitted
- J-Link or ST-Link programmer
- Keil MDK-ARM (version not stated)
- STM32CubeMX with HAL drivers (version not stated)

## Build and run

1. Check that the `user/` source folder is present; the README describes it but the top-level listing does not show it.
2. Set the four C620 ESCs to feedback IDs `0x201` to `0x204` and wire them to CAN1 with bus termination.
3. Open `MDK-ARM/M3508PIDspeed.uvprojx` in Keil MDK-ARM.
4. Build the project with F7.
5. Flash the STM32F407 through J-Link or ST-Link.
6. Run an open-loop test first to confirm each motor turns the right way.
7. Command the motors with `DiPan_Motor_forward(float v)`, `DiPan_Motor_backward(float v)` and `DiPan_Motor_Stop(float v)`, then tune the gains.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Taffy-forever-child/M3508-2006-PID/blob/main/README.md) | Chinese overview: hardware, gains, CAN IDs, control functions and build steps |
| [`MDK-ARM/`](https://github.com/Taffy-forever-child/M3508-2006-PID/tree/main/MDK-ARM) | Keil project files, including `M3508PIDspeed.uvprojx` according to the README |
| [`Core/`](https://github.com/Taffy-forever-child/M3508-2006-PID/tree/main/Core) | STM32 HAL application code, with headers in `Inc/` and sources in `Src/` |
| [`Drivers/`](https://github.com/Taffy-forever-child/M3508-2006-PID/tree/main/Drivers) | STM32 HAL driver library |
| `user/pid/` | PID implementation `pid.c/h`, per the README; not in the top-level listing |
| `user/application/` | CAN receive handling `CAN_receive.c/h` and type definitions, per the README; not in the top-level listing |
| `user/boards/` | CAN bus driver `bsp_can.c/h`, per the README; not in the top-level listing |
| C620 manual (PDF in the root, Chinese file name) | DJI user manual for the C620 ESC |

## Good to know

- The README shows a `user/` folder holding the PID and CAN code, but the top-level listing has only `Core/`, `Drivers/`, `MDK-ARM/`, the README and a PDF. The project may not build as published.
- Default speed-loop gains are Kp 10.0, Ki 0.02, Kd 0.0, with output limited to 16384, integral limited to 5000 and a 2 ms control period.
- The control frame uses CAN ID `0x200`; the four motors use `0x201` to `0x204`. The README gives no baud rate and only says to match the C620.
- The repository name includes 2006, but the README covers only the M3508 with the C620. No M2006 support is described.
- Only speed control is described. The README mentions no position loop, power limit or referee system link.
- The system clock is configured for 168 MHz. Another board would need its clock and CAN pins checked. The README names CubeMX, but no `.ioc` project file appears in the top-level listing.
- The README reports no test results or step responses, so treat the gains as starting values.
- The author says AI helped write the README and that it is for reference only. Check it against the code.
- No license is stated. The repository was created on 2026-04-11 and last changed on 2026-04-13.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
