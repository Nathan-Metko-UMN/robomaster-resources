# Sichuan University Cihai Huoguo (SCURM) 2021 dart body design notes

<!-- source: https://bbs.robomaster.com/article/8463 -->
<!-- section: mechanical/dart -->
<!-- about: Sichuan University's 2021 log of an unguided dart body: fin shapes, center of gravity, wall thickness and durability across versions V1.4 to V1.8. -->

Short design log by Sichuan University's RoboMaster team for its third-generation 2021 dart: a purely mechanical, unguided dart that hit the outpost. It covers the dart body and fins only, not the launcher. It dates from 2021, so check size, weight and trigger rules against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/26/133306gmf4falfs85czmol.attach/%E5%9B%9B%E5%B7%9D%E5%A4%A7%E5%AD%A6%E7%A3%81%E6%B5%B7%E7%81%AB%E9%94%85%E6%88%98%E9%98%9F2021%E8%B5%9B%E5%AD%A3%E9%A3%9E%E9%95%96%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8463) · 11 pages · Cihai Huoguo (SCURM), Sichuan University · 2021

## Key points

- The dart has no guidance. The launcher is aimed with a laser and the dart flies ballistically. The team credits luck for its outpost hit and says most other schools' darts landed more accurately.
- The design began about two weeks before the southern regional with three people left on darts, so the goal was only a dart that launches and has some chance of hitting.
- At roughly 15 m/s, the team judged wing lift negligible and dropped lifting and steering surfaces. What remains is an arrow-like body with stabilizing tail fins.
- V1.4 used removable fins, so one printed body could test many fin shapes without long reprints. Later versions fixed the fins to the body to remove assembly error between darts.
- Moving the battery put the center of gravity at 34% or 47.9% of the length. The forward position flew better, matching the roughly 33% the team found in its reading.
- Straight fins (V1.5) stopped the dart from spinning, but it flew poorly and landing points were inconsistent. The team went back to helical fins.
- Wall thickness: 0.8 mm was copied from Yunnan University, whose complete dart weighed about 60 g, but the team's own printer could not make it and the parts broke easily. 1.2 mm (V1.7) could still break when run over by a spinning robot or stepped on. Outsourced nylon and glass-filled nylon prints were also tried.
- The final V1.8 is a one-piece print with a solid front. The shell survived drops on concrete and only scuffed when jammed under a spinning infantry robot's suspension.
- The cost of V1.8 is balance: heavy tail fins leave the center of gravity near 47%, and some flights were unstable. The team accepted this because a broken dart would waste all its tuning.
- Fin tuning rule: a larger helix angle or fin area spins the dart faster and steadies it, but adds drag and shortens range. In CAD, change the helix diameter and pitch, then the cut that sets fin height and length.
- The attachments are described as CAD for the several third-generation versions, plus a slide deck on three dart concepts since 2020 with test videos and a launcher overview, but no launcher drawings.

## Where to look

| Pages | Topic |
|---|---|
| 3 | What is released, design goal and constraints |
| 4-6 | V1.4 removable fins, arrow analogy, center of gravity tests |
| 6-7 | V1.5 straight fins and why they were dropped |
| 7-8 | V1.6 and V1.7 two-piece bodies, wall thickness |
| 9 | V1.8 final solid dart and durability checks |
| 9-10 | Helical fin parameters to edit in CAD |
| 11 | Straight fin angle and area parameters |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
