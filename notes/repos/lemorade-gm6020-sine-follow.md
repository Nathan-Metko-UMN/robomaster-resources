# gm6020-sine-follow: GM6020 sine speed and position control on STM32F407

<!-- source: https://github.com/lemorade/gm6020-sine-follow -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: STM32F407 HAL demo that drives one GM6020 along sine speed or position curves over CAN, with PID gains, a feedback-loss watchdog, plots and CSV logs. -->

STM32 HAL demo by GitHub user lemorade that makes one GM6020 motor follow a sine speed or sine position curve over CAN, with a watchdog reset if feedback stops. It is a single-motor bench test, not robot firmware. Team and season are not stated.

[Repository](https://github.com/lemorade/gm6020-sine-follow) · C · license: not stated · last change 2026-10-18

## What you need

- STM32F407IGHx board (the source folder is named C_board_src)
- One GM6020 motor with its DIP switch set to ID 1
- 24 V supply for the motor
- CAN1 on PD0/PD1 at 1 Mbps
- STM32 HAL library and the CubeMX project `C_project.ioc`
- TIM6 interrupt at 1 kHz (prescaler 84-1, period 1000-1)
- IWDG with prescaler 64 and reload 400, about 0.8 s timeout

## Build and run

1. Add `ControlTask.cpp` to your build, in `Core/Src` or beside `Gm6020.cpp`. It works with the `Gm6020` and `Pid` files in `C_board_src/`.
2. Supply `main.h`, `can.h` and `iwdg.h` from your own CubeMX project.
3. In `HAL_TIM_PeriodElapsedCallback`, call `MainTask()` when the timer is TIM6. This is the 1 kHz control entry point.
4. In `HAL_CAN_RxFifo0MsgPendingCallback`, read the CAN1 message and pass standard frames to `CanFeedbackCallback(rx.StdId, data)`.
5. Enable the CAN receive interrupt: `HAL_NVIC_SetPriority(CAN1_RX0_IRQn, 5, 0)` and `HAL_NVIC_EnableIRQ(CAN1_RX0_IRQn)`.
6. Call `ControlTaskInit()` once in `main.c`, after all `MX_XXX_Init()` calls and before `while(1)`.
7. Set frequency, amplitudes and PID gains at the top of `ControlTask.cpp` (lines 18 to 48). `g_mode` selects the power-on mode. Start tuning at 3 to 5 rad/s.
8. Optional at run time: `CtrlSetMode(CTRL_MODE_VEL)` or `CtrlSetMode(CTRL_MODE_POS)` to switch mode, and `CtrlSetSine(0.2f, 10.0f)` to set frequency in Hz and amplitude.

## Where things are

| Path | What is there |
|---|---|
| `C_board_src/ControlTask.cpp` | Sine following, tunable parameters and watchdog protection; start here |
| `C_board_src/ControlTask.h` | Control task interface and the mode enum |
| `C_board_src/Gm6020.h, Gm6020.cpp` | GM6020 CAN protocol wrapper: angle, speed, current, temperature |
| `C_board_src/Pid.h, Pid.cpp` | Positional PID with output limit and anti-windup |
| [`C_project.ioc`](https://github.com/lemorade/gm6020-sine-follow/blob/main/C_project.ioc) | CubeMX project file |
| [`docs/`](https://github.com/lemorade/gm6020-sine-follow/tree/main/docs) | Plots of measured waveforms from 1 kHz data |
| [`results/`](https://github.com/lemorade/gm6020-sine-follow/tree/main/results) | Raw CSV logs: time, target, actual, error |
| [`build.ps1`](https://github.com/lemorade/gm6020-sine-follow/blob/main/build.ps1) | PowerShell script, probably for building; the README does not explain it |

## Good to know

- Position mode is cascaded: position PID (8.0, 0, 0.35) outputs a target speed limited to +/-6 rad/s, and the speed PID (200, 5000, 0) drives the motor in voltage mode, command range +/-30000. Commands beyond +/-25000 saturate.
- No-load results at 24 V, 0.2 Hz. Speed: target 95.5 rpm, measured amplitude 108.5 rpm, RMS error 13.4 rpm, maximum 31.1 rpm. Position: target 57.3 degrees, measured 59.3, RMS error 6.8, maximum 10.4.
- All tests were unloaded and at 0.2 Hz, and the logs skip the first 10 s after power-on. Expect to retune for a real gimbal or other load.
- Tuning table for speed: Kp 500 with Ki 30 reached only 51% of target amplitude; raising Ki to 5000 fixed the tracking. Kp 200 with Ki 5000 had the lowest error. Kp 3000 made the motor shake violently.
- The author blames most of the speed error on feedback resolution, since the GM6020 reports whole rpm. The speed amplitude still overshoots its target by about 14%.
- If CAN feedback is missing for more than 100 ms, output goes to zero and the watchdog is no longer refreshed, so the MCU resets about 0.8 s later.
- `MX_CAN1_Init()` alone does not enable the CAN receive interrupt. Without the NVIC calls, frames stay in the FIFO and the code never gets motor feedback.
- PA4, PB0, PB14 and PB15 are declared as GPIO outputs in the `.ioc` file and must also be initialized in code.
- The README gives no toolchain, build command or flashing steps. No license is stated. The repository was created and last changed on 2026-10-18.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
