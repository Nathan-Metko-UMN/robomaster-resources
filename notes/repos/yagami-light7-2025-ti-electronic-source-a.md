# Energy-feedback converter load tester, STM32G474 (Guangxi University, 2025 TI Cup)

<!-- source: https://github.com/yagami-light7/2025_TI_electronic_source_A -->
<!-- section: electrical/power -->
<!-- about: STM32G474 three-phase inverter and rectifier with energy feedback from Guangxi University's 2025 electronics contest entry, with firmware, PCB files and Simulink models; not a robot part. -->

Three-phase inverter, rectifier and energy-feedback test rig built by Guangxi University students for Problem A of the 2025 national electronics design contest. It is not a robot part. The authors say it met all task targets and won a provincial first prize. Code, boards and simulation models are included.

[Repository](https://github.com/yagami-light7/2025_TI_electronic_source_A) · C · license: CC BY-NC-SA 4.0 (badge in the hardware section) · last change 2026-01-30

## What you need

- STM32G474 main controller board (software section says STM32G474RET6, hardware section says G474RBT6)
- UCC21520 isolated gate driver modules
- IRF540 MOSFETs in the power stages
- INA240A DC current sensing and OPA2188 DC voltage sensing boards
- SY8502 auxiliary supply: 7-85 V in; 5 V, 12 V and -12 V out
- REF3033 3.3 V ADC reference
- Serial display for mode switching and frequency adjustment
- CLion, STM32CubeMX, Ozone 3.24 and a DAPLink debug probe
- MATLAB R2023a for the simulation models

## Where things are

| Path | What is there |
|---|---|
| [`code/`](https://github.com/yagami-light7/2025_TI_electronic_source_A/tree/main/code) | Complete firmware project and source, in application, middleware, hardware driver and hardware abstraction layers |
| `code/Users/0-APL/APL_CallBack/CallBack_ADC/CallBack_HRTIM.cpp` | Core control loop; read this first |
| [`hardware/`](https://github.com/yagami-light7/2025_TI_electronic_source_A/tree/main/hardware) | Schematic and PCB project files in .epro format |
| [`simulink/`](https://github.com/yagami-light7/2025_TI_electronic_source_A/tree/main/simulink) | Models of single-phase, off-grid three-phase and grid-tied three-phase inverters |
| [`picture/`](https://github.com/yagami-light7/2025_TI_electronic_source_A/tree/main/picture) | Images |
| [`readme.md`](https://github.com/yagami-light7/2025_TI_electronic_source_A/blob/main/readme.md) | Software and hardware write-up in Chinese, with schematics and system block diagrams |
| PDF in the top folder (Chinese filename) | Document named after Problem A, the energy-feedback converter load test rig |
| PPTX in the top folder (Chinese filename) | Project poster |

## Good to know

- No build, flash, wiring or power-up steps are given. The README covers the tools, code layers, control approach and board design notes.
- Inverter control: ADC sampling, a quasi-proportional-resonant (QPR) voltage loop, a proportional current loop, then center-aligned SPWM through the HRTIM high-resolution timer.
- Rectifier control is a shortcut: the inverter SPWM modulation is scaled by a measured factor of 0.904. The author could not get the resonant controller tuned for rectification, so re-measure this value on other hardware.
- Efficiency is the stated weak point. The IRF540 MOSFETs are an old type with high losses, and the hardware author would not choose them again. No efficiency figures are in the README.
- The authors' AC current sensing board performed poorly. The README mentions a costlier alternative that worked very well but does not name the part. The INA240A DC current board was accurate with little interference.
- Gate drivers sit on separate boards so a burnt one can be swapped quickly. Isolation was incomplete because the driver supplies all came from the same auxiliary supply module.
- The main board separates digital and analog ground to protect ADC readings. All ADC inputs are single-ended; the author regrets not bringing out differential inputs.
- The firmware layering comes from the author's earlier RoboMaster embedded control framework, which is the main link to RoboMaster.
- GitHub lists no license. The README has a badge linking to CC BY-NC-SA 4.0 (non-commercial, share-alike), so ask the authors which terms apply before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
