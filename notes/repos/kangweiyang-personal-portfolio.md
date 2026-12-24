# Kangwei Yang hardware portfolio: capacitor balancer, dart power board, launcher I/O board

<!-- source: https://github.com/KangweiYang/personal-portfolio -->
<!-- section: electrical/power -->
<!-- about: Images and specifications for a dart power board, a dart launcher STM32 board and a 58 x 75 mm capacitor balancer; only the dart power board links to design files. -->

Personal portfolio page with images of three RoboMaster boards by Kangwei Yang, 2023 to 2025: a 58 x 75 mm active balancing capacitor bank, a 5 V power board for unguided darts, and an STM32 expansion board for the dart launcher. The repository holds only pictures and a README, with no design files.

[Repository](https://github.com/KangweiYang/personal-portfolio) · 2025 · license: not stated · last change 2025-06-17

## What you need

- Dart power board: lithium-ion capacitor cell, 2.5 to 4 V, 400 mAh
- Dart power board: U18 bipolar latching Hall switch and a magnet to operate it
- Dart power board: 5 V / 1 A USB-C charger, or a USB-A power bank
- Launcher board: 24 V input supply; the STM32 model is not stated
- Capacitor balancer: small heatsink for the linear regulator

## Build and run

1. Dart power board: get the project files from https://oshwhub.com/flxi/scurm2025-hotpot-dart-power and read the introduction at https://bbs.robomaster.com/article/714435.
2. To switch the dart on, bring the magnet's N pole near the Hall switch; use the S pole to switch it off. The state holds after the magnet is removed.
3. Charge the dart through either of its two upright USB-C sockets from a 5 V / 1 A source.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/KangweiYang/personal-portfolio/blob/main/README.md) | Functions and claimed figures for all three boards, plus links for the dart power board |
| [`AWCapGroup_sche.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/AWCapGroup_sche.png) | Capacitor balancer schematic image |
| [`AWCapGroup_pcb.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/AWCapGroup_pcb.png) | Capacitor balancer PCB layout image |
| [`AWCapGroup_3d.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/AWCapGroup_3d.png) | Capacitor balancer 3D view |
| [`HALL_sche.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/HALL_sche.png) | Schematic image, by its name the Hall-switched dart power board |
| [`HALL_board.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/HALL_board.png) | Board image, by its name the dart power board |
| [`HALL_3d.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/HALL_3d.png) | 3D view, by its name the dart power board |
| [`MAINcontrol_PCB.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/MAINcontrol_PCB.png) | PCB layout image, by its name the dart launcher STM32 board |
| [`MAINcontrol_3D.png`](https://github.com/KangweiYang/personal-portfolio/blob/main/MAINcontrol_3D.png) | 3D view, by its name the dart launcher STM32 board |

## Good to know

- Only the dart power board links to project files. The capacitor balancer has a schematic image but no source link; the launcher board has layout and 3D images only, with no schematic.
- The balancer is hardware only: a 4-MOSFET topology connects each capacitor in parallel for half of every cycle to equalize voltage, then in series for the other half to charge and discharge. It switches at 20 kHz.
- Balancer figures claimed by the author: over 87% efficiency at 2 A balancing current, -20 to 65 C operating range, 15% more usable capacity and 3 times the cycle life. No test data is given.
- The balancer is a smaller version, reached after 3 iterations, of an open-source design the README credits to 'Guangchengli'. The original is not linked.
- A hard impact can restart the dart power board unexpectedly. The author calls this a non-fatal defect.
- The dart board cuts off below 2.7 V, and the cell must never be discharged to under 2.5 V. A full charge runs the dart head light for about 20 minutes.
- The dart board also has inrush suppression and overvoltage and overcurrent protection on its 5 V and 3.3 V lines.
- The launcher board has 24 V soft start, optocoupler isolation for 24 V signals, RS485, CAN, a MOSFET used as a 24 V relay, and protected 5 V and 3.3 V rails. It was listed as still in progress.
- No license, firmware, parts list or assembly guide is present. The README does not name the team; the linked project's address contains 'scurm2025'. Demo video: https://www.bilibili.com/video/BV1Qg5qz3Evf/

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
