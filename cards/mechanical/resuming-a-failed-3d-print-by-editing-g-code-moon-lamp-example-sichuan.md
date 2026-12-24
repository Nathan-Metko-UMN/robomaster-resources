# Resuming a failed 3D print by editing G-code (moon lamp example), Sichuan University, 2018

<!-- source: https://bbs.robomaster.com/article/4070 -->
<!-- section: mechanical/manufacturing -->
<!-- about: How to resume a 3D print that stopped partway by measuring its height and editing the G-code, with worked examples for printers that can and cannot home Z. -->

An 8-page how-to shared by Sichuan University in January 2018. It shows how to continue a print that stopped partway (clog, filament break, power loss) by trimming the G-code file by hand. The example is a moon lamp, but the method applies to any long print still stuck to the bed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201801/25/124303wtizvovo83a3r4t6.attach/3D%E6%89%93%E5%8D%B0%E4%B9%8B%E6%8C%BD%E6%95%91%E6%9C%88%E7%90%83%E7%81%AF.pdf) · [Forum post](https://bbs.robomaster.com/article/4070) · 8 pages · Sichuan University · 2018

## Key points

- Requirements: the original G-code file, a printer that runs G-code with three independently moving axes, and a part that has not been removed from the bed. X and Y must be able to home without hitting the part. It does not work with printers tied to adaptive slicing software.
- Why bother: a full moon lamp takes 30-50 hours of nonstop printing, and one of theirs clogged with just over 1 hour left. The 140 mm lamp at 0.1 mm layers gave a 257 MB file with 8,393,029 lines, so opening it in a text editor is slow.
- Change the homing order in the start code so X and Y home first and Z last. Otherwise the head can hit the part when X and Y move after Z has homed. This can be set in the slicer's start code.
- Case 1, Z can home without touching the part: home, then jog the nozzle until it touches the top edge of the print and read the height (124.6 mm in the example). Search the file for the next layer height, Z124.7, which was layer 1244.
- Delete the code for all layers already printed (0 to 1243) but keep the start code. Then add a move such as "G0 Z125;" after the initial Z lift, so the nozzle goes above the part before printing resumes.
- Set the extruder position with G92 to match the first E value left in the file ("G92 E3917.75" in the example). Without it, the start code's E0 reset makes the printer try to push out about 3.9 m of filament at once.
- Case 2, Z homing would hit the part: measure the height with a height gauge (76.6 mm in the example) without bending the bed. Set the nozzle level with the top of the part, then move it aside at that same height.
- For case 2, delete the printed layers (everything below Z76.7) plus the Z homing and Z lift commands, keeping only X/Y homing. Just before the Z76.7 line add "G92 Z76.6" (declare current height), "G0 Z80" (lift clear) and "G92 E1107.79" (match filament position).
- Limits the authors admit: the repair can leave a visible mark at the joint, and the exact layer to restart from needs some trial because of height measurement error. Use plain English semicolons in the code.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Failed prints and a repaired example |
| 3-4 | Requirements, G-code basics and homing order |
| 4-6 | Case 1: Z can home; find the layer, delete code, add moves |
| 6-7 | Case 2: Z cannot home; measure height and set position by hand |
| 7-8 | Closing remarks and plan to print the lamp in one piece |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
