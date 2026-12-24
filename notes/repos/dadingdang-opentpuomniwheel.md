# OpenTpuOmniWheel: CAD for a 150 mm omni wheel with low-cost molded rollers

<!-- source: https://github.com/Dadingdang/OpenTpuOmniWheel -->
<!-- section: parts/wheels-mechanical -->
<!-- about: STEP, SolidWorks 2021 and DXF/DWG files for a 150 mm omni wheel using 28 molded polyurethane or rubber rollers at 5.5 or 9 RMB each. -->

CAD for a 150 mm omni wheel for RoboMaster chassis, built from 3 mm plates and 28 molded polyurethane or rubber rollers that the author sells on Taobao. Published by GitHub user Dadingdang; no team is named. It includes CAD and plate drawings, but no assembly guide or roller mold files are mentioned.

[Repository](https://github.com/Dadingdang/OpenTpuOmniWheel) · 2023 · license: MIT · last change 2025-06-20

## What you need

- 28 rollers per wheel (two rows of 14), polyurethane or rubber, hardness 50A
- Per roller: two 3 x 8 x 4 mm bearings, two 3.4 x 6 x 2 mm aluminum spacers, one pin (included in the roller price)
- 3 mm plate stock for the roller plates; the README refers to carbon fiber plates
- M3x13 screws to clamp the roller pins (uncommon length; M3x14 also works)
- M3x35 screws through the full 29 mm plate stack
- Hub parts, version A: 3 mm hub plate plus 8 mm 3D-printed spacer
- Hub parts, version B: 4 mm hub plate plus 7 mm 3D-printed spacer
- SolidWorks 2021 for the native files, or any CAD program that reads STEP

## Build and run

1. Open `OTOW.STEP`, or unpack `OTOW-SW2021.zip` for the SolidWorks 2021 files, and check the hub interface against your motor or gearbox.
2. Choose a hub version: 3 mm hub plate with 8 mm printed spacer (shown with a 3508 hub reducer), or 4 mm hub plate with 7 mm printed spacer (shown with a coupling). Both give the 11 mm gap between roller rows.
3. Cut the plates from the drawings in `DXF&DWG/` and 3D-print the spacer.
4. Fit each roller with its pin, two bearings and an aluminum spacer on each side, between roller and plate.
5. Trap the roller pins in a sandwich of three 3 mm plates, 14 rollers per row, and fasten with M3x13 or M3x14 screws.
6. Join the two rows across the 11 mm gap with M3x35 screws. The stack is 3+3+3+11+3+3+3 = 29 mm.

## Where things are

| Path | What is there |
|---|---|
| [`OTOW.STEP`](https://github.com/Dadingdang/OpenTpuOmniWheel/blob/main/OTOW.STEP) | Neutral CAD model of the wheel |
| [`OTOW-SW2021.zip`](https://github.com/Dadingdang/OpenTpuOmniWheel/blob/main/OTOW-SW2021.zip) | Native SolidWorks 2021 files |
| [`DXF&DWG/`](https://github.com/Dadingdang/OpenTpuOmniWheel/tree/main/DXF%26DWG) | 2D drawings in DXF and DWG format; individual files were not listed |
| [`OTOW-Pic1.jpg`](https://github.com/Dadingdang/OpenTpuOmniWheel/blob/main/OTOW-Pic1.jpg) | Project picture; the README shows three: two wheel versions, roller structure and plate stack |
| [`README.md`](https://github.com/Dadingdang/OpenTpuOmniWheel/blob/main/README.md) | Chinese README with dimensions, screw sizes, prices and an English design document link |
| [`LICENSE`](https://github.com/Dadingdang/OpenTpuOmniWheel/blob/main/LICENSE) | MIT license text |

## Good to know

- Rollers cost 5.5 or 9 RMB each, with bearings, pin and spacers. The README does not clearly say which price belongs to which material.
- At 112 rollers per four-wheel robot, that is 616 or 1008 RMB, against 1792 RMB for 16 RMB rollers, which the author calls high-grip but not durable. The author also calls a 6 RMB alternative hard and low-grip.
- The author reports that polyurethane lasts longer than rubber. Rubber grips better on floor matting; polyurethane grips better on smooth floors. No test data is given.
- Roller dimensions match the 16 RMB rollers (a Chinese brand), so they should suit 150 mm wheels designed around those.
- One pictured wheel uses a self-made 3508 hub reducer based on a Guangdong University of Technology design; the other fits an open-source Shanghai Jiao Tong University coupling. The README does not say if either is in the CAD.
- An English option exists: the README links a Google Docs file, 'DingLAB Wheel Design Reference', for international designers. Its content was not checked for this note.
- Rollers are sold through Taobao, with support in QQ (chat app) group 704988252. Shipping outside China is not mentioned, and no roller mold files are listed.
- Not stated: wheel weight, load rating, measured friction, plate tolerances, screw torque and a full parts list.
- MIT license. For a full robot example, the README points to the RM2022 omni wheel infantry from Nanjing University of Science and Technology (team Alliance) on the RoboMaster forum.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
