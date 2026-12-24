# DJI TB47/TB48 Smart Battery User Handbook V2.2 (unofficial, August 2023)

<!-- source: https://bbs.robomaster.com/article/9289 -->
<!-- section: electrical/power -->
<!-- about: Unofficial handbook on DJI TB47/TB48 series batteries: safe use, opening the case, protection board repair and charging faults. -->

Unofficial 8-page handbook on the DJI TB47/TB48, TB47D/TB48D and TB47S/TB48S drone batteries used in RoboMaster robots, written at Harbin Engineering University. It covers safe use, opening the case, protection board repair and fault diagnosis. It is the author's opinion, not a DJI document.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202307/31/222950ri2lrcrk8vzuf4su.attach/%E7%94%B5%E6%B1%A0%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8CV2.2.pdf) · [Forum post](https://bbs.robomaster.com/article/9289) · 8 pages · not stated (written at Harbin Engineering University) · 2023

## Key points

- Each suffix belongs to one DJI drone: TB47/TB48 to the Inspire 1, D versions to the Matrice 100, S versions to the Matrice 600. Connecting a battery to the matching drone shows extra battery data; a mismatched drone can cause communication faults or worse.
- Rated discharge is 5C, so work out robot current before choosing the number of batteries. Going over it can overheat the pack until protection cuts the output, which is especially dangerous on a drone, and can burn the MOSFETs on the protection board.
- The four sides and the bottom are cells wrapped in thin aluminum, except for the hard plastic frame. Mounts must not press on them, since a crushed or pierced cell can burn or explode. Stop using any swollen pack and recycle it.
- A pack showing 0% life still works, but with clearly less capacity and discharge ability, so keep it off drones. If a pack reports overvoltage from overcharging, running a load for a while clears the warning.
- If a pack lights up but stops charging after a few seconds, suspect a bad cell. Measure each cell at the balance connector with a multimeter: below about 3 V means scrap the pack. If all cells are even and normal, suspect the protection board.
- Do not replace a single cell, because the cells are matched before assembly. The author also strongly advises teams against replacing the full cell set, since most have no drone to read and recalibrate the battery.
- Protection boards swap within the 47 family or within the 48 family, but not between them. Success is fairly low: packs may not fill or may stay stuck showing a charging state. Charge readings may be off until a few full cycles. The author would use swapped packs only for testing, not matches.
- For board repair, the author suggests an iron of 60 W or more for the power wires, hot air at 450 C or higher, and keeping all four MOSFETs the same type, since battery batches differ. The board stays live while the balance cable is connected.
- All six models share the same outer shell, so a shell damaged in a match can be replaced from any of them. DJI advises against opening packs, and an opened pack may fail pre-match inspection.
- A few TB47/48 and TB47S/48S packs keep shutting down after being plugged into a Matrice 100 by mistake. The temporary fix is removing two board pins, which ends data communication; the root cause is unknown.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Disclaimer, version history, reference links |
| 3 | Battery-to-drone table, safe use rules, 5C limit |
| 4 | Opening the top cover, reaching the protection board |
| 5 | Balance cable, removing and swapping the outer shell |
| 6 | Board repair and swapping, cell replacement warnings, shutdown bug |
| 7 | Charging refusal diagnosis, balance connector pinout |
| 8 | Where to find updates |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
