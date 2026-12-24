# ros2-control-dmboard: RT-Thread BSP and robot code for the RoboMaster C board

<!-- source: https://github.com/Arcueid-creater/ros2-control-dmboard -->
<!-- section: embedded/frameworks -->
<!-- about: RT-Thread board support package for DJI's type C board (STM32F407) with Keil, IAR and GCC support, plus undocumented RoboMaster robot code in src. -->

RT-Thread board support package for DJI's type C board (STM32F407), with RoboMaster robot code in `src/`. The README covers only the board support; it does not say which robot the code runs, how complete it is, or which team or season it belongs to.

[Repository](https://github.com/Arcueid-creater/ros2-control-dmboard) · C · license: not stated · last change 2026-04-16

## What you need

- RoboMaster type C board: STM32F407IGH6TR, 168 MHz, 1024 KB flash, 192 KB RAM (64 KB of it CCM)
- ST-Link, J-Link or DAPLink on the MX1.25 4-pin SWD port
- Keil MDK5 or IAR; GCC is also supported
- RT-Thread (sample boot log shows 4.1.1)
- RT-Thread ENV tool, for `menuconfig`, `pkgs` and `scons`
- Serial terminal at 115200-8-1-N
- Power: 3.3 V through the debug port, micro USB, or XT30

## Build and run

1. Connect the debugger to the MX1.25 4-pin port and power the board by the debug port's 3.3 V, micro USB or XT30. The board has no power LED.
2. Open `project.uvprojx` in Keil MDK5, build, and download. The project is set to use ST-Link by default.
3. Check that the onboard LED blinks blue.
4. Connect a serial terminal at 115200-8-1-N to the 4-pin port marked UART2 on the case (it is UART1 in software). Reset the board and look for the RT-Thread banner and the `msh >` prompt.
5. To enable more peripherals, open the ENV tool in the repository root, run `menuconfig`, save and exit.
6. Run `pkgs --update` to update the software packages.
7. Regenerate the project with `scons --target=mdk5` (`mdk4` and `iar` are the other listed targets).
8. Optional: SCons can also generate CMake files for developing in CLion. The README recommends this and links a Chinese guide.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Arcueid-creater/ros2-control-dmboard/blob/master/README.md) | Board resources, peripheral support table, and build and flash steps (Chinese) |
| [`src/`](https://github.com/Arcueid-creater/ros2-control-dmboard/tree/master/src) | RoboMaster robot code; the README does not describe its contents |
| [`applications/`](https://github.com/Arcueid-creater/ros2-control-dmboard/tree/master/applications) | Application folder of the board support package; not described in the README |
| [`board/`](https://github.com/Arcueid-creater/ros2-control-dmboard/tree/master/board) | Board-level folder; not described in the README |
| [`libraries/`](https://github.com/Arcueid-creater/ros2-control-dmboard/tree/master/libraries) | Libraries folder; not described in the README |
| [`rt-thread/`](https://github.com/Arcueid-creater/ros2-control-dmboard/tree/master/rt-thread) | RT-Thread folder kept inside the repository |
| [`Kconfig`](https://github.com/Arcueid-creater/ros2-control-dmboard/blob/master/Kconfig) | Option definitions for `menuconfig` |
| [`rtconfig.h`](https://github.com/Arcueid-creater/ros2-control-dmboard/blob/master/rtconfig.h) | RT-Thread configuration header |
| [`rtconfig.py`](https://github.com/Arcueid-creater/ros2-control-dmboard/blob/master/rtconfig.py) | Configuration script for the SCons build |
| [`project.uvprojx`](https://github.com/Arcueid-creater/ros2-control-dmboard/blob/master/project.uvprojx) | Keil MDK5 project, the README's starting point |
| [`project.eww`](https://github.com/Arcueid-creater/ros2-control-dmboard/blob/master/project.eww) | IAR workspace |
| [`A_stm32f4_daplink.cfg`](https://github.com/Arcueid-creater/ros2-control-dmboard/blob/master/A_stm32f4_daplink.cfg) | Debugger configuration, DAPLink by its name; other `.cfg` files sit beside it |

## Good to know

- The README lists the onboard BMI088 IMU and IST8310 magnetometer as not yet supported. It notes that a software package exists for the BMI088. Whether `src/` has its own drivers is not stated.
- Listed as supported: GPIO, UART1 (FinSH console), UART3 (DBUS), UART6, CAN1, CAN2, SPI2, software I2C (SDA PF0, SCL PF1), and PWM on TIM1 CH1 to CH4, TIM4 CH3, TIM5 CH1 to CH3 and TIM8 CH1 to CH3.
- Listed pins: red LED PH12, green LED PH11, blue LED PH11, key PA0, battery voltage ADC PF10. Green and blue share a pin in the README, which looks like a typo, so check the board manual it links.
- The README says only GPIO and UART1 are on by default and the rest is enabled through ENV. The committed configuration may differ, so check `.config` and `rtconfig.h`.
- CAN, the 5 V servo supply and the IMU heater need XT30 or USB power. Debug port power alone is not enough for them.
- The README credits Hunan University's `HNUYueLuRM/basic_framework` as its main reference and jokes that both sides are "HNU", but it does not name its own team. Compare the two before choosing this one.
- The name mentions ROS 2 control and a "dmboard", but the README explains neither and gives no ROS 2 setup or onboard computer protocol.
- The README does not document motors, robot type, control parameters, wiring or test results. Adapting `src/` to another robot means reading the code.
- No license is stated. The repository was created 2026-04-08 and last changed 2026-04-16.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
