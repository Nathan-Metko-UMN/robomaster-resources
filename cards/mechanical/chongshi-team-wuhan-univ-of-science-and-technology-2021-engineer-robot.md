# Chongshi team (Wuhan Univ. of Science and Technology) 2021 engineer robot technical report

<!-- source: https://bbs.robomaster.com/article/8444 -->
<!-- section: mechanical/engineer -->
<!-- about: Report on a 2021 engineer robot that carries five ores, with chain lifts, motor motion profiles and magnet-style vision alignment. -->

August 2021 technical report by the Chongshi team, a new team, on its engineer robot for the RM2021 engineer mining single-event contest at the national finals. Covers mechanics, control, vision and operator UI. Old: field, ore and size rules have changed since.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/22/202550pnrf7wrrobbe372s.attach/%E6%AD%A6%E6%B1%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%E5%B4%87%E5%AE%9E%E6%88%98%E9%98%9F%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8444) · 17 pages · Chongshi, Wuhan University of Science and Technology · 2021

## Key points

- The finals placed ore directly on the resource island instead of dropping it in two batches, so the team went from carrying 3 ores to 5 in one trip: 4 inside the body and 1 in the claw. Internal storage needs only 400 x 400 x 200 mm.
- Size is 590 x 580 x 585 mm at start and 990 x 580 x 960 mm extended, at about 33 kg with the referee system. The ore mechanism reaches out 330 mm.
- Eleven M3508 motors: 4 chassis, 2 ore-mechanism lift, 2 ore-tray lift, 2 claw flip, 1 claw forward travel. One double-rod air cylinder raises the video link camera; two single-rod ones close the claw and push ore into the exchange station.
- The frame is aluminum square tube joined with homemade brackets laser cut from steel tube, with no welding. Plates are 3 or 4 mm fiberglass, with carbon fiber or thicker fiberglass where strength matters. Suspension was dropped because the only obstacle was a 15 degree slope.
- Chain drive lesson: long runs were hard to install, could sag and were not very precise. The team suggests timing belts where loads are low and precision matters.
- Size limits forced an uneven lift of the ore tray from the back and one side, which tended to jam. They removed the sliders that were binding to fix it.
- All motors except the chassis use cascaded position and speed PID, tuned inner loop first. PID alone flipped the claw too hard, so they added acceleration and deceleration profiles to cut shock and chain trouble.
- A FreeRTOS multi-thread design through the CMSIS interface runs up to 14 motors with independent speed profiles, so several motions can overlap and save time.
- Ore vision uses a D435i depth camera above the claw and a Manifold 2: depth removes the background, HSV color isolates the ore, then depth and camera intrinsics give its position.
- Alignment assist acts like a magnet: a PD controller adds a pull toward the ore on top of the operator's speed command. It needs no extra key and no switching on or off.
- The Manifold 2 connects by serial to the power management module to draw robot edge guides and key hints on the operator's screen. Its serial port 0 was reserved for login, so operator input is relayed through the C board over USB.
- In lab testing the robot finished the contest task in 34 seconds. The report gives no result from the actual competition.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Five-ore strategy and storage layout |
| 4 | Dimensions, weight, sensor, motors and cylinders |
| 5-6 | Assembly notes, chassis frame and lift |
| 6-8 | Ore mechanism, claw flip and chain drives |
| 9 | Chain and jamming lessons, electrical block diagram |
| 10-11 | Cascaded PID, motion profiles, multi-thread motor control |
| 12 | Ore detection with the depth camera |
| 13 | Magnet-style alignment assist |
| 14-15 | Operator screen graphics and wiring |
| 15-16 | HSV tuning tool and serial plotting |
| 17 | Lab time, summary and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
