# Balancing infantry power limiting: wheel torque scaling and supercapacitor loop

<!-- source: https://github.com/A-donkey/2026New_Balance_Infantry -->
<!-- section: embedded/balance-control -->
<!-- about: Short derivation of how to limit a balancing infantry's chassis power by scaling only motion torque, plus a supercapacitor energy loop. -->

Two-page derivation note from the GitHub repo A-donkey/2026New_Balance_Infantry, code for a balancing infantry with a ten-state model. It explains how to limit chassis power without upsetting balance. The team is not stated; the file is dated September 2026.

[Chinese PDF](https://raw.githubusercontent.com/A-donkey/2026New_Balance_Infantry/main/balancePower.pdf) · [Repo](https://github.com/A-donkey/2026New_Balance_Infantry) · 2 pages · 2026

## Key points

- Following a Shanghai Jiao Tong University model, wheel torque from the K matrix is split into parts: leg swing angle, body pitch, displacement plus speed, and yaw.
- The two parts that keep the robot upright (from context, leg angle and pitch) are not cut. When predicted power exceeds the limit, the motion-related parts are scaled down, and the related leg motor torque terms shrink in proportion.
- Chassis power is predicted from motor torque, motor speed, constants and a fixed term for steady losses outside the motor windings.
- Two assumptions simplify the math: the torque loop is fast enough that commanded torque equals actual torque, and motor speed barely changes within one control cycle. Use measured speed, not target speed.
- Putting the torque split into the power model gives a quadratic. With real roots, keep those with the same sign as the original command and take the largest in magnitude; with none, use the nearest real solution. A fallback value covers the case where no root is valid.
- The resulting scaling factors are clamped to a set range before use, so that power limiting does not spoil control.
- With a supercapacitor, a P or PD loop on remaining capacitor energy adjusts the allowed power. Capacitor on and off modes differ only in the target remaining energy.
- Keep at least about 30% of capacitor energy in reserve for standing up and wheel slip, which also helps avoid exceeding the power limit. The power limit also has a minimum floor so motion control stays usable.
- The equations and several tuned values did not survive in the text we extracted, so open the PDF for the exact formulas.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Torque split, motor power model, assumptions and quadratic solution |
| 2 | Scaling factor clamp, supercapacitor energy loop, reserve energy and power floor |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
