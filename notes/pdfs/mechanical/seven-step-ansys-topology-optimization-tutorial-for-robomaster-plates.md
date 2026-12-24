# Seven-step ANSYS topology optimization tutorial for RoboMaster plates (2020)

<!-- source: https://bbs.robomaster.com/article/7057 -->
<!-- section: mechanical/design-skills -->
<!-- about: Short ANSYS topology optimization walkthrough for lightening robot plates, with mesh settings and a metal stand-in for carbon fiber. -->

A 7-page beginner walkthrough, dated February 2020, for lightening robot plates with ANSYS Workbench. The author shared it on the forum and says the material shortcut served them through the 2019 season. It depends on no game rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202002/13/232808bw1sn888uvlysd8g.attach/RM%E7%94%A87%E6%AD%A5%E8%B6%85%E7%AE%80%E6%98%8EANSYS%E6%8B%93%E6%89%91%E4%BC%98%E5%8C%96%E6%95%99%E7%A8%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/7057) · 7 pages · 2020

## Key points

- Workflow: a Static Structural analysis feeds Topology Optimization, and the redrawn part is then checked in a second Static Structural analysis.
- Carbon fiber shortcut: the optimizer cannot use layer data, so the author models the plate as a plain metal. Steel stands in for in-plane loads, such as an upright plate; weaker aluminum stands in where bending could cause delamination.
- The author admits this is less accurate than a proper composite analysis in ANSYS ACP, but reports no problems after using it for a year.
- Mesh rule of thumb: for typical RoboMaster plates about half a palm in size, apply a 2 mm element size to the whole model. An average Element Quality above 0.7 counts as acceptable.
- Results to check: total deformation, equivalent stress and safety factor. The author finds safety factor the clearest; the example plate starts at 15, which signals a lot of removable material.
- In the optimizer, the only setting changed is Retained Threshold, which controls how much material is removed.
- To get a usable part, export the result as STL and redraw it in SolidWorks, which the author prefers for simple plates. The alternative is to transfer it to a design validation system and clean it up in SpaceClaim.
- Gaps: loads and supports are left to other tutorials, and SpaceClaim cleanup and parameter optimization are not covered.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Workflow, carbon fiber substitution, material setup |
| 2 | Importing the geometry |
| 3 | Mesh size and quality check |
| 4 | Boundary conditions (brief) |
| 5 | Result types, safety factor, link to the optimizer |
| 6 | Retained Threshold, STL export, validation transfer |
| 7 | Checking the redrawn plate |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
