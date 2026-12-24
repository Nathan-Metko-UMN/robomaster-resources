# DJI TB47/TB48 Smart Battery Handbook V2.3 (unofficial, March 2024)

<!-- source: https://bbs.robomaster.com/article/9289 -->
<!-- section: electrical/power -->
<!-- about: Unofficial handbook on DJI TB47/TB48 batteries: current limits, safe handling, fault finding, protection board repair and used-battery checks. -->

Unofficial 9-page handbook on the DJI TB47/TB48 drone batteries (plain, D and S versions) used on RoboMaster robots. Written by a member of Harbin Engineering University; V2.3 dates from March 2024. It gives the author's own experience, not DJI guidance, so check current inspection rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202403/13/174643bwieqes9qeqqai4e.attach/%E7%94%B5%E6%B1%A0%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8CV2.3.pdf) · [Forum post](https://bbs.robomaster.com/article/9289) · 9 pages · Harbin Engineering University (individual author) · 2024

## Key points

- Origin of each type: TB47/TB48 come from the Inspire 1, TB47D/TB48D from the Matrice 100, TB47S/TB48S from the Matrice 600. The plain and D versions differ only in the shell. Do not plug a battery into a drone it was not made for.
- Current: the rating is 5C, and the author cites 22.5 A nominal for both 47 and 48 types. Tests showed the protection board can carry over 25 A for a while, but he advises keeping continuous current well below the limit. Overload can overheat the pack or burn the board's MOSFETs.
- Handling: apart from the hard plastic frame, the four sides and the bottom are cells wrapped in thin aluminum. Mounts must not press on them. Stop using any swollen pack and send it to proper battery recycling.
- A pack that shows 0% life still works, but with clearly less capacity and discharge ability. If a pack reports overvoltage from overcharging, running a load for a while clears it.
- If charging stops after a few seconds, suspect a bad cell. Measure each cell at the balance connector: one clearly low cell, for example under 3 V, means scrap the pack. Do not replace single cells, since packs are matched. If all cells are even and normal, suspect the protection board.
- A pack that will not light up after over-discharge is usually not locked. Its cells are too low to power the board, and the same board lights up on a healthy pack.
- Opening a pack: DJI advises against it, and an opened pack may fail inspection. The board sits under the top cover on four screws and stays live, so use a magnetic screwdriver. The balance cable and power wires can come off in either order. Shells swap across all six models.
- Board repair: use a soldering iron of 60 W or more for the power wires and hot air at 450 C or above for surface-mount parts. MOSFET types vary by batch, so keep all four the same.
- Board swaps work within the 47 family or within the 48 family, but are not advised between them. Success is fairly low: wrong charge readings, incomplete charging or a stuck charging state can follow. Keep such packs for testing, not matches.
- Used TB47S/TB48S packs are cheap because retired Matrice 600 drones use six each. Before buying, ask the seller to confirm near 0 V output when off (under 1 V is normal), normal voltage when on, and that it charges. Avoid used packs on RM drones; if you must, buy a set retired together.
- Some very early white TB47 packs sold through RoboMaster have education firmware; an Inspire 1 or Matrice 100 will not take off with them. Rarely, a pack keeps shutting off after a poor connection in a Matrice 100 bay; page 7 shows two board pins to remove, which ends its data link.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Disclaimer, version history, references |
| 3 | Battery to drone table, notes on official manual, safe use |
| 4 | Discharge current limits, burned MOSFET photo, opening the top cover |
| 5 | Protection board removal and balance cable |
| 6 | Outer frame removal, board repair and board swaps, cell replacement warning |
| 7 | Over-discharge, Matrice 100 shutdown bug, refusal to charge, balance connector pinout |
| 8 | Checks for buying used batteries |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
