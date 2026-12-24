# Joint-motor buffer supercapacitor and cutoff controller (Xi'an Jiaotong University, RM2026)

<!-- source: https://bbs.robomaster.com/article/1884440 -->
<!-- section: electrical/supercapacitors -->
<!-- about: Supercapacitor bank and MCU cutoff board that keep wheel-legged joint motors powered during jumps and leg retraction. -->

A 5-page open-source write-up by Xi'an Jiaotong University's Duxing team, dated June 2026. It covers a supercapacitor bank and small control board that stop leg joint motors on serial-leg robots from dropping out on low voltage.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/dfe651a51ee44d14acfd2fa049b526471780578791437/%E5%85%B3%E8%8A%82%E7%94%B5%E6%9C%BA%E7%BC%93%E5%86%B2%E7%94%B5%E5%AE%B9%E5%92%8C%E6%8E%A7%E5%88%B6%E5%99%A8%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/1884440) · 5 pages · Duxing (Xi'an Jiaotong University) · 2026

## Key points

- Problem: when a serial-leg robot jumps, or retracts legs against gas springs, joint motor current pulls the bus down until the motors hit undervoltage protection and go offline. Lowering that threshold costs motor power and can shut down an onboard computer fed by a buck converter.
- Measured load: four joint motors retracting against 450 N gas springs peaked at about 1100 W in total and stayed above 800 W for about 0.3 s. Adding 1 mF or 3 mF solid capacitors barely helped, because the peak lasts too long.
- The bank is 2.7 V, 10 F cells, 2 in parallel by 10 in series, wired straight across the joint motor supply with no DC-DC stage. The team states about 576 J at 24 V.
- Check the sizing yourself: the text calls the bank 20 F, but 2P10S of 10 F cells is 2 F at pack level, which is what 576 J at 24 V implies. It also gives a calculated minimum of 10.6 F without saying whether that is per cell or for the whole bank.
- Result: the goal was to hold the bus above 20 V, but the real bank only holds it above 19 V. The team blames battery and capacitor aging plus wiring resistance, and avoided a larger bank because charging it would strain the battery.
- Main hazard: the bank bypasses the power management module, so joint motors can stay live after a referee cutoff. With the battery off, it can also back-feed the robot, which kept moving for over 5 s.
- Two simpler layouts failed. An ideal diode on the battery cannot be switched off by the referee signal and may trip on reverse current; two high-side switches driven directly by the module output still shut down slowly.
- Final design: an STM32C011F6P6 (about 5 yuan) controls two LM5069 high-side switches, with INA240A1 current sensing. It cuts both sources when the module output drops, or when reverse battery current persists.
- Firmware limits: the module counts as on above 16 V, and battery voltage must be 16 to 30 V. Reverse current beyond about 0.35 A builds a counter that triggers full shutdown; readings above 50 A or below -10 A open one switch.
- Reported tests: joint motors stay powered through leg moves and friction wheel starts. The robot powers down at once on a module cutoff, and within 1 s of the battery being disconnected.
- Inrush is not solved: LM5069 dv/dt soft start can push a single 100 A TOLL MOSFET past its safe operating area. The team relies on the TB48S battery tolerating the surge; for other batteries it suggests parallel MOSFETs, power limiting or buck precharge.
- Compliance: the team reads build rule 2.1.1.1 as limiting only capacitors that feed chassis power, and passed inspection at the RMUC 2026 northern regional. Be ready to show there is no chassis connection and that the module cuts the bank off.
- PCB and code are at https://gitee.com/p1145141919810/cap-controller. The idea is credited to Tongji University's SuperPower team: https://bbs.robomaster.com/wiki/9302731/646290?source=7

## Where to look

| Pages | Topic |
|---|---|
| 1 | Undervoltage problem, power measurements and capacitor bank sizing |
| 2 | Control board goals, three switching layouts compared, and inrush current limits |
| 3 | Schematic, PCB layout and main component choices |
| 4 | Cutoff logic code with thresholds, and test results |
| 5 | Rule compliance, inspection advice and download link |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
