# Wheel-Robot (BYSJ-demo): two-wheeled self-balancing robot firmware for RoboMaster Board A

<!-- source: https://github.com/Yyz0305/Wheel-Robot -->
<!-- section: embedded/balance-control -->
<!-- about: STM32F427 firmware for RoboMaster Board A that balances a two-wheeled robot on two Damiao DM-H3510 motors using PID and a Kalman filter; no driving or remote control yet. -->

STM32F427 firmware that balances a small two-wheeled robot on two Damiao DM-H3510 hub motors with a PID loop and a Kalman-filtered onboard IMU. It only balances: driving, steering and remote control are still planned, and PID tuning is unfinished. Author's team is not stated.

[Repository](https://github.com/Yyz0305/Wheel-Robot) · C · license: MIT (README badge only, no license file) · last change 2026-11-02

## What you need

- RoboMaster Board A (STM32F427IIH6, 180 MHz)
- 2x Damiao DM-H3510 hub motors, 24 V, 0.45 N·m peak, CAN IDs 1 (left) and 2 (right)
- Onboard IMU, MPU6500 or ICM-20602, on SPI5
- 24 V lithium battery
- 2x MG996R servos on TIM5 PWM, listed for steering or auxiliary mechanism
- ESP32-DevKitC V4 for an Xbox gamepad (reserved interface, not integrated)
- ST-Link or DAP-Link programmer (SWD)
- Keil MDK-ARM v5 with ARMCLANG v6.23
- STM32Cube HAL (included in `Drivers/`)

## Build and run

1. Wire both motors to CAN1 on Board A (PD0/PD1) without swapping CANH and CANL, share ground, and switch on the motors' built-in 120 ohm termination.
2. Power the motors from 24 V; power the board by USB or battery.
3. Open `MDK-ARM/BYSJ-demo.uvprojx` in Keil and build, or from `MDK-ARM` run `UV4.exe -b "BYSJ-demo.uvprojx" -j0 -o "build.log"` using your own Keil path.
4. Flash `MDK-ARM/BYSJ-demo/BYSJ-demo.hex` over SWD with ST-Link or DAP-Link.
5. Prop the robot up with wheels off the ground, power on, and wait for IMU calibration: the LED goes from fast to slow blinking.
6. Tilt the body by hand and check that the motors respond in the correct direction. Torque is held at zero for the first 3 s.
7. Read debug output on USART3 at 921600 baud: `p` pitch (mdeg), `r` pitch rate (mdeg/s), `t` torque (mN·m), `a` balance active (1 or 0).
8. Test on the ground and change one gain at a time: raise KD for large swings, KP for slow response, KI for a steady offset.

## Where things are

| Path | What is there |
|---|---|
| `Core/Src/main.c` | Main program: IMU reading, Kalman filter, PID and motor control in one file |
| `docs/TUNING_GUIDE.md` | PID tuning guide |
| `docs/HARDWARE.md` | Hardware details |
| `docs/SOFTWARE.md` | Software details |
| [`BYSJ-demo.ioc`](https://github.com/Yyz0305/Wheel-Robot/blob/main/BYSJ-demo.ioc) | CubeMX project with pin and peripheral setup |
| `MDK-ARM/BYSJ-demo.uvprojx` | Keil project file |
| `Core/Inc/` | Header files |
| [`Drivers/`](https://github.com/Yyz0305/Wheel-Robot/tree/main/Drivers) | CMSIS and STM32F4 HAL drivers |
| [`README.md`](https://github.com/Yyz0305/Wheel-Robot/blob/main/README.md) | Overview with some English, pin table, gains and fault codes |

## Good to know

- Control is a single pitch PID at about 500 Hz. Typical gains: KP 0.02 N·m/deg, KI 0.003 N·m/(deg·s), KD 0.012 N·m/(deg/s). Expect to retune them for another robot.
- Motors run in Damiao MIT mode as torque sources: kp 0, kd 0.05, with the PID output sent as feedforward torque.
- Check the KD sign before reuse: the README formula subtracts KD × pitch rate, but its note says the rate term pushes in the direction of the fall. Confirm against `main.c` and your motor directions.
- Safety: zero torque beyond ±55 deg pitch or on IMU failure, torque clamp at ±0.45 N·m, integral limit ±2.0, and output below 0.005 N·m set to zero.
- Stated performance: about 0.5 deg angle accuracy after filtering, ±25 deg working range, CAN delay under 1 ms. Steady-state angle variation is still TBD, and no test data is shown in the README.
- Not implemented: speed loop, differential steering, Xbox control through ESP32, LQR, and a PC tuning program. Mechanical improvements are also in progress.
- CAN1 must use PD0/PD1; the README warns that PB8/PB9 conflict with other functions.
- Red LED (PE11) fault blinks: 4 CAN filter, 5 CAN start, 6 CAN RX notification, 7 no CAN acknowledge, 8 CAN RX line low, 9 sending works but no motor feedback.
- The README says MIT License, but no license file is listed and GitHub shows none. No CAD files are listed or mentioned.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
