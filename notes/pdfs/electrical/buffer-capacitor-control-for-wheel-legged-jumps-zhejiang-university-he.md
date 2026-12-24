# Buffer capacitor control for wheel-legged jumps (Zhejiang University Hello World, 2026)

<!-- source: https://bbs.robomaster.com/article/1936347 -->
<!-- section: electrical/supercapacitors -->
<!-- about: Control logic, failures and bring-up steps for a buffer capacitor board that lets wheel-legged robots jump on weak batteries. -->

A 9-page write-up, dated July 2026, of the control algorithm for Zhejiang University Hello World's combined supercapacitor and buffer capacitor board. It keeps leg motors from browning out when serial-leg robots jump. It covers control logic and bring-up, not the schematic.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/99bb9c4de2ed439a9ac964cdb19dfc961784975509201/2026BuffCapBalance_doc.pdf) · [Forum post](https://bbs.robomaster.com/article/1936347) · 9 pages · Hello World, Zhejiang University · 2026

## Key points

- Problem solved: weak batteries sagged under peak load and tripped motor undervoltage protection, so the serial-leg test rig (450 N spring) could not retract its legs. Two TB48S packs worked but were too heavy and took magazine space.
- Wiring mattered: the board still read about 21 V while the DM8009P joint motors were below their real cutoff of about 17.5 V. Changing mixed 18/16 AWG wire to all 16 AWG and shortening it eased the sag but did not fix it.
- Results: the bench setup held 22.5 V at 400-800 W. On the robot, big jumps worked with a full battery at 0 bars of health and with a 3-bar-health battery at 2 bars of charge. Other cases were not tested.
- Control idea: use Vcap/Vin as the feedforward ratio of a buck-boost converter, where power flow is nominally zero. PI loops add a correction to charge the capacitors or subtract one to discharge them.
- A 20 kHz state machine has four states: Idle, Power (charging), VoltageReg (holding at 28 V full or at a low-voltage floor) and Discharging (supporting the bus). Any fault, including CAN timeout, returns it to Idle.
- While charging, the power loop and capacitor voltage loop run together and the smaller output wins. Charging therefore tapers off smoothly near full without a separate handover.
- Charging is allowed only if bus voltage is healthy and the chassis-reported battery power exceeds the estimated load (input power minus capacitor power). This avoids loading the battery further during a jump.
- Mistake 1: one board burned out, which the team blames on discharging at very low capacitor voltage, when current gets too high. A low-voltage clamp now resets the power loop and holds the capacitors at a minimum voltage.
- Mistake 2: the capacitor bank was nearly overcharged because the discharge loop's output could change sign and charge it during a bus sag. The fix was to limit that output to non-negative values.
- Bring-up order: check ADC readings and current offset with PWM off, bench supply without capacitors, soft start at very low power, charging, discharging into an electronic load, then full cycles. Use two people, one ready to cut power.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Background: voltage sag, wiring changes, battery tests and jump results |
| 3-4 | Feedforward ratio, soft start, charge-permission check, low-voltage clamp |
| 4-6 | The four states, their PI loops and exit conditions |
| 6-7 | State transition table and capacitor current limiting |
| 7-8 | Six-step bring-up procedure and safety advice |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
