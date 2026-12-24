# Part Design and Lightweighting, FYT Team, Central South University (RM2025 training slides)

<!-- source: https://bbs.robomaster.com/article/345274 -->
<!-- section: mechanical/design-skills -->
<!-- about: Training slides from Central South University on designing custom brackets and motor mounts for manufacture, and choosing lightening-hole shapes for plates and tubes. -->

Slide deck 10 of a mechanical group training set for new members, by the FYT team at Central South University, dated December 2024 (2025 season). It covers designing custom parts around how they are made, two bracket exercises, and how to pick lightening-hole shapes.

[Chinese PowerPoint file](https://bbs-web-static.robomaster.com/bbs-prod/80ed54bf979148599eff33102589aeec/10_%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%AE%BE%E8%AE%A1_%E9%9B%B6%E4%BB%B6%E8%AE%BE%E8%AE%A1%E5%92%8C%E8%BD%BB%E9%87%8F%E5%8C%96.pptx) · [Forum post](https://bbs.robomaster.com/article/345274) · 23 slides · FYT, Central South University · 2025

## Key points

- Main rule of the deck: never design a part without knowing how it will be made. For FDM prints, settle print direction, supports, infill, tolerance allowance and material first; resin prints are weaker, while FDM surfaces are rougher.
- For CNC parts, plan the milling or turning direction, cutter choice, order of operations, accuracy, surface finish and material before finalizing the shape.
- Suggested workflow: define the function and a first material, design the main functions, balance them against each other, optimize for manufacturing, then check the part. The deck stresses that there is no single correct answer.
- Bracket example 1: two equal, perpendicular aluminum square tubes are held by carbon fiber plates with an aluminum corner bracket between them. This suits high loads, impacts and accurate positioning on joints that are rarely changed.
- Bracket example 2: a 15 mm tube joins a 20 mm tube through a 3D-printed bracket. That is acceptable because the joint carries little load and mainly needs to be light and easy to make.
- Motor mount exercise: fix an M2006 motor to an aluminum tube and locate its shaft. The mount must also take impacts, protect the motor, stay simple and light, swap quickly, be fast to make, avoid injuring people and look tidy; one CNC or printed layout is shown.
- Lighten plates only after the outline and hole positions are fixed, then choose the pattern from the loads. Remove as much as possible while keeping sensible margin, and stop when the part is good enough.
- Triangle-like holes: line up the remaining ribs with the load paths so each rib works in pure tension or compression. Edges may be curved.
- Four-sided holes fit between regular hole patterns or in lightly loaded areas. Round their corners, because stress concentrates there.
- Honeycomb patterns are for large areas that carry no load, such as hatch covers, the middle of a base plate or back panels. Keep the cells dense; scattered hexagons miss the purpose.
- Round holes spread stress evenly and suit large aluminum square tubes, keeping good bending and compression strength in two directions, as well as gears and sprockets. Slots suit links, rails, ring parts and plates that carry no load, but should be avoided on square tube.
- For parts with many holes or complex loads, analyze the load and mix hole types so ribs follow the load paths, while leaving clearance for moving parts and wiring.

## Where to look

| Slides | Topic |
|---|---|
| 2-5 | 3D printing and CNC: processes and design checks |
| 6-8 | Corner bracket: functions, needs and existing designs |
| 9-11 | Bracket for 15 mm and 20 mm tubes: modeling, trade-offs, manufacturing |
| 12-13 | M2006 motor mount exercise |
| 14 | Overall design workflow |
| 15-16 | Plate lightening principles and triangle-like holes |
| 17-18 | Four-sided holes |
| 19 | Honeycomb patterns |
| 20 | Round holes |
| 21 | Slots |
| 22 | Mixed, load-based hole patterns |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
