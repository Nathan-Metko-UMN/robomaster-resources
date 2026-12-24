# Bullet_Charger: PT4115 LED driver board for charging fluorescent projectiles (Future, QDU)

<!-- source: https://github.com/QDU-Robomaster/Bullet_Charger -->
<!-- section: mechanical/shooter -->
<!-- about: KiCad design and fabrication files for a 14.3 x 17.5 mm PT4115 constant-current driver (6-30 V in, about 0.56 A total) for LEDs that charge fluorescent projectiles. -->

A small KiCad board from team Future (Qingdao University) that drives blue-violet LED strings to charge fluorescent projectiles. It is a buck constant-current driver with two LED outputs. Design files and exported fabrication data are included; no test results are given.

[Repository](https://github.com/QDU-Robomaster/Bullet_Charger) · WEILAI (Qingdao University) · license: not stated · last change 2026-09-16

## What you need

- Supply of 6-30 V DC
- Blue-violet LED strings (part number not stated)
- GH 1.25 mm 2-pin plugs that mate with J1 and J2
- U1: PT4115B89E, SOT-89-5
- D1: K36 / DSK36 Schottky diode, 60 V / 3 A, SOD-123F
- L1: 100 uH, SWPA5040S101MT, 5 x 5 mm
- R1: 0.18 ohm, 1%, 1206
- C1, C2: 10 uF / 50 V X7R, 1206; C3: 100 nF / 50 V X7R, 0603
- KiCad to open or edit the design (version not stated)

## Build and run

1. Open `Bullet_Charger.kicad_pro` in KiCad and review the schematic and board.
2. Choose R1 for the total LED current you want: I = 0.1 V / R1. The fitted 0.18 ohm gives about 0.56 A.
3. Order the 2-layer, 1.6 mm board using `production/bullet_charger.zip`. Gerbers, drill files, BOM, placement data and an IPC netlist are also in `production/bullet_charger/`.
4. Buy parts by checking the README parts table against the schematic, because the exported BOM has only basic fields.
5. Wire power to the J3 pads: pin 1 is VIN (battery positive), pin 2 is GND (battery negative).
6. Wire the LED strings to J1 and J2: pin 1 is LED negative, pin 2 is LED positive. Go by pad number, not by wire color or connector orientation.
7. Probe the test points when checking the board: TP1 (front) is VIN, TP2 (back) is LED+ / CSN, TP3 (back) is SW, the switching node.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/Bullet_Charger/blob/main/README.md) | Specifications, pinout, current formula and parts table (Chinese) |
| [`Bullet_Charger.kicad_pro`](https://github.com/QDU-Robomaster/Bullet_Charger/blob/main/Bullet_Charger.kicad_pro) | KiCad project file; open this first |
| [`Bullet_Charger.kicad_sch`](https://github.com/QDU-Robomaster/Bullet_Charger/blob/main/Bullet_Charger.kicad_sch) | Schematic |
| [`Bullet_Charger.kicad_pcb`](https://github.com/QDU-Robomaster/Bullet_Charger/blob/main/Bullet_Charger.kicad_pcb) | Board layout, 14.3 x 17.5 mm, 2 layers |
| [`production/`](https://github.com/QDU-Robomaster/Bullet_Charger/tree/main/production) | Fabrication zip, plus a folder with Gerbers, drill files, BOM, placement data and IPC netlist |
| [`docs/`](https://github.com/QDU-Robomaster/Bullet_Charger/tree/main/docs) | Contents not described in the README |
| [`fabrication-toolkit-options.json`](https://github.com/QDU-Robomaster/Bullet_Charger/blob/main/fabrication-toolkit-options.json) | Settings file, by its name for a fabrication export tool |
| [`fp-lib-table`](https://github.com/QDU-Robomaster/Bullet_Charger/blob/main/fp-lib-table) | KiCad footprint library table for the project |

## Good to know

- J1 and J2 share one constant-current output. The 0.56 A is the total for both, and the split depends on the two LED strings, so the current in each string is not regulated separately.
- The LED outputs are not ground-referenced: pin 1 is LED negative, not GND. Only the connector mounting pads (MP) are tied to GND.
- U1 uses a customized SOT-89-5 footprint with pad 3 removed. Check this against your part before reusing the layout or swapping in a stock footprint.
- L1 sits on an FNR5040S footprint although the suggested part is SWPA5040S101MT.
- The README does not give the LED part number, wavelength, number of LEDs per string or mounting position, so the light source must be designed separately.
- No measurements are reported for efficiency, temperature, current accuracy or projectile brightness.
- The README names no robot type, season or board revision, and describes no on/off control or dimming input on the connectors.
- No license is stated. Ask the team before redistributing or publishing a modified version.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
