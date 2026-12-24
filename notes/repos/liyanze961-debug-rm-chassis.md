# RM_Chassis: mecanum chassis firmware for the DJI Type A board (team not stated)

<!-- source: https://github.com/liyanze961-debug/RM_Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32CubeIDE firmware for a four-wheel mecanum chassis on the DJI Type A board, with M3508/C620 motors, DR16 remote, 500 Hz wheel speed loops and safety cutoffs. -->

STM32CubeIDE project that drives a four-wheel X-pattern mecanum chassis from a DR16 remote receiver, using a DJI Type A board and four M3508 motors. It covers driving and safety stops only; the README mentions no gimbal, shooter or referee system code. The author's team is not named.

[Repository](https://github.com/liyanze961-debug/RM_Chassis) · C · license: not stated · last change 2026-12-16

## What you need

- DJI RoboMaster Development Board Type A (STM32F427IIH6, 12 MHz crystal, 168 MHz clock)
- 4 x DJI M3508 motors with C620 ESCs on CAN1 (PD0 RX, PD1 TX, 1 Mbps)
- DJI DR16 receiver on USART1_RX (PB7), DBUS at 100000 bps, 8E1
- Matching DJI remote control (model not stated)
- 4 mecanum wheels in an X layout (rollers point to the chassis center seen from above)
- 24 V battery supply through XT30
- J-Link or ST-Link programmer on the SWD port
- STM32CubeIDE (version not stated)

## Build and run

1. Set the C620 IDs: 1 = right front, 2 = left front, 3 = left rear, 4 = right rear. Wire the ESCs to CAN1 and the DR16 to USART1_RX (PB7).
2. In STM32CubeIDE, use `File -> Import -> Existing Projects into Workspace` and select the project.
3. If needed, edit the macros under `USER CODE BEGIN PD` at the top of `Core/Src/main.c`: maximum speed, current limit, PID values, and `DIR_FORWARD`, `DIR_STRAFE`, `DIR_ROTATE`.
4. Click Build and check for 0 errors and 0 warnings.
5. Flash through the SWD port with a J-Link or ST-Link, then unplug the programmer.
6. Lift the wheels off the ground before connecting the 24 V battery for the first test.
7. Center the sticks and wait for green on with red off. Red alone means no remote, or sticks not centered at power-up. Green plus red means an ESC is offline, has a wrong ID, or a motor is too hot.
8. Drive: right stick up/down moves forward/backward, right stick left/right strafes, left stick left/right rotates in place.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/liyanze961-debug/RM_Chassis/blob/main/README.md) | Wiring table, features, LED codes, stick layout and build steps, in Chinese |
| `Core/Src/main.c` | Tuning macros at the top, under USER CODE BEGIN PD |
| [`Core/`](https://github.com/liyanze961-debug/RM_Chassis/tree/main/Core) | Application code |
| [`RM_Chassis.ioc`](https://github.com/liyanze961-debug/RM_Chassis/blob/main/RM_Chassis.ioc) | STM32CubeMX pin, clock and peripheral configuration |
| [`Drivers/`](https://github.com/liyanze961-debug/RM_Chassis/tree/main/Drivers) | Driver code folder; contents not listed |
| [`docs/`](https://github.com/liyanze961-debug/RM_Chassis/tree/main/docs) | DJI's manual for the Type A board (PDF, Chinese file name) |
| [`STM32F427IIHX_FLASH.ld`](https://github.com/liyanze961-debug/RM_Chassis/blob/main/STM32F427IIHX_FLASH.ld) | Linker script for running from flash |
| [`STM32F427IIHX_RAM.ld`](https://github.com/liyanze961-debug/RM_Chassis/blob/main/STM32F427IIHX_RAM.ld) | Linker script for running from RAM |

## Good to know

- Each wheel has its own PI speed loop at 500 Hz (2 ms period) with Kp = 5.0 and Ki = 0.05, an integral limit and conditional anti-windup. Expect to retune for a different robot weight or wheel.
- Acceleration and deceleration use separate ramps, so starts are gentle and stops are quicker. All four wheel speeds are scaled by the same ratio at the limit, so combined strafing and rotation keeps its direction.
- Stops and cutoffs: remote loss for 200 ms stops the robot; CAN feedback is checked per motor with a 200 ms timeout; a motor at 75 C or more loses power; a 300 ms independent watchdog runs and pauses at debug breakpoints.
- After power-up or remote reconnection, the sticks must be centered before the robot will drive. No switch is needed, so it works with remotes that lack switches.
- The serial DMA clears its own errors and resumes. CAN1 has AutoBusOff and AutoRetransmission enabled.
- The README mentions no referee system link, power limit or supercapacitor control. Check the code, and plan to add power limiting before using it in a match.
- The README gives no test results, robot weight, wheel size or top speed.
- No license is stated, so ask the author before reusing the code. The repository has 0 stars, and its creation and last change are both dated 2026-12-16.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
