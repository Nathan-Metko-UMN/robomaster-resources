# Product Design for Manufacture and Assembly, 3rd ed. (Boothroyd et al.), Chinese edition

<!-- source: https://bbs.robomaster.com/wiki/4571/9619 -->
<!-- section: mechanical/design-skills -->
<!-- about: Chinese edition of a standard textbook on designing parts that are cheap to make and quick to assemble, with time data, wiring and circuit board chapters. -->

Chinese translation of an engineering textbook, shared on the RoboMaster forum in February 2024. It is not about robots. English readers should get the original English edition. Based on PDF pages 3-269 of 603, partly shortened; later chapters cover machining, molding, sheet metal, casting and forging.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202402/29/152048scypiy8kcyjnpqqk.attach/%E9%9D%A2%E5%90%91%E5%88%B6%E9%80%A0%E5%8F%8A%E8%A3%85%E9%85%8D%E7%9A%84%E4%BA%A7%E5%93%81%E8%AE%BE%E8%AE%A1.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4571/9619) · 603 pages

## Key points

- Core test for cutting part count: keep a part separate only if it moves relative to its neighbours, must be a different material, or must come apart so other parts can be assembled. Anything else is a candidate for merging.
- Worked example, a motor drive on guide rails: the redesign goes from 19 parts to 7 and from 160 s to 46 s of assembly. The theoretical minimum is 4 parts. Most of the saving came from cheaper parts, not from faster assembly.
- Assembly efficiency = minimum part count x 3 s / estimated assembly time. The motor drive starts at only 7.5%. In a second example, a controller, the redesign reaches 19% and 77.93 s after removing 133.8 s of work.
- Fastening methods ranked from cheapest to most expensive for manual assembly: snap fit, plastic bending, rivet, screw. The book also advises assembling from above, making parts locate themselves, and not turning the assembly over midway.
- Chamfers: on both pin and hole, a width of about 0.1 x diameter at under 45 degrees works best, and wider gains little. If only one part gets a chamfer, put it on the pin. With tight clearance, a curved chamfer beats a conical one.
- Tool access: an obstruction more than 16 mm from the screw hole centre does not slow starting the screw. With open access, a blocked view adds about 1.5 s. Working around an obstacle can add about 4 s with a socket wrench.
- Small parts: flat parts thicker than 2 mm are easy to pick up, while parts under 2 mm in size usually need tweezers. Symmetry matters too: the less a part must be rotated to fit, the faster it is handled.
- Wiring can dominate assembly. In one control unit, hand soldering took about half of the 260 min and mechanical wire fastening another 31%. In a decoder, wires and board jumpers took 68% of assembly time; the suggested fixes are merging its circuit boards and avoiding jumpers.
- Time to attach one terminated wire: quick disconnect 5.4 s, fork terminal on a block 12.5 s, ring terminal on a block 22.8 s, screw 17.1 s, screw plus nut 24.7 s.
- Circuit boards: on one small board, a single connector inserted and soldered by hand cost $1.97 of the $5.10 total assembly cost. Avoid parts that must be hand-soldered after the main soldering step.
- Process choice depends on volume. For a sample connecting rod, powder metallurgy is cheapest above about 20,000 pieces and hot forging below that, but at very low volume machining wins. That last case is the one closest to a student team.

## Where to look

| Pages | Topic |
|---|---|
| 10-16 | Table of contents |
| 26-51 | Ch. 1: what DFMA is, motor drive example, company results |
| 52-93 | Ch. 2: choosing materials and processes |
| 57-64 | Process table: size limits, tolerances, surface finish |
| 94-98 | Ch. 3: manual assembly guidelines with figures |
| 100-105 | Assembly efficiency formula and time tables |
| 111-115 | Chamfers, insertion time, avoiding jams |
| 116-118 | Screw and rivet access, blocked view |
| 121-128 | Controller redesign example and further guidelines |
| 147-191 | Ch. 4: electrical connections and wire harnesses |
| 192-227 | Ch. 5: automatic and robot assembly |
| 228-267 | Ch. 6: circuit board design and assembly cost |
| 268-269 | Ch. 7 begins: design for machining |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
