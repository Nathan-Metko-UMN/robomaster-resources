# TI SPRABZ3: Sensorless Trapezoidal BLDC Control (Chinese translation, RM2027 ESC project)

<!-- source: https://github.com/lsjdiad/RM2027 -->
<!-- section: electrical/motor-drivers -->
<!-- about: Chinese copy of TI's SPRABZ3 guide to sensorless BLDC control: back-EMF zero crossing, commutation timing, current sensing and a seven-step ESC bring-up. -->

Chinese translation of Texas Instruments application report SPRABZ3 (v1.0, dated April 2011), kept in the lsjdiad/RM2027 self-built ESC repository. It is general TI theory plus a DRV8312-EVM lab guide, not a team design. English readers should get TI's English original instead.

[Chinese PDF](https://raw.githubusercontent.com/lsjdiad/RM2027/main/SPRABZ3_%E6%97%A0%E6%84%9F%E6%A2%AF%E5%BD%A2%E6%B3%A2BLDC%E6%8E%A7%E5%88%B6_%E4%B8%AD%E6%96%87%E7%BF%BB%E8%AF%91.pdf) · [Repo](https://github.com/lsjdiad/RM2027) · 38 pages

## Key points

- The original is in English: search TI's site for SPRABZ3. This copy adds only a few translator remarks, such as a typo in the PARK_MACRO listing, a broken cross-reference, and a module table with 6 stages while the text has 7 build levels.
- Target hardware is a TMS320F2803x controlCARD on the DRV8312-EVM with a 24 V supply. The RM2027 ESC uses an STM32G071 with AM32-derived firmware, so the method carries over but the code and registers do not.
- Zero-crossing method: sample the three terminal voltages and add them to get 3Vn, the neutral estimate. For the unpowered phase, 3E = 3V - 3Vn, and only the sign change matters. No neutral wire is needed.
- Commutation comes 30 electrical degrees after each zero crossing. The code counts sample periods over the last revolution and divides by 12 to get the delay.
- Switching spikes corrupt the neutral estimate just after each commutation, so the first few samples are dropped (NOISE_WIN). The window depends on the power board, phase inductance and current; it is long at low speed and shrinks as speed rises.
- One low-side shunt is enough because only two phases conduct. With soft chopping the shunt shows no current during the off time, so the ADC must sample at the middle of the on time.
- Soft chopping gives lower current ripple but needs six PWM signals. Hard chopping needs three and a simpler board. Fixed-frequency PWM noise is easier to filter than hysteresis control noise.
- Startup is an open-loop ramp, like a stepper, then a switch to back-EMF commutation. Tune duty and target commutation period so back-EMF at the end of the ramp stays below the applied voltage, or the motor may stall or shake.
- Bring-up order: PWM check with no motor, open-loop spin, offset calibration, zero-crossing check, closed-loop commutation, current loop, speed loop. This is a useful test sequence for any new ESC.
- Safety: with only the current loop closed, any nonzero torque command keeps raising the speed, so brake the motor once the loop is on. Start with a light load; too much stalls it. A wrong shutdown can freeze the PWM in a high-current state, and bus capacitors stay charged long after power-off.
- Listed cost of the control code: 610 cycles, or 20.3% CPU at 60 MHz with a 20 kHz interrupt, using 3783 words of program memory and 1136 of data. The tables also list a 40 kHz interrupt rate, which does not match.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | BLDC basics, BLDC versus PMSM, torque and back-EMF equations |
| 5-6 | Two-phase conduction and torque ripple |
| 7-8 | Inverter, hard and soft chopping, shunt current sampling |
| 8-10 | Back-EMF zero crossing, noise window, 30 degree delay |
| 11-12 | C2000 and TI motor control library |
| 12-15 | Software modules, CPU load, block diagram, flowchart |
| 16-18 | DRV8312-EVM hardware and software setup |
| 19-21 | Level 1: ramp and PWM check |
| 22-24 | Level 2: open-loop motor test |
| 25-27 | Level 3 offset calibration; level 4 zero-crossing check |
| 28-30 | Level 5: closed-loop commutation |
| 31-33 | Level 6: current loop |
| 34-36 | Level 7: speed loop |
| 37-38 | TI legal notice and links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
