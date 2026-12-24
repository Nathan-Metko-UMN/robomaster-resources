# Purdue supercapacitor controller with 4-switch DC-DC converter

<!-- source: https://github.com/HydrogenRb/PurdueRMSuperCap -->
<!-- section: electrical/supercapacitors -->
<!-- about: Known problems and fixes from the issue threads of HydrogenRb/PurdueRMSuperCap. -->

STM32G4 firmware, EasyEDA Pro test-board files, simulation and a draft datasheet. Caps battery power, holds the motor side near 24 V and reports load power over CAN. Marked as not officially released; the datasheet is unfinished.

[Repository](https://github.com/HydrogenRb/PurdueRMSuperCap) · C · BoilerBots (Purdue University) · license: not stated · last change 2025-04-06

## Known problems and fixes

- **With 20 V input and the DC-DC off, the 1.6 V and 3.3 V nets read 20 V or 12 V (12 V seemed to come from the SY8501).** The owner put it down to soldering. They removed the LM1117, the current IC and the op-amp, then resoldered the LM1117, after which 12 V and 3.3 V seemed right. The op-amp was to be resoldered next to check 1.6 V. Later marked as fixed. ([issue 1](https://github.com/HydrogenRb/PurdueRMSuperCap/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
