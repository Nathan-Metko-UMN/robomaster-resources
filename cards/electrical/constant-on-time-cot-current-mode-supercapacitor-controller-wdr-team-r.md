# Constant On-Time (COT) current-mode supercapacitor controller, WDR team, RM2026

<!-- source: https://bbs.robomaster.com/article/1882743 -->
<!-- section: electrical/supercapacitors -->
<!-- about: Report on a compact STM32G474 supercapacitor module with a hardware constant on-time current loop, including bring-up steps and known faults. -->

A 26-page open-source report from March 2026 on the V1 supercapacitor module of the WDR team at Hefei University of Technology (Xuancheng). It covers COT theory, circuit choices, STM32 timer setup, control code and bring-up. The authors call it a first release with known flaws.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6a561a2f08e6471c8e9dc7895cf0c3311774239901253/COT%E8%B0%B7%E5%80%BC%E7%94%B5%E6%B5%81%E6%A8%A1%E5%BC%8F%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/1882743) · 26 pages · WDR (Wandering), Hefei University of Technology, Xuancheng Campus · 2026

## Key points

- The inner current loop runs in hardware: a comparator checks inductor current against a DAC reference and triggers a fixed on-time pulse from the STM32G474 HRTIM. Software only runs the outer power and voltage loops, at about 150 kHz.
- COT was chosen because it has no fixed clock and so needs no slope compensation, letting it react right after the current pulse ends. Set to 50 W at 24 V, the module answered a 0 to 7 A chassis load step in about 172 us.
- The module measures 3.5 x 4 cm and works with a 9-series, 24.3 V capacitor bank. Recorded current curves show nearly all reverse chassis current being recovered into the capacitors.
- An INA241A2 high-side amplifier badly distorted the current waveform at 300 kHz. V1 uses a low-side 5 mOhm shunt with a TLV365 op-amp (50 MHz, gain 20), which restored the ripple waveform and cut about 15 yuan from the parts cost.
- Switching parts are BSC0702LS MOSFETs (3.1 mOhm, 24 nC at 4.5 V) with MP1907 drivers on a 7 V supply. Low gate charge mattered because the minimum on-time is 2 us; GaN was put off to limit early testing and repair costs.
- A PMOS input switch, tripped by a 27 V zener and an NPN transistor, cut off at about 27.8 V in a 29 V test. It guards against power-on surges that wear out the ceramic capacitors. Short board life in the 2025 season was also blamed partly on capacitors with overstated ratings.
- On-time follows a quadratic function of voltage, because a fixed on-time would push the switching frequency very high as the capacitor nears bus voltage. Steady state stays near 220 kHz; the authors admit the tuning is rough and lacks a rigorous basis.
- Bring-up order: run open-loop PWM at 200 kHz and 0.5 duty to check hardware and calibrate the ADC, then the COT current loop at 1.5 A, then the power loop. Enable the FPU in the CMake file, or loop calculations run too slowly.
- Do not test COT response with an electronic load in constant-resistance mode: its own current loop has similar bandwidth and causes low-frequency oscillation. Power is hard to hold near 10 V, so limit motor power below 25% capacitor energy.
- Admitted V1 faults: poor inductor cooling, only 90% efficiency at 300 W, heavy ADC noise from layout and the INA181, and only the left half-bridge used for regulation. Plans are a single board, GaN switches, better ADC timing and perhaps a cheaper STM32G0.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Performance demo: load step response, charge cycle, energy recovery |
| 5-7 | COT principle, buck and boost behavior, comparison with fixed-frequency control |
| 7-8 | Current sensing, op-amp and comparator choices, layout |
| 8-10 | MOSFETs, gate driver, input overvoltage protection, main controller choice |
| 11-15 | CubeMX and HRTIM setup for PWM mode and COT mode |
| 16 | DAC reference scaling and ADC oversampling |
| 17-19 | Control loop diagram, ADC calibration, dynamic on-time |
| 20-22 | State machine, chassis power-off detection, CAN message layout |
| 22-23 | Build settings, open-loop and closed-loop bring-up, low-voltage advice |
| 24 | Known problems and next-version plans |
| 25 | Links to other teams' open-source supercapacitor designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
