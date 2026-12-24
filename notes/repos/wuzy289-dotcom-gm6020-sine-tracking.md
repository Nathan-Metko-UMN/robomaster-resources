# gm6020-sine-tracking: GM6020 sine speed and position tracking on RoboMaster C board

<!-- source: https://github.com/wuzy289-dotcom/gm6020-sine-tracking -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: STM32F407 firmware for the RoboMaster C board that makes one GM6020 motor track sine speed and position commands at 1 kHz, with tuning notes and measured results. -->

STM32F407 firmware that makes one GM6020 motor follow a sine speed or sine position command at 1 kHz, with a watchdog. It was written for a first-stage embedded control assessment. It is a single-motor exercise with measured plots, not robot code. The team is not named.

[Repository](https://github.com/wuzy289-dotcom/gm6020-sine-tracking) · C · license: not stated · last change 2026-10-18

## What you need

- RoboMaster Development Board Type C (STM32F407IG)
- One GM6020 motor, ID 1, set to current control mode
- 24 V supply for board and motor
- ST-Link, J-Link or CMSIS-DAP debug probe
- CMake 3.22 or newer, Ninja, arm-none-eabi-gcc
- OpenOCD for flashing
- STM32CubeMX 6.x, only to change peripherals
- For plots: Ozone with a J-Link, or a USB-TTL adapter with Python, pyserial and matplotlib

## Build and run

1. Wire CAN1 to the motor: board pin 1 is CANL, pin 2 is CANH; motor red is CANH, black is CANL. Set the DIP switches to ID 1 and turn on switch 4 (120 ohm termination).
2. Check in RoboMaster Assistant that the motor is in current control mode, which the final tuning uses. For another motor ID, change `cfg::kMotorId` in `Tasks/ControlTask.cpp`.
3. Build: `cmake --preset Debug`, then `cmake --build --preset Debug`. Output is `build/gm6020_sine.elf`.
4. Flash with ST-Link: `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c "program build/gm6020_sine.elf verify reset exit"`. For other probes use `interface/jlink.cfg` or `interface/cmsis-dap.cfg`.
5. On Windows, `tools\flash.cmd` builds and flashes in one step. It defaults to J-Link; add `-Interface stlink` or `-Interface cmsis-dap` for another probe.
6. Press KEY for under 1 s to switch modes: green LED is speed, blue is position. Red blinking at 2 Hz means no motor feedback for over 100 ms.
7. Plot in Ozone: add `g_dbg_ref` and `g_dbg_fdb` to the Timeline at about 10 ms sampling while the program runs.
8. Or plot over serial (256000 baud, 8N1): `pip install pyserial matplotlib`, then `python tools/plot_live.py --port COM5 --mode speed --seconds 25 --out figures/speed_follow.png`.

## Where things are

| Path | What is there |
|---|---|
| `Tasks/ControlTask.cpp` | 1 kHz scheduling, speed and position loops, serial output, watchdog refresh, debug variables |
| `Tasks/Gm6020.cpp` | GM6020 CAN protocol, multi-turn angle count, command sending |
| `Tasks/Pid.cpp` | Positional PID with conditional-integration anti-windup and derivative low-pass filter |
| [`Core/`](https://github.com/wuzy289-dotcom/gm6020-sine-tracking/tree/main/Core) | CubeMX-generated peripheral code: main, CAN, timer, USART, watchdog |
| [`C_project.ioc`](https://github.com/wuzy289-dotcom/gm6020-sine-tracking/blob/main/C_project.ioc) | STM32CubeMX project |
| [`CHECKLIST.md`](https://github.com/wuzy289-dotcom/gm6020-sine-tracking/blob/main/CHECKLIST.md) | Order of operations for on-site testing |
| `tools/plot_live.py` | Live serial plot and image capture |
| `tools/sim_control.py` | Offline closed-loop simulation with a first-order plus friction model |
| `tools/flash.ps1` | PowerShell build and flash script; `tools/flash.cmd` is its wrapper |
| [`figures/`](https://github.com/wuzy289-dotcom/gm6020-sine-tracking/tree/main/figures) | Plot images |

## Good to know

- The README contradicts itself on motor mode. Its overview and LED table describe voltage mode (CAN ID `0x1FF`), but the tuning and problem notes say the motor is in current mode and only obeys `0x1FE` (16384 = 3 A). Check the code before powering the motor.
- Final speed loop: Kp 20, Ki 2, Kd 1, feedforward 2.5 current units per rpm, friction feedforward 500 at low speed falling to 60 at high speed, feedback low-pass alpha 0.012 (about 83 ms).
- Position loop: outer gain 15 plus the derivative of the reference as speed feedforward. Limits are ±20 rad/s for the position loop and ±3000 current units (about 0.55 A) for the output.
- Measured speed tracking at ±100 rpm, 0.2 Hz: peaks match, with 10 to 15 rpm stick-slip error near zero speed. Position at ±60 degrees, 0.1 Hz: nearly overlapping, slight lag on the steepest part.
- Tuning finding: with Ki at 45 the speed overshot after zero crossings, and a single-digit Ki removed this. The step-by-step tuning section still starts from Kp 25 and Ki 150, which does not match the final values.
- The watchdog resets the chip after about 0.8 s if the 1 kHz task stops. Output also goes to zero after 100 ms without motor feedback. Holding KEY for over 1.5 s triggers a deliberate reset as a demonstration.
- Two fixes useful elsewhere: disable the unused USART3 and USART6 interrupts, which starved the main loop when pins floated, and set `hcan1.Init.AutoBusOff = ENABLE` so CAN recovers if the motor is powered late.
- The board's silkscreen labels do not match the STM32 port numbers: the 4-pin port marked UART2 is USART1, used here for plots. The 3-pin port marked UART1 is USART6.
- No license is stated. CMake collects sources from `Core/` and `Tasks/` at configure time, so rerun `cmake --preset Debug` after adding or removing files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
