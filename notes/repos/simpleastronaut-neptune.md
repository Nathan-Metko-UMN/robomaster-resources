# Neptune: mecanum chassis firmware for the DJI A board (STM32F427), team not stated

<!-- source: https://github.com/SimpleAstronaut/Neptune -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F427 A board firmware project for a four-wheel mecanum chassis, with a README explaining DR16 decoding, IMU fusion, wheel speed math and PID. -->

C firmware project for a chassis with four mecanum wheels, driven from a DT7 remote, with stop, omnidirectional and spinning modes. By GitHub user SimpleAstronaut; no team or robot class is given. The README reads as a design plan built on DJI's RoboRTS-Firmware, and does not say which parts work.

[Repository](https://github.com/SimpleAstronaut/Neptune) · C · license: GPL-3.0 · last change 2024-12-15

## What you need

- DJI A board, main controller STM32F427IIH
- DT7 remote and DR16 receiver, 2.4 GHz, DBUS on USART1_RX (PB7)
- Onboard MPU6500 IMU and IST8310 magnetometer, read over SPI with DMA
- Chassis with four mecanum wheels
- Motors and ESCs not confirmed: the author guesses M3508 with C620 or C610
- STM32 HAL library; STM32CubeMX for `Neptune.ioc`
- Keil MDK-ARM for the project in `MDK-ARM/`

## Build and run

1. The README has no build or flash steps. The file list shows a Keil project folder, `MDK-ARM/`, and a CubeMX pin and clock configuration, `Neptune.ioc`.
2. Before power-on, set both remote switches S1 and S2 up. The robot is meant to start in stop mode, with all outputs off and only the switches read.
3. Move S1 and S2 both down for omnidirectional mode: channels 2 and 3 translate the chassis, channel 0 rotates it (right is clockwise, left is counterclockwise).
4. Set S1 up and S2 down for spinning mode: the chassis rotates at a constant rate, channels 2 and 3 translate it, and channel 0 adjusts the forward direction.
5. Push S1 and S2 both up to return to stop mode.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SimpleAstronaut/Neptune/blob/master/README.md) | Hardware list, control modes, and explained code for remote decoding, IMU, wheel speeds and PID |
| Mecanum chassis plan (.md, Chinese filename) | Second document at the top level, titled as the mecanum chassis plan; contents not checked |
| Program architecture (.png and .xmind, Chinese filenames) | Program architecture diagram, which README section 4 refers to |
| [`Neptune.xmind`](https://github.com/SimpleAstronaut/Neptune/blob/master/Neptune.xmind) | Mind map in XMind format; contents not checked |
| [`Neptune.ioc`](https://github.com/SimpleAstronaut/Neptune/blob/master/Neptune.ioc) | STM32CubeMX configuration: check pins and peripherals here |
| [`MDK-ARM/`](https://github.com/SimpleAstronaut/Neptune/tree/master/MDK-ARM) | Keil project folder |
| [`Core/`](https://github.com/SimpleAstronaut/Neptune/tree/master/Core) | Application source folder in the CubeMX layout; contents not listed |
| [`Drivers/`](https://github.com/SimpleAstronaut/Neptune/tree/master/Drivers) | Driver library folder in the CubeMX layout; contents not listed |
| [`LICENSE`](https://github.com/SimpleAstronaut/Neptune/blob/master/LICENSE) | GPL-3.0 text |

## Good to know

- Much of the README code is quoted from DJI's official code, with RoboRTS-Firmware linked for DR16 decoding, PID and motor output. Whether the same code is in `Core/` cannot be told from the README.
- Remote decoding: DMA with the UART idle interrupt. A frame counts as valid at 18 bytes, stick values within 5 of center become 0, and any stick value beyond 660 clears the whole frame.
- Attitude uses a Mahony filter with accelerometer and gyroscope only. The magnetometer is left out because its readings had heavy interference.
- The README reports very small drift with the board at rest for about 10 minutes, with no figures. That passage appears to describe the writer's earlier project, not a test of this chassis.
- Motor control plan: mecanum math gives each wheel's target rpm, all four are scaled down together if one exceeds the limit, then a position-form PID computes motor current.
- The README gives no PID gains, wheel dimensions or speed limits. For another robot, set wheelbase, track width, wheel perimeter, reduction ratio and speed limits for the mecanum math.
- README typos: USART1_RX is PB7 in two places but PB8 (the IMU interrupt pin) in section 3.1, so check `Neptune.ioc`. The sample call `HAL_UARTEx_ReeiveToIdle_DMA` should read `HAL_UARTEx_ReceiveToIdle_DMA`.
- The README does not mention power limit control, a supercapacitor, the referee system or a gimbal.
- License is GPL-3.0. The repository was created 2024-12-13 and last changed 2024-12-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
