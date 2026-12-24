# Capital Normal University PIE: RM2024 engineer robot mechanical design report

<!-- source: https://bbs.robomaster.com/article/54183 -->
<!-- section: mechanical/engineer -->
<!-- about: Design report for a 37.8 kg RM2024 engineer robot with a gantry lift and 5-joint SCARA arm, including drive choices, assembly fixes and admitted flaws. -->

Mechanical design report for the 2024 season engineer robot of team PIE, Capital Normal University. It covers a gantry lift with a SCARA arm, ore storage, chassis and air lines. The design follows the 2024 ore exchange and resource island rules, so check the current rules first.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/41f644b33441464b9156dc64235f9b1c/%E9%A6%96%E9%83%BD%E5%B8%88%E8%8C%83%E5%A4%A7%E5%AD%A62024%E8%B5%9B%E5%AD%A3%E5%B7%A5%E7%A8%8B%E5%BC%80%E6%BA%90%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/54183) · 23 pages · PIE, Capital Normal University · 2024

## Key points

- Layout: 1 lift axis plus 5 rotary joints, chosen over a 6-axis arm. The team wanted fewer joint motors, easier development, a simple cylindrical workspace, and early certainty on video link and UWB placement and wiring.
- Size and mass: 598 x 595 x 585 at start, 1140 x 600 x 1090 fully extended (evidently mm), 37.8 kg with the referee system. The lifted section is 12.8 kg. It holds up to 3 ores.
- Drives: lift J0 uses a 3508 with timing belt; J1 and J2 use DM-J8009-2EC motors with timing belts (5:9 with 8M belt, and 1:1); J3 is a direct-drive 3508; J4 and J5 use 2006 motors through bevel and spur gears.
- Both 869 g J8009 motors sit inside the body, not at the front joint, to limit inertia and forward weight shift. The cost is coupling: turning J1 also changes the J2 output angle.
- J3 is the key joint for the 135 degree exchange angle. An inverted 3508 drives the lower aluminum part through an expansion sleeve, with a 35-47-7 bearing between the parts and hard stops for homing.
- The wrist is a differential: bevel set 1:2, side gears 1:1.25. Gear backlash leaves some angle error. Pitch homes by stalling against a hard stop and reaches more than 90 degrees down; roll homes with a magnetic encoder.
- Assembly fixes: retaining compound for loose J2 bearings, and 3D-printed shims for play at the J2 motor shaft and for J4 thrust bearings whose real thickness differed from the listing. They suggest a locating pin for the J1 pulleys cut from plate.
- The two-stage lift pairs constant-force springs with a timing belt to unload the low-mounted motor. The team admits its top end lacked stiffness and its 35 mm and 30 mm square tubes took too much space. The mecanum chassis has twin shock absorbers, plus guide wheels for going down steps and up 30 degree slopes.
- Air system: -70 kPa working vacuum at 60 L/min. The arm's double suction cup runs on one line of 6 mm tube, with pump and valve on the lift stage. Glue around the cups helps sealing. Storage uses upper and lower cups, one pump per side.
- Admitted weak points: poor mobility and defense in matches, too little weight saving outside the arm, planned functions left unbuilt, and unreliable air sealing and wheel modules. Their advice is repeated testing and inspection before matches.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | 2024 rule changes and design goals |
| 5-6 | 6-axis arm versus SCARA comparison |
| 6-7 | Requirements ranked by priority |
| 8 | Size, weight, vacuum and motor tables |
| 9-12 | J1 and J2 belt drives and bearings |
| 12-13 | J3 direct drive and hard stops |
| 14-17 | J4 and J5 differential wrist and homing |
| 18-19 | Two-stage gantry lift and belt tensioner |
| 20 | Ore storage with suction cups |
| 20-21 | Mecanum chassis and guide wheels for steps |
| 21-22 | Air lines and suction cup mount |
| 22-23 | Lessons learned |
| 23 | Reference list of other teams' engineer designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
