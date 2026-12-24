# DJI Matrice 4D battery in RoboMaster: avoiding short-circuit lockout with capacitive loads (2025)

<!-- source: https://bbs.robomaster.com/article/713040 -->
<!-- section: electrical/power -->
<!-- about: Short note on why the DJI Matrice 4D battery trips at power-on with large capacitors, and six ways to limit the inrush current. -->

A 2-page application note dated 2025-05-08, from a post on the DJI Matrice 4D battery manual and its use in RoboMaster. It explains why the battery can shut off at power-on when the robot has large capacitors, and lists six fixes. The author is not stated.

[Chinese PDF](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/%E7%94%B5%E6%B1%A0%E5%90%AF%E5%8A%A8%E7%9B%B8%E5%85%B3%E5%BB%BA%E8%AE%AE.pdf) · [Forum post](https://bbs.robomaster.com/article/713040) · 2 pages · 2025

## Key points

- Symptom: the battery goes into short-circuit protection the moment it is switched on. Empty capacitors draw a very large inrush current, and the protection circuit reads it as a short and cuts the output.
- Do not keep retrying power-on with the capacitive load attached. Repeated attempts can damage the MOSFETs on the battery's protection board and may ruin the battery permanently.
- Series resistor: put a current-limiting resistor between the battery and the capacitive load. The value is a trade-off between how well it limits inrush and how much power it wastes.
- An NTC thermistor has high resistance when cold and drops as it self-heats, so it wastes less power in use. The note urges caution: it is rarely used in industry and needs a high-performance part.
- Soft-start circuit: ramp the current up gradually using a PMOS, an NMOS or a dedicated soft-start IC.
- Pre-charge circuit: fill the large capacitors through a fairly large resistor first, then bypass the resistor for normal running.
- Other options: a current-limit IC with an adjustable threshold and fast response, or power sequencing that starts modules one at a time so their inrush peaks do not add up.
- Limits of the note: it gives no trip current, maximum capacitance, component values or schematics, so you must size and test any circuit yourself.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why capacitive loads trip the battery protection, and the damage risk from retries |
| 1 | Fixes: series resistor and NTC thermistor |
| 2 | Fixes: soft start, pre-charge, current-limit IC, staged power-up |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
