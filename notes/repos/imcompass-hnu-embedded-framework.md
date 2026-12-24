# HNU Embedded Framework: RT-Thread firmware for the DJI Type C board (STM32F407)

<!-- source: https://github.com/ImCompass/HNU_Embedded_Framework -->
<!-- section: embedded/frameworks -->
<!-- about: RT-Thread 4.1.1 board support and RoboMaster code for the DJI Type C board (STM32F407), with Keil and IAR projects; the README does not explain the robot code. -->

RT-Thread 4.1.1 board support package for the RoboMaster Type C board, with RoboMaster robot code in `src/`. The README documents only the board support: wiring, flashing and configuration. It does not say which robot type the code runs on or how complete it is.

[Repository](https://github.com/ImCompass/HNU_Embedded_Framework) · C · 2024 · license: not stated · last change 2026-12-06

## What you need

- RoboMaster Development Board Type C (STM32F407IGH6TR, 168 MHz, 1024 KB flash, 192 KB RAM)
- ST-Link, J-Link or DAPLink debug probe, connected by SWD to the MX1.25 4-pin port
- Keil MDK5, IAR or a GCC toolchain
- RT-Thread ENV tool (`menuconfig`, `pkgs`, `scons`) to change the configuration
- RT-Thread 4.1.1 (version shown in the README boot log; an `rt-thread/` folder is in the repository)
- Serial terminal such as MobaXterm or Xshell, 115200 baud, 8-1-N
- XT30 or USB power for CAN, the 5 V servo supply and the IMU heater circuit

## Build and run

1. Connect the debug probe to the MX1.25 4-pin debug port. Power the board from the probe's 3.3 V, micro USB or XT30. The board has no power indicator LED.
2. Open `project.uvprojx` in Keil MDK5, build, and click download. The project is set to flash with ST-Link by default.
3. Check that the blue LED blinks periodically after flashing.
4. Open a serial terminal at 115200-8-1-N on UART1, which is the 4-pin port labeled UART2 on the case. Reset the board to see the RT-Thread banner and the `msh >` prompt.
5. To enable more peripherals, open the ENV tool in the repository root, run `menuconfig`, then save and exit.
6. Run `pkgs --update` to update the software packages.
7. Regenerate the project with `scons --target=mdk5` (or `mdk4` or `iar`), then build and flash again.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/README.md) | Board description, peripheral table, flashing and configuration steps (Chinese) |
| [`src/`](https://github.com/ImCompass/HNU_Embedded_Framework/tree/111/src) | RoboMaster-specific code, according to the README |
| [`applications/`](https://github.com/ImCompass/HNU_Embedded_Framework/tree/111/applications) | Application folder; contents not described in the README |
| [`board/`](https://github.com/ImCompass/HNU_Embedded_Framework/tree/111/board) | Board folder; contents not described in the README |
| [`project.uvprojx`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/project.uvprojx) | Keil MDK5 project, the build route the README explains |
| [`project.eww`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/project.eww) | IAR workspace |
| [`Kconfig`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/Kconfig) | Configuration menu definitions used by `menuconfig` |
| [`rtconfig.py`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/rtconfig.py) | RT-Thread build settings file, a place to check toolchain settings |
| [`A_stm32f4_daplink.cfg`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/A_stm32f4_daplink.cfg) | Debug probe configuration for DAPLink, judging by its name |
| [`A_rm_dap_wireless.cfg`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/A_rm_dap_wireless.cfg) | Debug probe configuration for a wireless DAP probe, judging by its name |
| [`AGENT.md`](https://github.com/ImCompass/HNU_Embedded_Framework/blob/111/AGENT.md) | Not described in the README |
| [`rt-thread/`](https://github.com/ImCompass/HNU_Embedded_Framework/tree/111/rt-thread) | RT-Thread folder kept in the repository |

## Good to know

- The README does not explain the robot code in `src/`: no robot type, motor list, control design, CAN IDs or test results. Read the source before planning to reuse it.
- The peripheral table lists the onboard BMI088 IMU and IST8310 magnetometer as not supported yet. It notes that a software package exists for the BMI088. Check `src/` for a separate driver.
- Listed as supported: GPIO, UART1 (FinSH console), UART3 (DBUS), UART6, CAN1, CAN2, SPI2, software I2C on PF0/PF1, and PWM on TIM1, TIM4, TIM5 and TIM8.
- The README says only GPIO and UART1 are on by default. The robot code may use a different saved configuration, so compare `.config` and `rtconfig.h` before running `menuconfig`.
- The README names GCC as supported but gives no GCC build commands. It says `scons` can generate CMake files for CLion and links to an external RT-Thread article.
- The README credits the open-source `basic_framework` by Hunan University's Yuelu team as its main reference. It says both groups share the initials HNU, but does not spell out this team's university.
- No license is stated, so reuse terms are unclear. Ask the maintainers before copying code.
- The README's link to the STM32 peripheral driver guide points to `../docs/`, outside this repository, so it will not work here.
- The repository was created and last changed on 2026-12-06, so it shows no longer update history. The sample boot log in the README is dated July 2022.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
