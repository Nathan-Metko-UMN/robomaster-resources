# RM_LIB: STM32 HAL C library for RoboMaster motors, CAN, PID, filters and remote control

<!-- source: https://github.com/LX050724/RM_LIB -->
<!-- section: embedded/drivers -->
<!-- about: STM32 HAL C library with CAN drivers for six RoboMaster motor types, chassis mixing, PID, Kalman and IIR filters, remote control parsing and watchdogs; last changed in 2022. -->

C library of reusable embedded control modules for RoboMaster robots, by GitHub user LX050724 (team not stated). It covers CAN motor feedback and commands, chassis speed mixing, PID, filters, ramps, remote control parsing, software watchdogs and a queue. It is a set of modules, not complete robot firmware.

[Repository](https://github.com/LX050724/RM_LIB) · C · license: GPL-3.0 · last change 2022-05-09

## What you need

- STM32 main controller with CAN; exact board not stated (DSP instructions are for Cortex-M4)
- STM32 HAL library newer than 1.19.0; 1.24.x recommended
- Motors with a parser: RM3508, M2006, GM6020, RM3510, GM3510, RM6623
- CMSIS DSP library, for the second-order Kalman filter
- FreeRTOS (optional)
- MATLAB Filter Designer (`fdatool`), to generate IIR filter coefficients

## Build and run

1. Add the library sources from `Robot/` to an existing STM32 HAL project. The README gives no steps for this part.
2. Define the global macro `__USE_RTOS` if you use FreeRTOS. It controls CAN critical sections and which memory allocation functions the Butterworth filter uses.
3. Define `CAN2_SUPPORT` to enable the CAN2 versions of the variables and functions.
4. To use watchdogs, define `WatchDoglength` as an integer no smaller than the number of watchdogs you create. Set each timeout in milliseconds with `WatchDog_Init`, then call `Feed_Dog`.
5. For DSP on Cortex-M4, define `ARM_MATH_CM4` and `__TARGET_FPU_VFP`, add include path `Drivers\CMSIS\DSP\Include`, and add `Drivers\CMSIS\Lib\ARM\arm_cortexM4lf_math.lib` to the sources.
6. Call `CanFilter_Init(hcan)` to set an accept-all CAN filter, pass received frames to the matching function such as `RM3508_Receive`, and send commands with `MotorSend(can, STD_ID, Data)`.
7. For the remote control, pass each received serial frame to `Remote_Rx`. The library already defines the data structure `RC_CtrlData`, so do not define it again.
8. Override the weak functions you need: `PID_Expect` (chassis mixing), `Get_TimerTick` (ramp clock), `RemoteControlProcess`, `MouseKeyControlProcess` and `STOPControlProcess`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LX050724/RM_LIB/blob/master/README.md) | Module and function reference in Chinese; the author no longer updates it |
| [`Robot/`](https://github.com/LX050724/RM_LIB/tree/master/Robot) | The only source folder at the top level; its contents were not listed for this note |
| [`Doxyfile`](https://github.com/LX050724/RM_LIB/blob/master/Doxyfile) | Doxygen configuration for generating the API documentation |
| [`head.html`](https://github.com/LX050724/RM_LIB/blob/master/head.html) | HTML file at the top level, probably the Doxygen page header |
| [`LICENSE`](https://github.com/LX050724/RM_LIB/blob/master/LICENSE) | GPL-3.0 license text |

## Good to know

- The README is frozen and sends readers to the Doxygen site: https://www.kdrobot.top/document/RM_LIB/html/index.html. This note did not check whether the site is still online.
- The last change was on 2022-05-09. The README mentions no newer motors, supercapacitor support or referee system parsing.
- No example project, wiring, CAN ID table, PID gains or test results are described, so you must supply the integration and tuning.
- The default chassis mixing outputs four motor speeds from forward, sideways and rotation inputs. The README does not name the wheel type. Override `PID_Expect` for a different chassis.
- Three PID types are included: positional with an integral limit, positional with a Smith predictor (also takes the real speed), and incremental.
- RM3508 power is estimated from current and speed with a fitted formula. You set its four coefficients with `RM3508_SetPowerCOF`; the README gives no values.
- The IIR filter is hardware independent but only accepts second-order sections (Direct Form II) exported from MATLAB. Call `IIRFilterDelete` when finished to free its memory.
- Watchdog structures must be global variables, not local ones. Queues allocate memory, so call `RMQueueDelete` before dropping a queue or the memory leaks.
- License is GPL-3.0: if you distribute firmware that includes this code, the GPL source-sharing terms apply.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
