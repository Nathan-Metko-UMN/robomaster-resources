# RM-Infantry-Car: STM32F103 gel-ball infantry car with phone remote, campus contest

<!-- source: https://github.com/ZBlade123/RM-Infantry-Car -->
<!-- section: embedded/robot-code -->
<!-- about: Small gel-ball infantry car for a campus contest: STM32F103 firmware, PCB source, Android and Windows remotes, open-loop mecanum chassis and two-axis bus-servo gimbal. -->

Firmware, PCB source and remote-control apps for a small mecanum infantry car that fires gel balls, built for a campus RoboMaster contest by GitHub user ZBlade123 (team not stated). Firmware is v3.8 and the Android app 5.0. Checked by host simulation and on the bench, not on a fully loaded car.

[Repository](https://github.com/ZBlade123/RM-Infantry-Car) · C · license: Custom: personal study and in-school team use; permission needed for commercial use or publishing derivatives · last change 2026-12-02

## What you need

- Main controller: STM32F103C8T6, 72 MHz, 64 KB flash, 20 KB RAM, on the project's PCB1103 board
- Chassis: four 60 mm mecanum wheels, 310 motors with encoders, two TB6612FNG drivers
- Gimbal: two bus servos on a separate 6 V BEC rated 5 A or more
- Shooter: HW-517 external MOS module, switched by a 3.3 V active-high signal
- Bluetooth: HC-05 or JDY-31 classic SPP module, 9600 8N1
- Battery: one 2S 7.4 V pack
- Flashing: ST-Link or DAP-Link over SWD, with Keil or FlyMcu
- Phone: Android 6.0 or later; a Windows WinForms remote is the backup
- Building and testing: Keil uVision (UV4), gcc, JDK, PowerShell

## Build and run

1. Download the APK and `Mecanum-Car.hex` from `release/5.0/`.
2. Disconnect the motors, servos and shooter gearbox. Connect ST-Link or DAP-Link by the four SWD wires and flash the hex with Keil or FlyMcu.
3. Pair the Bluetooth module in the phone's system settings (password 1234), then open the app and select the device.
4. Send `p`. The reply `RM-INFANTRY-CAR` confirms the link. For the first power-up, lift the wheels off the ground and do this check before any motion.
5. To change pins or feature switches, edit `firmware/Mecanum-Car/Core/Inc/rm_config.h`.
6. To rebuild the firmware, run Keil UV4 with `-b` on `firmware\Mecanum-Car\MDK-ARM\Mecanum-Car.uvprojx`. The README command uses the author's Keil path on drive D, so change it. Exit code 0 means success.
7. Run the self-check with `powershell -ExecutionPolicy Bypass -File tests\check.ps1` (needs gcc and a JDK).
8. Make a full release (checks, firmware, APK, hashes) with `powershell -ExecutionPolicy Bypass -File tools\build-final.ps1`.

## Where things are

| Path | What is there |
|---|---|
| `release/5.0/` | Ready-made APK, hex file and manifest.json with SHA-256 hashes |
| `docs/getting-started.md` | Full first-start steps and power-up checklist |
| `docs/hardware.md` | Wiring, pin order and power distribution; links to the full wiring table |
| `docs/protocol.md` | Commands the phone or PC can send |
| `docs/development.md` | Building the firmware, running tests, making a release |
| `docs/faq.md` | Fixes for a car that does not move, Bluetooth failures and a dead gimbal |
| `firmware/Mecanum-Car/` | Keil HAL project; the robot modules are Core/Src/rm_*.c |
| `hardware/pcb/` | PCB source in EasyEDA .epro format |
| [`android/`](https://github.com/ZBlade123/RM-Infantry-Car/tree/main/android) | Phone app source, built by one build.ps1 without Gradle |
| `desktop/remote/` | Windows WinForms remote, kept as a backup |
| [`tests/`](https://github.com/ZBlade123/RM-Infantry-Car/tree/main/tests) | check.ps1: four C host simulations and one Android replay test |
| [`archive/`](https://github.com/ZBlade123/RM-Infantry-Car/tree/main/archive) | Vendor gimbal examples, old app and old drivers; reference only, not compiled |

## Good to know

- The motor encoders are not routed on the PCB, so the wheels run on open-loop duty cycle with no speed control. PWM is capped at 65%, which the README warns is not current protection.
- Use a 2S battery only. The H2 connector silkscreen says 12 V, but the README strictly forbids 3S.
- Battery voltage sensing is off by default and needs an added 33k/10k divider.
- Vision aiming has been dropped: USART3 now drives the bus servos and PB11 is used for the right rear wheel direction.
- Gimbal servos are driven transmit-only from PB10 at 115200 baud with frames of the form `#idPpwmTtime!`, so the firmware gets no servo feedback on this line.
- Pin use: wheel PWM on TIM2 PA0 to PA3 in the order FL, RL, RR, FR; Bluetooth on USART1 PA9/PA10; shooter on PB14.
- The README lists no supported RoboMaster referee system link, and the car fires gel balls. Treat it as a campus-contest or training project, not a base for a competition infantry.
- GitHub does not recognize a standard license. Read LICENSE.md before reuse; the gimbal examples in archive/gimbal-kit/ remain the copyright of their vendor.
- The README is in Chinese, and some linked documents, including the wiring table, parts list and contest rules, have Chinese file names. Their contents were not read for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
