# RM_Balancing_Car: two-wheel balancing car firmware for STM32F407 (team not stated)

<!-- source: https://github.com/Na1ki/RM_Balancing_Car -->
<!-- section: embedded/balance-control -->
<!-- about: Keil firmware for a small two-wheel balancing car with STM32F407, two M3508 motors, BMI088 IMU, three cascaded PID loops and live serial tuning. -->

Keil firmware by GitHub user Na1ki for a small two-wheel self-balancing car built from RoboMaster parts. It balances, drives and turns by DT7 remote (DR16 receiver), and supports live PID tuning over serial. The README describes no gimbal, shooter or referee system, so it is a learning project, not a full balancing infantry.

[Repository](https://github.com/Na1ki/RM_Balancing_Car) · license: MIT (application layer only, stated in README; no license file) · last change 2026-02-24

## What you need

- STM32F407 board: DJI Development Board Type C or equivalent
- 2x M3508 motors with C620 ESCs on CAN1: ID 1 right wheel, ID 2 left wheel
- BMI088 IMU on SPI1
- DT7 remote with DR16 receiver on USART3 (SBUS)
- 24 V power supply
- ST-Link programmer
- Keil MDK (version not stated)
- PC with VOFA or a serial tuner on USART1 at 115200 baud, for tuning

## Build and run

1. Wire the parts as described in `docs/hardware.md`.
2. Open `MDK-ARM/remote_control.uvprojx` in Keil MDK.
3. Press `F7` to build, then `F8` to flash through ST-Link.
4. Turn on logic power first, then motor power. Hold the car upright by hand while it initializes.
5. Move remote switch S1 to the down position to enter control mode, then let go. S1 up or middle stops the car and clears the PID state.
6. Drive with the right stick: up/down (`ch[1]`) for forward/backward, left/right (`ch[0]`) for differential turning.
7. To tune, connect VOFA or a serial tuner to USART1 at 115200 baud and change PID values live. Follow the order in `docs/tuning.md`.
8. Copy the final gains into the `_param[]` array in `applications/Motor_Task.c`, then rebuild and flash.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Na1ki/RM_Balancing_Car/blob/master/README.md) | Overview, parts list, quick start and remote control mapping (Chinese) |
| `docs/hardware.md` | Wiring details and hardware configuration |
| `docs/tuning.md` | PID tuning order and meaning of each parameter |
| `applications/app_config.h` | Adjustable macros: control period, filter coefficients, protection thresholds, current limits, remote mapping |
| `applications/Motor_Task.c` | Holds the `_param[]` array where final PID gains are stored |
| [`MDK-ARM/`](https://github.com/Na1ki/RM_Balancing_Car/tree/master/MDK-ARM) | Keil project, including `remote_control.uvprojx` |
| [`remote_control.ioc`](https://github.com/Na1ki/RM_Balancing_Car/blob/master/remote_control.ioc) | STM32CubeMX project file for pins and peripherals |
| [`bsp/`](https://github.com/Na1ki/RM_Balancing_Car/tree/master/bsp) | Board support code, derived from DJI's Type C board examples |
| [`component/`](https://github.com/Na1ki/RM_Balancing_Car/tree/master/component) | Shared component code; contents not listed in the README |
| [`Src/`](https://github.com/Na1ki/RM_Balancing_Car/tree/master/Src) | Source folder beside `Inc/`; contents not described in the README |

## Good to know

- Control is three cascaded PID loops: a velocity loop that stops the car rolling away, then an upright angle loop, then a wheel speed loop that outputs motor current.
- TIM6 interrupts every 1 ms and a software counter divides this down, so the control loop runs every 10 ms (100 Hz).
- Fall protection: if pitch exceeds 45 degrees either way, motor output goes to zero and locks. To reset, move S1 out of the down position, stand the car up, then move S1 back down.
- The remote stick dead zone is 20 raw counts. Scaling factors are in `applications/app_config.h`.
- Gains changed over serial must be copied into the source to become the firmware defaults. A car with different mass, height or wheels will need retuning.
- The README gives no measured results, wheel size, mass, battery model, mechanical drawings or CAD link.
- The README says the application code is MIT, but no license is detected on GitHub. The PID controller, BMI088 driver and BSP code come from DJI's Development Board C Examples; check the third-party notices in the file headers.
- The repository was created and last changed on 2026-02-24, so it shows no later maintenance. No team or season is named.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
