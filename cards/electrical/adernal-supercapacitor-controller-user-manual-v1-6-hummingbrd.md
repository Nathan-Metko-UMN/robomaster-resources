# Adernal supercapacitor controller user manual V1.6 (HummingBrd)

<!-- source: https://github.com/HummingBrd/RoboMasterSuperCapCtrller_Adernal -->
<!-- section: electrical/supercapacitors -->
<!-- about: Manual for the Adernal supercapacitor controller: mounting, XT30 and CAN wiring, 24/28/30 V bank settings, operating modes, fault levels and CAN frames. -->

User manual for Adernal, a supercapacitor controller board published on GitHub by HummingBrd. It covers mounting, wiring, operating modes, fault levels and the CAN protocol. No team or season is stated, so check its power and voltage assumptions against current rules.

[Chinese PDF](https://raw.githubusercontent.com/HummingBrd/RoboMasterSuperCapCtrller_Adernal/main/Adernal%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20V1.6.pdf) · [Repo](https://github.com/HummingBrd/RoboMasterSuperCapCtrller_Adernal) · 11 pages

## Key points

- The author calls the board a demo version that is only stable in lab conditions. It runs hot, so plan cooling and keep it away from heat sources such as the power management module.
- Mounting: four holes for 2.5 mm screws, board height about 21 (presumably mm). The suggested stack uses nylon standoffs for insulation plus elastic (TPU) spacers and washers to absorb impacts, with the board parallel to the ground.
- Power uses three XT30 connectors: P1 from the power management module's chassis port, P2 to the chassis drive, P3 to the capacitor bank. Keep the bank at or below 10 V when plugging it in to avoid sparks.
- CAN is on P6, a 2-pin GH1.25 connector. Switch SW1 turns the 120 ohm bus termination on or off. P4 and P5 are not open to users.
- Three bank types set the maximum charge voltage: 24 V, 28 V or 30 V, all with a 3.5 V minimum. The board cannot detect the bank type, and a setting too high for the bank can permanently damage both bank and controller.
- The 30 V setting is a known risk: the author cites unofficial information that a current-sense chip in the referee system's module tolerates only 28 V common mode. It is offered because some teams ran 28-30 V without serious damage.
- Work mode holds battery input power at a set value, with the bank covering the difference. Charge mode does the same but never discharges the bank. Silent mode leaves the bank idle, so the chassis draws only from the battery.
- Exceed mode ignores capacitor lifetime to give about 35% more ability to hold bank power. It is meant for high output at low bank voltage, needs heatsinks, should last 10 s at most, needs a cool-down, and does not switch itself off.
- Reported bank voltage is corrected for ESR, so it tracks remaining energy rather than true terminal voltage. Compute remaining energy from squared voltages: (U^2 - Umin^2) / (Umax^2 - Umin^2).
- Eight self-checks (firmware, CAN, heat, calibration, voltage, current, power, sampling) each report level 0 to 4. Level 2 stops the converter until the fault clears, 3 needs a reset, 4 needs a hardware engineer. Battery input must be 19.5-27.5 V.
- CAN IDs: 0x001 safety levels, 0x002 bank type (accepted once per power-up), 0x003 feedback every 500 ms, 0x004 control (power setpoint, Exceed, mode), 0x005 ready. Voltage and power feedback are scaled by 100.
- If the board disturbs nearby electromagnetic-sensitive modules, the manual suggests fitting 2.4 ohm resistors at R5 and R8 and 4.7 nF ceramic capacitors at C13 and C14, 0805 or larger. This may add some board heating.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Safety warnings and demo status |
| 2 | Version history |
| 3-4 | Mounting, cooling, interference fix |
| 4 | Connectors and CAN termination |
| 5 | Capacitor bank types and voltage risk |
| 5-6 | Work, Charge and Silent modes |
| 7 | Remaining energy formula and work intensity |
| 8 | Exceed mode limits; safety levels |
| 9 | Eight fault checks and what to do |
| 10-11 | CAN protocol frames |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
