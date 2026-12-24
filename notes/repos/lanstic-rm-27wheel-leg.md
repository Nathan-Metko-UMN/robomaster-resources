# 27wheel_leg: wheel-legged infantry design files, 2027 season (team not stated)

<!-- source: https://github.com/Lanstic/rm-27wheel-leg -->
<!-- section: mechanical/balance-infantry -->
<!-- about: SolidWorks and STEP design files, BOM, CNC parts list and chassis URDF for a wheel-legged infantry robot, with Damiao motor and board SDKs but no control code described. -->

Design files for one wheel-legged infantry robot: two SolidWorks chassis versions, leg, gimbal and feeder wheel parts, placeholder models of the electronics, STEP exports, BOM and a chassis URDF. It also bundles Damiao motor and controller board SDKs. No robot control code or assembly guide is described.

[Repository](https://github.com/Lanstic/rm-27wheel-leg) · C · 2027 · license: not stated · last change 2026-11-14

## What you need

- SolidWorks 2024 or later for .SLDPRT and .SLDASM files
- Any CAD program that reads STEP or STL, such as FreeCAD or Fusion 360
- Damiao J8009 joint motors (SDK folder is named DM-J8009-2EC)
- Damiao DM-J4310 motor (documents are in the gimbal folder)
- Damiao DM-MC02 controller board (STM32H7)
- Keil MDK for the DM-MC02 example projects (.uvprojx)
- STM32CubeMX to regenerate the examples from .ioc files

## Build and run

1. Copy a whole CAD folder, such as `rl-v2/`, before opening its assembly in SolidWorks 2024 or later. The assemblies reference other part files.
2. Without SolidWorks, open the top-level `.STEP` and `.STL` files in FreeCAD, Fusion 360 or another CAD program.
3. Download the three files too large for Git from Release v1.0.0: `RPS-tiger.zip` (374 MB), `chassis-frame-body-assembly.zip` (182 MB) and `rl-chassis-v1.STEP` (158 MB). Check them against the SHA-256 values on the release page.
4. For the board examples, open a `.uvprojx` project from `dm-mc02-master/` in Keil MDK, or regenerate the project from its `.ioc` file in STM32CubeMX.

## Where things are

| Path | What is there |
|---|---|
| rl-v1/, rl-v2/ | Two wheel-legged chassis versions: SolidWorks parts and assemblies |
| [`bom/`](https://github.com/Lanstic/rm-27wheel-leg/tree/main/bom) | Bill of materials |
| [`DM-J8009-2EC-master/`](https://github.com/Lanstic/rm-27wheel-leg/tree/main/DM-J8009-2EC-master) | Damiao J8009 joint motor SDK and documentation |
| [`dm-mc02-master/`](https://github.com/Lanstic/rm-27wheel-leg/tree/main/dm-mc02-master) | Damiao DM-MC02 board SDK: STM32H7 HAL examples, static libraries, schematic and manual |
| Leg parts folder (Chinese name) | Leg joints, links, sprockets and other structural parts |
| Gimbal folder (Chinese name) | Gimbal structure and DM-J4310 motor documents |
| Feeder wheel folder (Chinese name) | Feeder wheel mechanism parts |
| Electronics volume folder (Chinese name) | 3D placeholder models of the electronic components |
| Chassis folder ending in v11_urdf | Chassis URDF export for simulation |
| Chassis frame folder (Chinese name) | Chassis frame drawings and overall assembly |
| Spreadsheet ending in cnc10.3.xlsx | List of CNC-machined chassis and leg parts |
| `120v2.STEP, 120v3.STEP` | STEP exports; the README does not say which part or assembly they show |

## Good to know

- No robot control code is described. The only firmware mentioned is Damiao's SDK and STM32H7 examples, so balancing, leg and gimbal control must come from elsewhere.
- The README gives no mass, dimensions, reduction ratios, test results or match record, and does not say whether the robot was built. A top-level .docx is named as a list of leg joint distances.
- There are no assembly, wiring or machining instructions beyond the BOM and the CNC parts list.
- The README does not explain how `rl-v1/` and `rl-v2/` differ or which one is final. The top level also holds several chassis assemblies, including v1, a copy of v1 and v11.0.
- Some STEP file names carry an open-source tag, which the README says marks parts released publicly. It does not state the terms for the other files.
- No license is stated. Ask the author before reusing or redistributing the designs.
- Folder and file names are mostly Chinese. SolidWorks assemblies link to parts by file name, so renaming files outside SolidWorks can break those links.
- The URDF is described as a chassis export for simulation. No simulator, controller or launch instructions are given.
- Some file names mention China University of Petroleum (chassis frame) and South China Tiger (leg joint distances). The README does not explain these names or credit a source.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
