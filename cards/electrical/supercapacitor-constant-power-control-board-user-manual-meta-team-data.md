# Supercapacitor Constant-Power Control Board: User Manual (Meta-Team Datasheets repository)

<!-- source: https://github.com/Meta-Team/Datasheets -->
<!-- section: electrical/supercapacitors -->
<!-- about: Manual for a buck-type supercapacitor power control board: wiring, CAN protocol for 45-100 W limits, design reasoning and buck converter theory. -->

User manual for a ready-made supercapacitor board that caps the power a chassis draws from the referee system. Covers wiring, CAN protocol, working principle and buck converter theory. Author and season are not stated; the file is dated 2024-08-14, so check the power range against current rules.

[Chinese PDF](https://raw.githubusercontent.com/Meta-Team/Datasheets/master/%E6%B3%95%E6%8B%89%E7%94%B5%E5%AE%B9%E6%81%92%E5%8A%9F%E7%8E%87%E6%8E%A7%E5%88%B6%E6%9D%BF%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/Meta-Team/Datasheets) · 14 pages

## Key points

- Three connectors: INPUT takes the referee system chassis output, CAP takes the capacitor bank, OUTPUT feeds the load, normally the four chassis motors. Keep input at or below about 28 V, use a bank rated for 30 V, and never reverse the polarity.
- The power target is set over CAN from 45 W to 100 W, with 70 W as the default. Check that this range covers your robot's current chassis power limit before using the board.
- Set power with CAN ID 0x210 and at least two data bytes, high byte first, in 0.01 W steps: 4500 means 45 W and 10000 means 100 W. The manual recommends sending at about 10 Hz, not faster.
- Feedback arrives on CAN ID 0x211 with 8 bytes: input voltage, capacitor voltage, input current, target power. Each is a signed 16-bit value; divide by 100 for V, A or W.
- Byte order trap: feedback is low byte first, unlike 3508 motor feedback, to save work on the board's Cortex-M0. The power command goes the other way, high byte first.
- The board is a synchronous buck converter that measures input power and holds it constant with sliding mode and feedforward control. When the motors need more than the set power, the capacitors supply the difference.
- The capacitors sit in effect directly across the motors, so motor voltage drifts under heavy load. The authors accept this because the ESC current loops tolerate slow voltage changes and braking energy returns straight to the bank.
- They rejected a boost output stage: they put synchronous boost efficiency at only about 90% even in ideal conditions, and warn that braking can pump up the output voltage and destroy MOSFETs or ESCs.
- The standard bank is about 8 F, made of twelve 100 F cells in series. With an infantry robot at the weight limit, the authors report about 20 V on the bank even on slopes and at high speed, without exceeding the power limit.
- Keep the bank above 12 V during long over-power use, because lower voltage may trigger low-voltage protection in the 620 ESC.
- The output switches on when input power is present and off when it is lost. The controller stays alive and can still talk on CAN if either the input or the capacitor bank has voltage.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Connectors, voltage limits, wiring diagram and indicator lights |
| 3-4 | CAN feedback and power-setting formats, with example code |
| 5 | Working principle, buck versus boost reasoning, low-voltage warning |
| 6-10 | Buck converter theory: continuous and discontinuous current, inductor sizing, voltage ripple |
| 10-11 | State-space model of the buck converter |
| 11 | PID, feedforward anti-windup and sliding mode control basics |
| 12 | Control block diagram and measured waveform of a power change while charging |
| 13-14 | Simulink plots at 80 W with a 5 ohm load: input current, input power, charging voltage |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
