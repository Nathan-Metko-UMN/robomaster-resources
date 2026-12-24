# SolidWorks standardized design training, part 2 (RM2020 livestream lecture 6)

<!-- source: https://bbs.robomaster.com/wiki/697214/6951 -->
<!-- section: mechanical/design-skills -->
<!-- about: Lecture slides on SolidWorks habits for sketches, parts, mates, and choosing bottom-up or top-down assembly design. -->

Slides for the sixth RoboMaster 2020 online lecture, given 14 January 2020 by a trainer from a SolidWorks reseller and hosted by the RoboMaster organizing committee. General CAD practice, not tied to any robot or rule set, so it has not aged with the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202001/14/214953vmmio7r4e4yezqzg.attach/RoboMaster%202020%E7%9B%B4%E6%92%AD%E5%B0%8F%E8%AE%B2%E5%A0%82%E7%AC%AC%E5%85%AD%E6%9C%9F%20%E6%A0%87%E5%87%86%E5%8C%96%E8%AE%BE%E8%AE%A1%E5%9F%B9%E8%AE%AD%EF%BC%88%E4%B8%8B%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/6951) · 20 pages · 2020

## Key points

- Keep sketches simple and avoid sketch patterns, because patterned sketches are awkward to resize later.
- Add geometric relations first and dimensions second, and aim for a fully defined sketch.
- Make the first dimension a length, not an angle: the first length dimension scales the whole sketch in proportion.
- To find what is under-defined, look for blue lines first, then for points or lines with no fixed position. Fully Define Sketch is suggested for simple sketches, and SketchXpert for repairing errors.
- Save repeated sketch geometry as a block (.sldblk): it moves as one entity, needs fewer dimensions in layout sketches, and editing it updates every instance.
- Orient a part so its model front view matches the front view of the final drawing; standard views then work directly and save drawing time.
- Three ways to build a part: revolve (fast, easy to change), stacking features like blocks (simple to think through, tedious to resize), and following the machining sequence (easiest to revise later).
- In assemblies, prefer face-to-face mates and fall back to edges when faces do not meet cleanly. Hold Ctrl to pick the faces, then release it to get the quick mate menu.
- Bottom-up design is easier for beginners and lighter on the computer, but a change to one part does not update related parts.
- Top-down design passes a layout change through to parts and drawings, but the web of references can become uneditable if the initial layout is poor, so it needs a skilled lead designer.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Sketch workflow, sketch states and finding under-defined geometry |
| 9-10 | 3D sketches for sweeps and piping; sketch blocks |
| 11 | Five sketching tips |
| 12-13 | Part orientation and three modeling approaches |
| 14 | Mate types and assembly tips |
| 15-17 | Bottom-up versus top-down design, with three top-down methods named |
| 18 | SolidWorks Costing for production cost estimates (heading only, little detail) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
