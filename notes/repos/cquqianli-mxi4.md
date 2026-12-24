# MXI4: experimental infantry test platform, Chongqing University MechaX, 2023 season

<!-- source: https://github.com/cquqianli/MXI4 -->
<!-- section: mechanical/infantry -->
<!-- about: CAD and control code for an experimental MechaX 2023 infantry testing coaxial pitch/yaw drive, a wire-pulled magazine lid, light omni wheel modules and an FDM-printed feeder. -->

CAD and control code for MechaX's fourth infantry of the 2023 season, built to try out mechanical ideas. The author, an embedded control member, calls it their first robot and labels it a low-quality experiment with outdated technology. Treat it as a source of ideas, not a finished robot.

[Repository](https://github.com/cquqianli/MXI4) · C · MechaX (Chongqing University) · 2023 · license: not stated · last change 2022-08-28

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/cquqianli/MXI4/blob/main/README.md) | Short Chinese README: design references, the list of tested ideas with pictures, and a note on the CAD files |
| [`cad/`](https://github.com/cquqianli/MXI4/tree/main/cad) | Compressed CAD, with the full assembly split into three parts: gimbal, gimbal mount and chassis |
| [`ctrlcode/`](https://github.com/cquqianli/MXI4/tree/main/ctrlcode) | Control code; the README does not describe it |
| [`img/`](https://github.com/cquqianli/MXI4/tree/main/img) | Pictures and videos of the tested mechanisms |

## Good to know

- Five ideas are tested: coaxial pitch and yaw drive, a wire-pulled split magazine lid with point contact on the ammo path at the friction wheels, omni wheel modules with very low unsprung mass, a suspension placed below the steering unit, and a feeder designed for FDM 3D printing.
- The README gives no measured results and does not say which ideas worked. It says pictures will be replaced with photos of real parts once a design succeeds, so some designs may not have been proven.
- The CAD includes screws but no washers. The author warns that a number of places must have washers, so check for missing washers before assembly.
- The README has no build, flash or wiring instructions, and no list of motors, boards, main controller or CAD software version.
- Mechanical references named: 2021 open-source designs from HIT Shenzhen, Shenzhen University and the South China Tiger team, a Shanghai Jiao Tong University release, and Guangdong University of Technology's 2021 swerve. The author says they were not necessarily all used.
- The README thanks a contact at Nanjing University of Aeronautics and Astronautics for the large slip ring. No part number is given.
- No license is stated, so ask the author before reusing the files.
- The repository was created and last changed on 2022-08-28, before the 2023 season, so it has no later fixes or match experience.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
