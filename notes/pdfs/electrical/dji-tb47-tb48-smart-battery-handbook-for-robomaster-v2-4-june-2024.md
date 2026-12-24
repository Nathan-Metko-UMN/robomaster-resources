# DJI TB47/TB48 smart battery handbook for RoboMaster, V2.4 (June 2024)

<!-- source: https://bbs.robomaster.com/article/9289 -->
<!-- section: electrical/power -->
<!-- about: Unofficial handbook on using, checking, repairing, buying used and disposing of DJI TB47 and TB48 batteries in RoboMaster robots. -->

Unofficial 9-page handbook on the DJI TB47, TB48, and their D and S variants, by an author at Harbin Engineering University. It covers compatibility, safety, teardown, protection board repair, used packs and disposal. It is not a DJI document and does not replace DJI's own instructions.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202406/07/163246jgbz5sj5y77n7i8s.attach/%E7%94%B5%E6%B1%A0%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8CV2.4.pdf) · [Forum post](https://bbs.robomaster.com/article/9289) · 9 pages · 2024

## Key points

- Drone match: TB47/TB48 fit the Inspire 1, the D versions the Matrice 100, the S versions the Matrice 600. Plain and D packs differ only in the outer shell. A mismatched drone can cause communication faults. Some very early RoboMaster TB47 packs have education firmware and cannot fly a drone.
- Current: the author cites a 5C rating and a nominal 22.5 A for both 47 and 48 packs. Tests showed the protection board passing over 25 A for a while, but he advises against continuous current near the limit. Overcurrent overheats cells and can burn the board's MOSFETs.
- Handling: apart from the hard plastic frame, the sides and bottom are cells wrapped in thin aluminum, so the mount must not press on them. Stop using any swollen pack.
- A pack showing 0% life still works, but with less capacity and discharge ability, so keep it off drones. If it reports overvoltage from overcharging, run a load for a while to clear the warning.
- Teardown: DJI advises against it, and an opened pack may fail match inspection. The protection board sits under the top cover on four screws and stays live, so use a magnetic screwdriver and touch no components.
- Pack lights up but stops charging after a few seconds: usually a bad cell. Measure each cell at the balance connector; one below 3 V means retire the pack. Do not replace single cells. If all cells are even and normal, suspect the protection board.
- Board repair: use an iron of 60 W or more for the power wires and hot air above 450 C for surface-mount parts. Keep all four MOSFETs the same type, since batches differ.
- Board swaps work within the 47 family or within the 48 family, but are not advised between them. Success is low: charge readings may be wrong or charging may never finish. The author would use swapped packs only for testing, not matches.
- A pack that is dead from over-discharge is not locked. The cell voltage is just too low to power the board, which lights up again on a healthy pack.
- Used TB47S/TB48S packs are common because each Matrice 600 needs six. Before buying, check for under 1 V output when off, normal voltage when on, and that the pack accepts charge. For drones, buy a matched set from one aircraft.
- Disposal: remove the protection board and shell, leave the cells on their joining board, and give undamaged cells to a recycler. For badly swollen packs, the author drains the cells in salt water to 0 V, then vents and recycles them. This releases some chlorine, so ventilate. Never pierce a charged cell.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Disclaimer and version history |
| 3 | Battery and drone compatibility, basic safety |
| 4 | Discharge current limits, opening the top cover |
| 5 | Removing the protection board, balance connector |
| 6 | Shell removal, board repair and swaps, cell replacement warning |
| 7 | Dead packs, shutdown bug, charge refusal, balance connector pinout |
| 8 | Buying used packs, disposal |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
