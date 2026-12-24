# G431_COT_DEMO: STM32G431 constant on-time converter firmware, Stellaris (GUT)

<!-- source: https://github.com/DonotFreeze/G431_COT_DEMO -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G431 demo firmware for constant on-time, constant-voltage converter control on the Supercap Control Board Plus, with notes on timer polarity, dead time and startup. -->

Demo C firmware that runs a power converter with constant on-time (COT) control, using the STM32 comparator and a timer in one-pulse mode. It targets the Supercap Control Board Plus by the same author and only regulates output voltage. It is a control demo; the README describes no complete supercapacitor controller.

[Repository](https://github.com/DonotFreeze/G431_COT_DEMO) · C · Stellaris (Guilin University of Technology) · license: MIT · last change 2026-09-25

## What you need

- Supercap Control Board Plus (separate repository: DonotFreeze/RM-PCB-SuperCapControlBoard_Plus)
- STM32G431 main controller (linker script is for STM32G431CBTx)
- STM32G4 HAL drivers and CMSIS (included in `Drivers/`)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/README.md) | Load-step traces, timer polarity options, dead-time warning and startup method (Chinese) |
| [`G431_COT_DEMO.ioc`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/G431_COT_DEMO.ioc) | STM32CubeMX project: pin and peripheral configuration |
| [`Core/Src/main.c`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/Core/Src/main.c) | Main program |
| [`Core/Src/tim.c`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/Core/Src/tim.c) | Timer setup; the README uses TIM1 for the one-pulse output and TIM2 for startup |
| [`Core/Src/comp.c`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/Core/Src/comp.c) | Comparator setup |
| [`Core/Src/dac.c`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/Core/Src/dac.c) | DAC setup |
| [`Core/Src/opamp.c`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/Core/Src/opamp.c) | Op-amp setup |
| [`Makefile`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/Makefile) | Makefile for the firmware |
| [`.eide/eide.yml`](https://github.com/DonotFreeze/G431_COT_DEMO/blob/main/.eide/eide.yml) | Project file for the EIDE extension in VS Code |
| [`Images/`](https://github.com/DonotFreeze/G431_COT_DEMO/tree/main/Images) | Three image files |

## Good to know

- Control principle: the comparator triggers TIM1, which outputs one fixed-length high-side pulse per trigger. The author dismisses conventional digital PI and 3P3Z loops as weak by comparison, but gives no side-by-side test.
- The README shows traces of output ripple, switch node and output current for a 1 to 6 A load step at 1 kHz and 0.5 A/us, and calls the response very fast. It gives no settling time, overshoot, efficiency, or input and output voltage in text.
- Constant voltage only. Constant current was planned, but the reused PCB has pin conflicts. The author points to the LM3100 datasheet for how to do it.
- In up-counting PWM1 with HIGH polarity, CHx idles high and pulses low, the reverse of what COT needs. Fixes: PWM2 counting up, PWM1 counting down, or drive the high side from CHxN and the low side from CHx.
- On-time is (ARR - CCR) x timer clock period when counting up, and CCR x timer clock period when counting down. The README text for the PWM2 up-counting fix also says the counter counts down, which contradicts its own heading.
- All of the listed polarity fixes share one drawback: with dead time enabled, a dead-time delay is inserted between the trigger and the rising edge of CHx.
- Do not set the output polarity to LOW to fix the idle level. The README warns that dead time then becomes overlap between the two switches and destroys the MOSFETs.
- At power-up there is no ripple to trip the comparator, so TIM2 triggers TIM1 (ITR1) at half the normal switching frequency. Once the comparator triggers steadily, the TIM1 trigger source changes to ETRF.
- The README has no build, flash or tuning steps, and does not state voltage setpoint, switching frequency, or protection features. MIT license; ST and CMSIS drivers carry their own license files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
