# Tianbot nue-Infantry-lower: infantry chassis and gimbal firmware for the Type C board

<!-- source: https://github.com/tianbot/nue-Infantry-lower -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 Type C board firmware for a mecanum infantry robot, with a jumper-selected chassis or gimbal role, remote and full PC control, and English docs. -->

STM32F407 C firmware for a mecanum-wheel infantry robot, published under the tianbot GitHub account. One code base runs the chassis or the gimbal and shooter, by remote control or fully from an onboard computer over USB. The board sends sensor feedback, device status and all referee system data to the computer.

[Repository](https://github.com/tianbot/nue-Infantry-lower) · C · license: see repository · last change 2026-12-08

## What you need

- RoboMaster Development Board Type C, international version (STM32F407IGHx, configured for 180 MHz)
- CAN motor ESCs and a CAN gyroscope module
- Snail friction wheel motors (PWM)
- 4 mecanum wheels in O-type mounting
- Remote controller with left and right switches
- Onboard computer with its driver for automatic mode, linked by USB virtual serial port
- MDK-ARM V5, or arm-none-eabi with make and cmake
- STM32Cube FW_F4 V1.24.0
- FreeRTOS 10.0.0 with CMSIS-RTOS 1.02

## Build and run

1. Install MDK-ARM V5, or install make, cmake and arm-none-eabi and set the environment variables.
2. For the 2019 robot body, enable the `ICRA2019` macro in `appcfg.h`. It sets wheel track, wheelbase, gimbal axis directions and other parameters.
3. Build from the Keil files in `MDK-ARM/`, or with the GNU toolchain. `build.bat` and `build-debug.bat` are in the root, but the README does not explain them.
4. Set the role with the jumper cap on the Type C board: fitted means chassis, removed means gimbal.
5. Before power-on, check that no projectile has passed the shooter's trigger switch. If one has, hold one friction wheel and turn the other by hand. Otherwise the motors may not start and the wheels wear.
6. Put the chassis on level ground and keep it still. Gyro calibration runs on first flash, after the parameter area is cleared, or on a short press of the white button. The gimbal board then finds its angles from the hard stops.
7. Manual control: right switch up makes the chassis follow the gimbal, middle makes the gimbal follow the chassis. Left switch up toggles the friction wheels, down fires single or continuous shots.
8. Automatic control: right switch down. Left switch up runs the friction wheels, middle stops them, and the PC controls the rest. Left switch down allows single shots only.

## Where things are

| Path | What is there |
|---|---|
| `doc/en/readme.md` | English version of the README; start here |
| `doc/en/protocol.md` | English protocol document |
| [`application/`](https://github.com/tianbot/nue-Infantry-lower/tree/main/application) | Application tasks, including system tasks; holds all robot logic |
| [`bsp/`](https://github.com/tianbot/nue-Infantry-lower/tree/main/bsp) | Board support package for the Type C board |
| [`components/`](https://github.com/tianbot/nue-Infantry-lower/tree/main/components) | General robot modules: command line, drivers and system components |
| [`MDK-ARM/`](https://github.com/tianbot/nue-Infantry-lower/tree/main/MDK-ARM) | Files for the Keil armcc toolchain |
| [`CMakeLists.txt`](https://github.com/tianbot/nue-Infantry-lower/blob/main/CMakeLists.txt) | CMake build file |
| [`tools/`](https://github.com/tianbot/nue-Infantry-lower/tree/main/tools) | CMake GNU toolchain support |
| [`user manual.xlsx`](https://github.com/tianbot/nue-Infantry-lower/blob/main/user%20manual.xlsx) | Spreadsheet titled user manual; the README does not describe it |
| [`license.txt`](https://github.com/tianbot/nue-Infantry-lower/blob/main/license.txt) | License text; read before reuse |

## Good to know

- Motor offline handling can be bypassed only with the right switch down and the chassis board connected to an onboard computer that is running the driver.
- When Snail motor initialization fails, the motor tone falls in the gyro response range and upsets gimbal control. The README suggests a band-stop filter on gyro data, which this version does not include.
- After a single shot in automatic mode, return the left switch to the middle. Otherwise, switching back to manual mode starts continuous fire at once.
- Beep counts show the offline motor, highest priority first: 1 front right, 2 front left, 3 rear left, 4 rear right wheel, 5 gimbal yaw, 6 gimbal pitch, 7 feeder wheel.
- A steady red light means the remote is offline and all actuators are disabled. A steady blue light in automatic mode means no heartbeat from the onboard computer.
- If the robot does not respond and gives no light or sound alarm, check for a loose jumper cap.
- Chassis and gimbal tasks have the highest priority and must not be blocked or preempted. Tasks that do not need precise timing use software timers, whose accuracy depends on scheduling.
- The unlicensed Keil toolchain builds firmware of at most 20 KB, per the README. The GNU toolchain is the listed alternative.
- The README gives no flashing steps, exact build commands, motor or ESC models other than Snail, test results or tuning guide. GitHub does not recognize the license as a standard one.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
