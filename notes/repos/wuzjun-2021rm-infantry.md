# 2021RM_Infantry: STM32F427 mecanum infantry firmware, Yelang (Wild Wolf), 2021

<!-- source: https://github.com/wuzjun/2021RM_Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: 2021 infantry firmware in C for STM32F427 with mecanum chassis modes, gyro-based gimbal control, Kalman-filtered auto-aim, feeder jam clearing and OLED fault display. -->

Embedded C firmware for a 2021 season infantry robot by team Yelang (Wild Wolf), Guangzhou College of South China University of Technology. It covers the mecanum chassis, gimbal, shooter and device fault detection. The team lists power control, gimbal response and operator controls as areas still to improve.

[Repository](https://github.com/wuzjun/2021RM_Infantry) · C · wild wolf (Guangzhou City University of Technology) · 2021 · license: Exchange between RoboMaster teams only, no commercial use · last change 2021-08-26

## What you need

- STM32F427 main controller (exact board not stated)
- Mecanum wheel chassis
- Gyroscope for two-axis gimbal feedback (model not stated)
- OLED display for device status
- Keil5 (MDK-ARM)
- VSCode as editor
- Windows 10
- STM32 HAL drivers and FreeRTOS (folders included in the repository)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wuzjun/2021RM_Infantry/blob/master/README.md) | Feature table, folder list, system and software diagrams (Chinese) |
| [`Tasks/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/Tasks) | User tasks |
| [`Apps/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/Apps) | User control layer |
| [`Algorithm/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/Algorithm) | Algorithm layer |
| [`Devices/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/Devices) | External device layer |
| [`BSP/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/BSP) | User-defined peripheral layer |
| [`Src/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/Src) | Main function and interrupt source files |
| [`Inc/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/Inc) | Headers for the main function and interrupts |
| [`USER/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/USER) | User header files |
| [`MDK-ARM/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/MDK-ARM) | Keil project and build files |
| [`HAL_Code_Frame.ioc`](https://github.com/wuzjun/2021RM_Infantry/blob/master/HAL_Code_Frame.ioc) | STM32CubeMX project file; open it to check the pin and peripheral setup |
| [`Middlewares/`](https://github.com/wuzjun/2021RM_Infantry/tree/master/Middlewares) | FreeRTOS |

## Good to know

- The README gives no build, flash or configuration steps; it only says the code is compiled as C/C++. The Keil project is in `MDK-ARM/`.
- Chassis modes: follow, reverse follow, continuous spinning, and a waist-twist mode, all on top of omnidirectional mecanum motion.
- Both gimbal axes use gyroscope closed-loop control by preference. Auto-aim support covers tracking armor plates and activating the power rune.
- A first-order Kalman filter is used against low-frequency jitter, based on open-source forum posts. Auto-aim uses a second-order Kalman filter combined with prediction.
- The shooter code clears jams by reversing the feeder wheel motor.
- A detection program checks whether all devices are working and shows the result on an OLED to speed up fault finding.
- The team says chassis power control still wastes power, gimbal response and stability can improve, and keyboard and mouse control needs fewer operator errors and better semi-automatic functions.
- Motor models, wiring, tuning values and the onboard computer protocol are not given in the README. Results appear only as pictures, with no figures in the text.
- No license is stated. The repository was created and last changed on 2021-08-26, so no later updates are shown.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
