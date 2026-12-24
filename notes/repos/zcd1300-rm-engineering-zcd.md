# RM_Engineering_Zcd: STM32F4 robot firmware with fuzzy PID and LED fault codes (2020)

<!-- source: https://github.com/zcd1300/RM_Engineering_Zcd -->
<!-- section: embedded/robot-code -->
<!-- about: Unfinished 2020 STM32F4 C firmware for a robot with gimbal, shooter and chassis, with a Manifold USB link, LED fault codes and an untuned fuzzy PID. -->

C firmware by GitHub user zcd1300 for a RoboMaster robot with gimbal, two friction wheels, feeder wheel and chassis, linked by USB to a DJI Manifold onboard computer. The robot type is not clearly stated. It is unfinished: several parts are untested and three bugs are open.

[Repository](https://github.com/zcd1300/RM_Engineering_Zcd) · C · 2020 · license: not stated · last change 2020-07-07

## What you need

- STM32F4 main controller (exact board not stated in the README)
- STM32CubeMX, to open `NEURON_B.ioc`
- DJI Manifold onboard computer on USB
- Yaw and pitch gimbal motors, two friction wheel motors, one feeder wheel motor (models not stated)
- IMU (model not stated)
- Two CAN buses
- Remote control receiver; keyboard input is selected by a remote switch

## Build and run

1. Set the right switch on the remote: up is remote control input, middle is stop, down is keyboard input. The README leaves the left switch functions and the keyboard key list blank.
2. If the red and green LEDs below the reset button flash together, the gimbal is not calibrated.
3. To calibrate, hold the white button until the red and green LEDs flash alternately, then adjust the gimbal.
4. Hold the white button again until both LEDs flash once to leave calibration mode.
5. Check for a steady green LED below the reset button, which means normal operation. Otherwise read the left LED column against the fault table in `README.md`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zcd1300/RM_Engineering_Zcd/blob/master/README.md) | Remote switch positions, calibration steps, LED fault table, untested parts and open bugs (Chinese) |
| [`NEURON_B.ioc`](https://github.com/zcd1300/RM_Engineering_Zcd/blob/master/NEURON_B.ioc) | STM32CubeMX project file with the chip configuration |
| [`App/`](https://github.com/zcd1300/RM_Engineering_Zcd/tree/master/App) | Source folder; contents not described in the README |
| [`Task/`](https://github.com/zcd1300/RM_Engineering_Zcd/tree/master/Task) | Source folder; contents not described, name suggests the firmware tasks |
| [`Driver/`](https://github.com/zcd1300/RM_Engineering_Zcd/tree/master/Driver) | Source folder; contents not described, name suggests device drivers |
| [`hal_usb_Src/`](https://github.com/zcd1300/RM_Engineering_Zcd/tree/master/hal_usb_Src) | Source folder; name suggests the HAL and USB sources |

## Good to know

- No build or flash instructions are given, and the top level shows no IDE project file or Makefile. The toolchain is unknown.
- Regenerating code from CubeMX may overwrite edits to USART, CAN, DMA, USB and `stm32f4xx_it.c`. Back these up first.
- Fuzzy PID (`motocontrol` and `Fuzzy` .c/.h files) is untuned: it does nothing at small errors and overshoots at large ones.
- Other open bugs: the chassis high-speed mode condition may conflict with gimbal firing, and attack mode switching lacks single key press detection.
- Keyboard and mouse gimbal control and some automatic states of the state machine had not been debugged. `OperateMode_Select` is listed among code left blank or incomplete.
- Single-bit LED codes, bit 1 to bit 8: remote offline, yaw motor, pitch motor, left friction wheel, right friction wheel, feeder motor, Manifold USB receive rate, Manifold USB send rate.
- Two-bit LED codes: 0000 0011 IMU data, 0000 0101 CAN1 receive, 0000 1001 CAN2 receive, 0001 0001 CAN1 send, 0010 0001 CAN2 send. The top LED is bit 8.
- Faults are checked in sequence, so a later fault stays hidden until the earlier one is fixed. The table also lists 1000 0000 twice: as Manifold USB send rate and as unused.
- No license is stated. The last change was 2020-07-07. The README says an earlier flash erase and write failure under frequent use was fixed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
