# DJI Matrice 4D Battery User Manual v1.0 (March 2025), posted for RoboMaster use

<!-- source: https://bbs.robomaster.com/article/713040 -->
<!-- section: parts/batteries -->
<!-- about: Official DJI manual for the Matrice 4D battery: charging, LED fault codes, storage, maintenance, and voltage, current and temperature protection limits. -->

DJI's official manual for the Matrice 4D drone's smart battery and its charging hub, shared in a post about using this battery in RoboMaster. It covers charging, LED codes, storage, upkeep and protection limits. It has no RoboMaster rules, pinout or wiring guide.

[Chinese PDF](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/DJI_Matrice_4D_Series_Battery_User_Manual_v1.0_zh-cn.pdf) · [Forum post](https://bbs.robomaster.com/article/713040) · 14 pages · DJI · 2025

## Key points

- While discharging, a battery fault does not force a shutdown; it only sets a register flag. Your robot must read the battery state through the battery rack in real time and cut its load when a fault appears.
- Keep inrush current at power-on to 35 A or less. LEDs 2 and 4 flashing three times per second mean a short circuit or too much startup current; twice per second means startup voltage was too low.
- Discharge over-current flag: about 27 A held for 3 s, clearing at 20 A or less. Short-circuit threshold: about 85 A (±10 A) with a delay near 64 microseconds, reset by powering on again.
- Per-cell voltage limits: over-voltage at about 4.30 V and under-voltage at about 3.2 V. Outside flight, the pack cuts its output when over-discharged and must be charged before reuse.
- Charge at 25 ±3 °C for best life. Charging will not start below about 5 °C or above about 45 °C, so let a hot pack cool first. Once charging, over-temperature protection trips near 60 °C. The discharge limits are about -22 °C and 75 °C.
- Charge over-current trips at about 12.4 A between 15 and 45 °C, but at about 7.4 A when the pack is at 5-15 °C or 45-55 °C.
- The charging hub needs DJI's 240 W desktop charger and charges packs one after another, quickest to finish first. Standard mode fills to 100%; standby mode stops at 90% for faster turnaround.
- In the cold, hold the power button on a removed pack to start self-heating. Installed in a powered aircraft, it heats itself; wait until heating ends before use.
- Recharge about every 3 months; packs left longer without a charge cycle lose warranty cover. Storing at low charge shortens the safe storage time and can ruin the pack. Bring charge below about 30% before transport.
- Service every 100 cycles or 6 months: run a full charge cycle, then check that cell voltages differ by less than 0.1 V, firmware is current, and the case, connector and latch are undamaged.
- Replace a pack that is swollen, leaking or damaged, has passed 400 cycles, or still shows a fault after two standard charge cycles.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Usage precautions, installation, charge-level LEDs, self-heating |
| 6-7 | Charging hub: ports, modes, status lights |
| 7-8 | Charging fault LED codes and how to recover |
| 9 | Storage time versus charge level |
| 9-10 | Maintenance checks and standard charge cycle |
| 10-11 | Replacement criteria, disposal, safety notes |
| 12-13 | Protection thresholds for voltage, current and temperature (partly bilingual) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
