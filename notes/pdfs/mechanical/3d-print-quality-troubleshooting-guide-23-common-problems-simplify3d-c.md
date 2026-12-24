# 3D Print Quality Troubleshooting Guide: 23 Common Problems (Simplify3D, Chinese edition, 2015)

<!-- source: https://bbs.robomaster.com/article/4730 -->
<!-- section: mechanical/manufacturing -->
<!-- about: Chinese translation of Simplify3D's guide to fixing 23 common 3D printing faults, with starting values for temperature, retraction, layer height and infill. -->

Volunteer Chinese translation (v1.0, November 2015) of Simplify3D's English print quality guide, shared with RoboMaster teams in 2018. Not about robots. English readers should open the original at simplify3d.com/support/print-quality-troubleshooting. Menu paths are for old Simplify3D versions.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201807/14/155408p5gf50ccsmz50pfo.attach/3D%E6%89%93%E5%8D%B0%E8%B4%A8%E9%87%8F%E9%97%AE%E9%A2%98%E8%A7%A3%E5%86%B3%E6%8C%87%E5%8D%97%EF%BC%8823%E4%B8%AA%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98%E8%A7%A3%E5%86%B3%E5%8A%9E%E6%B3%95%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/4730) · 54 pages · not stated

## Key points

- Ground filament or a clogged nozzle: raise nozzle temperature 5-10 °C, then halve the print speed. If still blocked, heat the extruder and push filament by hand while it feeds about 10 mm. Next, pull it out, cut off the damaged end and reload. Last, clean the nozzle; a guitar E string can clear it.
- Layers splitting apart: keep layer height at least 20% below nozzle diameter, so 0.32 mm at most on a 0.4 mm nozzle. Then raise nozzle temperature in 10 °C steps; ABS needs about 220-235 °C to bond well.
- First layer not sticking: level the bed, move the nozzle closer in 0.05 mm steps, and try 50% first-layer speed. Bed at 60-70 °C for PLA or 100-120 °C for ABS, with the fan off for the first layers. Add a brim or raft for small parts.
- ABS warping has a simple cause: a 100 mm wide part shrinks about 1.5 mm as it cools from 230 °C to 30 °C, while the bed does not. A heated bed and a draft-free enclosure reduce this.
- Under-extrusion check: print a 20 mm cube with at least 3 perimeters and look for gaps between them. Measure the real filament diameter first, then raise the extrusion multiplier by 5%. Typical values are about 0.9 for PLA and 1.0 for ABS.
- Stringing: direct-drive extruders usually need 0.5-2.0 mm of retraction, Bowden types up to 15 mm. Adjust 1 mm at a time, keep retraction speed at 20-100 mm/s, then try a nozzle 5-10 °C cooler.
- Weak infill: choose grid, triangular or solid honeycomb over the faster patterns, halve the print speed, or widen infill lines to as much as 200%. Wider lines are spaced further apart at the same density, so raise the density too.
- Gaps in top surfaces: make the solid top at least 0.5 mm thick, which is 2 layers at 0.25 mm or 5 layers at 0.1 mm. If gaps remain, raise infill, for example from 30% to 50%.
- Shifted layers: most printers cannot sense a missed step. Halve the speed first, then check belt tension, loose pulley set screws, low motor current and overheating drivers.
- Thin walls: match line width to wall thickness, for example two 0.5 mm lines for a 1.0 mm wall. Line width should be 100-150% of nozzle diameter, and features smaller than the nozzle may be dropped from the slice.
- Regular lines on side walls: suspect uneven filament diameter, nozzle temperature swinging more than 2 °C (retune the PID control), a wobbling bed or a badly fitted Z screw.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Thumbnail index of the problems |
| 7-12 | No extrusion at start; first layer not sticking |
| 13-17 | Under-extrusion, over-extrusion, gaps in top layers |
| 18-22 | Stringing and overheating |
| 23-26 | Layer shifts; layers splitting |
| 27-32 | Ground filament, clogged nozzle, extrusion stopping mid-print |
| 33-34 | Weak infill |
| 35-37 | Blobs and seam marks |
| 38-39 | Gaps between infill and outline |
| 40-42 | Curled corners; scars on the top surface |
| 43-44 | Holes and gaps at corners where the size changes |
| 45-48 | Lines on side walls; vibration ripples |
| 49-52 | Thin walls and small details |
| 52-54 | Uneven extrusion and filament quality |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
