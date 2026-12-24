# Hermlok 17 mm feeder design report, ARTINX (SUSTech), 2023 season

<!-- source: https://bbs.robomaster.com/article/17549 -->
<!-- section: mechanical/feeder -->
<!-- about: ARTINX report on a 17 mm feeder whose wheel has fewer teeth and several projectiles per gap, with a survey of other schools, jam analysis and lessons from each version. -->

Design report by an ARTINX (Southern University of Science and Technology) mechanical member on the Hermlok 17 mm ammo feed for infantry gimbals. It covers a survey of other schools' feeders, a layer-based design theory and versions H0 to H4. Written for RMUC 2023, posted later under an RM2024 title.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/78b40bfa53e64011bed3aab0b5dabe4c.pdf) · [Forum post](https://bbs.robomaster.com/article/17549) · 17 pages · ARTINX, Southern University of Science and Technology · 2023

## Key points

- Goal: replace a 2019 feeder that ran at 10-15 Hz, had about 15% empty shots at high rate, jammed often and could not reverse. Targets were a steady 20 Hz, reverse-to-clear, easy mounting, and jams, double feeds and empty shots each at or below 0.5%.
- Core idea: remove most of the feeder wheel teeth so each gap holds several projectiles. More projectiles per turn means a slower wheel for the same fire rate, which should cut jams. H1 has 4 teeth moving 12 projectiles per turn on a 73 mm wheel, driven by a 2006 motor.
- Survey: the report says eight schools but describes seven. Most used a 2006 motor and about 8 teeth, with a channel near 19 mm wide. Four are listed at about 25 Hz; Shenzhen University led with 31 Hz from a reversible wheel feeding two barrels. The author insists that a feeder must be able to back projectiles out.
- The report splits a feeder into a pre-load layer, a pre-spin layer and a driven rotation layer. It places most jams at the entry to the rotation layer, and blames empty shots on tooth gaps that are too small or a wheel too fast for gravity to refill.
- Geometry: teeth are curved to fit the 17 mm projectile so the push passes through its center along the path, and tilted to match the spiral floor, which drops 18 mm per turn on H0. H1 uses a 74 mm housing inner diameter and an 18 mm wide channel.
- H1 peaked at 34 Hz, but only briefly. Its rigid PLA wedge for separating layers was a failure: it often locked projectiles until the wheel reversed. The author compares it badly with another school's flexible separator.
- The wheel only needs to push at 7 mm or more above the projectile's bottom. That leaves room under the wheel for a continuous exit guide, and later versions keep about 7 mm of clearance there.
- H2 and H3 cut the wall to 1.25 projectile layers to suit a compact gimbal holding 350 projectiles. Fire rate fell short of H1, which the author puts down to a pre-spin layer that was too shallow and too little pressure from the projectiles above.
- Manufacturing mistakes: grooves cut in the housing wall to reduce friction caused about 10% failed prints on H1. Building the separator into the housing on H2 meant a 24-hour reprint after every breakage.
- H4, used on the Orthros and Serenade gimbals, mainly raised the pre-spin layer. The report claims continuous 20 Hz with under 0.5% jams, and an August 2023 postscript says the improved version holds at least 25 Hz.
- Final advice: build the feeder deep and small in diameter, slow the rotating parts, reduce contact friction, and make the pre-load and pre-spin layers taller. The author first hoped for 40-50 Hz, but testing above 34 Hz was shelved. Drawings and test videos are in a separate reference folder, not in this PDF.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Old feeder problems and design targets |
| 4-8 | Survey of other schools' 17 mm feeders and conclusions |
| 8-9 | Definition of the three feeder layers |
| 10 | Causes of jams and empty shots; the reduced-tooth idea |
| 11-12 | H0 proof-of-concept: spiral housing and tooth shape |
| 12-13 | H1 test version: dimensions, flaws, 34 Hz test |
| 14-15 | H2 and H3 gimbal versions and their flaws |
| 15-16 | H4 on Orthros and Serenade, match video links |
| 16 | Summary, design advice and outlook |
| 17 | Postscripts with later results |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
