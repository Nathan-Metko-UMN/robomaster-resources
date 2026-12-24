# Manufacturing and Machining Methods: training slides, Central South University, RM2025

<!-- source: https://bbs.robomaster.com/article/345274 -->
<!-- section: mechanical/manufacturing -->
<!-- about: Beginner training slides on cutting fiberglass plate with a desktop CNC engraver and on FDM 3D printing, with settings and fault causes. -->

Lecture 12 of the mechanical group's new-member course at Central South University, shared in December 2024 for the 2025 season. An 81-slide beginner guide to cutting fiberglass plate on a desktop CNC engraver and to FDM 3D printing, written around that team's own machines.

[Chinese PowerPoint file](https://bbs-web-static.robomaster.com/bbs-prod/1c7fe55ba6e54637905825a21286ffed/12_%E5%88%B6%E9%80%A0%E5%B7%A5%E8%89%BA%E5%92%8C%E5%8A%A0%E5%B7%A5%E6%96%B9%E6%B3%95.pptx) · [Forum post](https://bbs.robomaster.com/article/345274) · 81 slides · Central South University · 2025

## Key points

- The team builds robots from five part types: aluminum square tube for the main frame, outsourced machined parts, carbon fiber plate, fiberglass plate and 3D-printed parts. Fiberglass is cut in house on one 3-axis engraver with a 2.00 mm corn-type end mill.
- Fiberglass nesting rules: 320 x 400 mm stock, but only a 280 x 330 mm layout area so the machine stays inside its travel. Keep toolpaths at least 5 mm apart, holes at least 2 mm, pack parts near the edges, and save as DXF in the 2000 format.
- Toolpaths: cut inner contours before outer ones, offsetting inward for inner and outward for outer. Cut depth is set to 3.20 or 2.20 mm depending on plate thickness, and the tool is entered as a 1.70 mm flat end mill although the real cutter is 2.00 mm; the slides do not say why.
- The controller reads only NC files, so the engraving software's ENG output must be converted first. The 2D point picked at export becomes the machine origin; for a full sheet the team always uses the top right corner.
- Zeroing: set feed override to 10%, jog to the XY origin, start the spindle, then lower Z in 0.1 steps until the cutter visibly and audibly touches the plate. Then zero all axes.
- Cooling water must run during cutting, or the plate burns and debris clogs the cut. Clamp the plate with four wing-nut clamps tightened by wrench, and check the tap is fully closed afterwards to avoid a flood.
- If the cut does not go through, do not press Stop or remove the plate. Return to zero, reset Z, and cut again about 0.3 deeper (no unit given). To halt a cut in progress, use the cycle pause key, not Stop.
- Print settings given (nozzle / bed, C): PLA 180-220 / 20-40, with 210 as best nozzle value; ABS 210-250 / 80-110, enclosed, fan off; PETG 220-250 / 50-75; TPU 210-230 / 30-60. PLA is the default, and real settings need test prints.
- The fault section lists causes for warping, stringing, clogs, layer cracking, layer shift and failed 'spaghetti' prints. Examples: dry PVA, PA, TPU and PC before printing, and PTFE throat tubes age faster above 250 C.
- Printers and listed prices (currency not stated): Bambu Lab X1 Carbon 11,439 (sponsored), Elegoo Neptune 4 Pro 2,899, Artillery SW-X2 3,699 each, Creality CR-6 SE 2,699 each. New members must ask a group lead or maintainer before using the Bambu.

## Where to look

| Slides | Topic |
|---|---|
| 3-11 | Subtractive and additive manufacturing, cutting basics, twist drills |
| 13-14 | Part types and robot build flow |
| 15-18 | Fiberglass engraver and nesting rules |
| 19-29 | Toolpath setup, origin choice, NC conversion |
| 30-41 | Running the engraver: water, clamping, zeroing, start |
| 42-43 | Incomplete cuts and broken cutters |
| 44-46 | FDM, SLA and the team's printers |
| 47-48 | Material settings, nozzle and bed types |
| 49-59 | STL export and Cura slicing |
| 60-68 | File copy, filament change, leveling, printing on the Elegoo |
| 69 | Print post-processing |
| 70-76 | Print faults and causes |
| 77-81 | Bambu Lab X1 Carbon, AMS loading, maintenance |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
