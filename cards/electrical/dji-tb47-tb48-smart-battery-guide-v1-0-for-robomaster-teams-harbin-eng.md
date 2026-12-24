# DJI TB47/TB48 Smart Battery Guide V1.0 for RoboMaster Teams (Harbin Engineering Univ., 2023)

<!-- source: https://bbs.robomaster.com/article/9289 -->
<!-- section: electrical/power -->
<!-- about: Unofficial guide to DJI TB47/TB48 series batteries for RoboMaster robots: 5C discharge limit, safe handling, shell repair and protection board lockouts. -->

A 10-page unofficial guide to the DJI drone batteries used in RoboMaster, written in March 2023 by an author at Harbin Engineering University and shared in November 2024. It covers TB47, TB48 and their D and S versions. Check the current rules before opening or repairing any pack.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202303/14/200208by399pphsspbuupg.attach/RM-%E5%A4%A7%E7%96%86%E6%99%BA%E8%83%BD%E7%94%B5%E6%B1%A0%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8CV1.0.pdf) · [Forum post](https://bbs.robomaster.com/article/9289) · 10 pages · Harbin Engineering University · 2023

## Key points

- These packs were designed for DJI drones, so the fuller documentation sits in the drone manuals: TB47/TB48 with Inspire 1, TB47D/TB48D with Matrice 100, TB47S/TB48S with Matrice 600. Plugging a pack into its matching drone shows more battery data.
- The rated discharge is 5C (the author cites DJI's WeChat account). Add up the robot's current draw and choose the number of batteries to match, because excess current can overheat the cells, shorten their life and even start a fire.
- The guide shows a protection board with a burned MOSFET. The author suspects too much current but says there is no firm proof of the cause.
- Apart from the hard plastic frame, the four sides and the bottom are cells wrapped only in thin aluminum. Mounts and hands should never press there, since a crushed or pierced cell can burn or explode.
- Stop using any swollen pack and take it to proper battery recycling; the author advises against ever opening a badly swollen one. Swelling can come from misuse such as overcharging or over-discharging, and it lowers performance and makes the pack easier to damage.
- If a pack reports high voltage from overcharging, running it on the robot to use some charge returns it to normal.
- Opened packs may fail match inspection, and DJI advises against opening them. The board stays live after the lid is off, so the author recommends a magnetic screwdriver to avoid dropping a screw and causing a short.
- When removing the protection board, disconnect the two black silicone power wires first and the balance cable second. The wrong order locks the board. The author states this for TB47/TB48 only; the D and S versions may have different firmware.
- All six models share the same shell structure, so shells can be swapped to replace a damaged one. The frame clips marked in the photos are enough for this; the bottom clips can stay closed.
- Unless it was caused by a disassembly mistake, a locked board means damaged or badly unbalanced cells, with at least one severely over-discharged. The author strongly advises against unlocking: the cells are already harmed, the charge reading may be wrong and the warranty is lost.
- Replacing cells is also strongly discouraged. The pack would very likely fail inspection, the board may lock or misread charge, and most teams have no drone to recalibrate it.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Models covered, source manuals and disclaimer |
| 3 | Which battery belongs to which drone |
| 3-5 | Official DJI usage instructions, plus a tip on overcharge voltage |
| 6-7 | Safe use: fragile cells, swelling, 5C limit, burned MOSFET |
| 7-8 | Opening the lid and removing the protection board |
| 9 | Shell replacement and warnings on changing cells |
| 10 | Why protection boards lock and why not to unlock them |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
