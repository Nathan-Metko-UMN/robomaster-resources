# Things About Mechanical Design: a senior machine designer's advice (forum share, 2015)

<!-- source: https://bbs.robomaster.com/article/1413 -->
<!-- section: mechanical/design-skills -->
<!-- about: General advice from a senior machine designer on part design, drawings, tolerances, materials and simple mechanisms; not specific to RoboMaster. -->

An 11-page, text-only essay by an experienced industrial machine designer, shared as a forum post dated November 2015. It covers what a designer should know and how a design should proceed. It is about machine tools, not RoboMaster robots, so no season rules apply.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/19/232345enpnnuu1zuppzug4.attach/%E5%85%B3%E4%BA%8E%E6%9C%BA%E6%A2%B0%E8%AE%BE%E8%AE%A1%E9%82%A3%E4%BA%9B%E4%BA%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/1413) · 11 pages

## Key points

- Before designing a part, check whether a specialist already sells one that does the job. The author names HIWIN, THK, FAG and FESTO, and expects designers to know supplier catalogs as well as the design handbook.
- Purchased steel stock often arrives thinner, narrower or shorter than the handbook size, so do not assume nominal dimensions when you design around it.
- Know roughly how each part will be machined before you release its drawing. Typical beginner errors are missing thread and grinding-wheel relief grooves, and needless IT6 or IT7 tolerances on shaft lengths.
- Think through shaft assembly. Two bearing seats far apart, with bearings that can only go on from one end, make a long and painful press fit. A shaft with an end thread also needs flats to hold it while tightening.
- Prefer simple motion. If servo motors with rolling linear guides and screws can do the job, the author advises against cams, complex linkages or incomplete gears, which are harder to make and service.
- Plan removal and maintenance before fixing a subassembly's structure. Wear parts and items that need frequent adjustment must be easy to reach; stripping the whole machine to change one V-belt is a bad design.
- Choose hole diameters that match standard drills and reamers, and tapers that match standard gauges, such as Morse, 7:24 or 1:50. Odd values like 7:23 or 1:47 leave you without off-the-shelf tools or gauges.
- Match heat-treatment notes to the material. The author's examples of unrealistic callouts are Q235 mild steel quenched to HRC60 and 45 steel at 58 HRC after quenching and tempering.
- Set datums by how the part works and is measured. A shaft may be ground between its end centers, but runout after assembly is checked about the axis through its two bearing seats, so the runout datum cannot be arbitrary.
- If two flanged parts do not line up, check your own drawing before blaming the shop: look for a missing locating spigot, a missing match-machining note or a missing hole position tolerance.
- Calculations fall into three groups: motion algorithms, physical loads and strength, and machining time and process parameters. Where calculation is hard, the author suggests measuring, for example output torque with a torque meter.
- CAD is only a tool, so spend the effort on the design idea rather than on modeling or rendering tricks. The author has little CAE experience, distrusts its sensitivity to material data, mesh and loads, and gives no guidance on it.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Handbooks, suppliers, raw stock, machine tools and assembly knowledge |
| 2-3 | Electrical, hydraulic and pneumatic basics; learning from everyday machines |
| 3-4 | Sheet metal, appearance, materials and heat treatment, CAD as a tool |
| 5-6 | Design process: overall concept, forming methods, machine layout |
| 6-7 | Subassembly structure, maintenance access, simple versus complex mechanisms |
| 7-8 | Part design: batch size, forming, fixtures, cutters, gauges, heat treatment |
| 8-9 | Drawings: handling conflicting requests, tolerances and datums |
| 9-11 | Calculation types, measuring instead of calculating, doubts about CAE |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
