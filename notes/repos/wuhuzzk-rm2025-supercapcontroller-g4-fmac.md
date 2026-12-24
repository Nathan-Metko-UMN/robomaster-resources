# RM2025 supercapacitor controller on STM32G4 with FMAC current loop (IMCA, Wuyi University)

<!-- source: https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC -->
<!-- section: electrical/supercapacitors -->
<!-- about: Four-switch buck-boost supercapacitor controller (200 W continuous, 400 W peak) with STM32G4 firmware, a 100 kHz FMAC current loop, board design and Matlab tuning method. -->

Four-switch buck-boost supercapacitor controller board by team IMCA of Wuyi University for the 2025 season: hardware design, STM32G4 firmware and a Matlab tuning method. Rated by design for 200 W continuous and 400 W peak. No specific robot type is named. Two current loop versions exist; the op-amp version is not fully optimized.

[Repository](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC) · C · IMCA (Wuyi University) · 2025 · license: GPL-3.0 · last change 2026-03-31 · **[Code tour](../code-tours/wuhuzzk-rm2025-supercapcontroller-g4-fmac.md)**

## What you need

- STM32G4 microcontroller with FMAC and HRTIM (exact part is not in the README; see the `.ioc` file)
- CSD18540Q5B MOSFETs, 60 V, 1.8 mOhm
- UCC27282DR gate drivers, with a 0.35 A resettable fuse in series with the driver supply
- INA240A1PWR current sense amplifiers
- PQ2620 22 uH flat-wire power inductor (replaced a molded 1770 part, 12 A temperature-rise current, that ran very hot)
- Capacitor bank (size and voltage not stated)
- CAN link that supplies the buffer energy value
- Matlab with Control System Designer and `tfest`, for tuning
- Serial link and the Niming Zhushou (ANO) PC serial tool, for logging loop data

## Build and run

1. The README gives no build or flash steps. The file list shows an STM32CubeMX project, `RM2025_SuperCapController_G4_FMAC.ioc`, and an `MDK-ARM/` folder, which points to Keil MDK.
2. To tune: send time-domain data of the controlled plant over serial to a PC, export it as a table and import it into Matlab.
3. Estimate the plant in the z domain: `sys = tfest(X,Y,np,'Ts',t)`, resample with `sys1 = d2d(sys,T)`, then convert with `sys2 = tf(sys1)`.
4. Import `sys2` into Control System Designer and add an integrator, poles and zeros in block C to design the 2P2Z filter.
5. Convert the filter coefficients to Q1.15 with the supplied script, then use them in the FMAC configuration.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/main/README.md) | Part choices, control loop design, response tests and tuning method, in Chinese |
| [`Hardware/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/main/Hardware) | Hardware design; indexed as an EasyEDA Pro project |
| [`Matlab-Tool/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/main/Matlab-Tool) | Matlab tuning files; likely home of the Q1.15 conversion script |
| [`RM2025_SuperCapController_G4_FMAC.ioc`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/main/RM2025_SuperCapController_G4_FMAC.ioc) | STM32CubeMX configuration: chip, pins and peripherals |
| [`Core/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/main/Core) | STM32CubeMX application code folder |
| [`MDK-ARM/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/main/MDK-ARM) | Keil MDK project folder |
| [`Drivers/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/main/Drivers) | STM32 driver code |
| [`Middlewares/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/main/Middlewares) | Middleware libraries |
| [`Image/`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/tree/main/Image) | Images, probably the README diagrams and response plots |
| [`LICENSE`](https://github.com/wuhuzzk/RM2025_SuperCapController_G4_FMAC/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- Main version: a 100 kHz current loop (equal to the switching frequency) runs as a 2P2Z filter in the FMAC, in series with a 50 kHz power loop. The power loop computes target capacitor current directly from measured chassis power.
- There is no voltage loop. A 10 Hz task sets the target power drawn from the power management module: it tapers as the capacitors near full charge and is cut proportionally when buffer energy received over CAN falls below 60 J.
- Current limits at the capacitor port are 15 A charge and 24 A discharge. Sensing ranges: +/-8.25 A at the power management module side, +/-41.25 A at the capacitors, +/-16.5 A at the chassis motors.
- Current error on the power management module side is +/-0.01 A, but only after linear calibration with external instruments. Plan to calibrate each board you build.
- Failures fixed: 40 V MOSFETs broke down from overvoltage when the loop oscillated, so 60 V parts are used. UCC27211 gate drivers often burned out; UCC27282DR helped, and a new layout with a smaller current loop plus 0.35 A resettable fuses stopped it.
- MOSFET drive is three-mode and center-aligned, computed in software. This costs CPU time, and switching noise disturbs HRTIM-triggered current sampling. The author thinks HRTIM up-down counting would be the best way to center-align.
- The op-amp plus FMAC version needs a jumper wire from current feedback to PB10. Its power loop drops to 10 kHz and it regulates power management module current. The author offers it for study only.
- Tuning data is imperfect: serial runs at 15 Mbit/s, but with the current loop active the packet rate falls to about half of the 96 kHz maximum and packets are misaligned. The author says the Bode plot is inaccurate and tuning is not optimal.
- GPL-3.0: distributed derivatives must keep the copyright notice and the same license. The README does not cover build steps, a CAN message format, the capacitor bank or board cost. It links a GitHub releases page for downloads.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
