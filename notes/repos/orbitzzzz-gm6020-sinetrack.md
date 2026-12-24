# GM6020_SineTrack: GM6020 sine speed and position tracking on the DJI Type C board

<!-- source: https://github.com/orbitzzzz/GM6020_SineTrack -->
<!-- section: embedded/tutorials -->
<!-- about: Homework firmware in C for the Type C board that drives one GM6020 along sine speed and position curves, with cascaded PID, feedforward, VOFA+ plots and a 2 s watchdog. -->

STM32F407 firmware in C that makes one GM6020 motor follow a sine speed curve and a sine position curve, with a watchdog reset when the motor drops out. It is a homework exercise for an embedded control group (team not named), not robot code. The README gives no measured tracking results.

[Repository](https://github.com/orbitzzzz/GM6020_SineTrack) · C · license: not stated · last change 2026-10-18

## What you need

- RoboMaster Development Board Type C (STM32F407IGH6, onboard CAN transceivers)
- DJI GM6020 motor, ID 1 by default, on CAN1 at 1 Mbps
- 24 V supply with common ground for motor and board
- 120 ohm termination at both ends of the CAN bus
- DAPLink (CMSIS-DAP) probe on SWD
- USB-to-TTL serial adapter (3.3 V) for plots, or SEGGER Ozone instead
- VOFA+ for live plots
- CMake, with VS Code optional
- STM32CubeIDE, whose bundled OpenOCD is used by `flash.bat`

## Build and run

1. With power off, wire motor CAN_H/CAN_L to the CAN1 port (not CAN2), 24 V to motor and board, and join all grounds. Do not add an external CAN transceiver.
2. Set `MOTOR_ID` in `Tasks/inc/config.h` if the motor ID is not 1. For a bench test without a motor, set `IWDG_FEED_ALWAYS` to 1, or the board resets about every 2 s.
3. Build with `cmake --preset Debug`, then `cmake --build --preset Debug`. In VS Code, run `CMake: Configure`, pick `Debug` and press F7.
4. Check that `IDE_ROOT=C:\ST` at the top of `flash.bat` matches your STM32CubeIDE install. `flash.bat info` probes the chip without writing to it.
5. Run `flash.bat` to flash the newest `.elf` in `build/` through DAPLink.
6. Connect the adapter's RX to TX (PA9) on the 4-pin port marked UART2, plus GND. In VOFA+ choose 115200 baud, JustFloat, 5 channels: reference speed, actual speed, reference position, actual position, mode.
7. Power the motor from 24 V and confirm channels 1 and 3 change (the README says to nudge it gently by hand). By default the program alternates 15 s of speed mode and 15 s of position mode, with no start command described.
8. If the motor runs away in one direction, cut power at once and change `POS_DIR` from `1.0f` to `-1.0f`.

## Where things are

| Path | What is there |
|---|---|
| `Tasks/inc/config.h` | All tunable parameters: motor ID, sine amplitude and frequency, PID gains, mode, watchdog and serial switches |
| `Tasks/src/control.c` | Sine references, cascaded control loop and the watchdog refresh condition |
| `Tasks/src/motor.c` | GM6020 CAN protocol: feedback parsing and voltage commands |
| `Tasks/src/pid.c` | Positional PID with anti-windup |
| `Tasks/src/vofa.c` | JustFloat telemetry frames for VOFA+ |
| `Core/Src/main.c` | 168 MHz clock setup, initialization order and main loop |
| `Core/Src/can.c` | CAN1 at 1 Mbps on PD0/PD1 with receive interrupt |
| `Core/Src/iwdg.c` | 2 s independent watchdog setup |
| [`CMakePresets.json`](https://github.com/orbitzzzz/GM6020_SineTrack/blob/main/CMakePresets.json) | CMake presets, including `Debug` |
| [`flash.bat`](https://github.com/orbitzzzz/GM6020_SineTrack/blob/main/flash.bat) | Flashing through OpenOCD and DAPLink |
| [`flash_jlink.bat`](https://github.com/orbitzzzz/GM6020_SineTrack/blob/main/flash_jlink.bat) | Second flash script, by its name for J-Link; the README does not describe it |
| [`README.md`](https://github.com/orbitzzzz/GM6020_SineTrack/blob/main/README.md) | Chinese guide: wiring, tuning, fault finding and 20 review questions with answers |

## Good to know

- Speed mode follows 200 rpm at 0.3 Hz. Output is feedforward (90 x reference rpm) plus PID with P=150, I=150, D=0, limited to +/-24000 (about +/-19.2 V).
- Position mode follows 180 +/- 88 degrees at 0.3 Hz. A P-only outer loop (0.3) plus the reference derivative feeds the speed PID. Error is wrapped to +/-4096 counts (8192 per turn) and the speed command is capped at +/-250 rpm.
- Control runs every 1 ms in the TIM2 interrupt at priority 0. Telemetry is sent by interrupt at 100 Hz and drops a frame if the previous one is unfinished, so it does not block control.
- The watchdog is refreshed only while motor feedback is online, after a 2 s startup grace period. A CAN break, motor power loss or program hang resets the board after about 2 s. On a real robot, one lost motor would reset the whole board.
- Check byte order before reuse: the README says command frames are little-endian and feedback is big-endian. Compare this, and the +/-30000 = +/-24 V scale, with the DJI GM6020 manual for your motor firmware.
- Tuning order: speed mode with `SPEED_KI` at 0, raise `SPEED_KP` until fast without shaking, add `SPEED_KI`, then tune `POS_KP`. Speed feedback has 1 rpm resolution, so some low-speed noise is expected.
- The README describes a single motor and has no referee system, remote control or gimbal logic. Another board needs new clock, pin and linker settings: this one uses a 12 MHz HSE and CAN1 on PD0/PD1.
- The README tells students to capture tracking plots but shows none, and does not say the code was tested on hardware. It calls this a version ported to the Type C board.
- No license is stated, so reuse terms are unknown. The compiler toolchain and its version are not named in the README. The flash scripts are Windows batch files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
