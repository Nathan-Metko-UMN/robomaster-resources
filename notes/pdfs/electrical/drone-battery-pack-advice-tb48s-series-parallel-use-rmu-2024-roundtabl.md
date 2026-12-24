# Drone Battery Pack Advice: TB48S Series/Parallel Use (RMU 2024 Roundtable 03 slides)

<!-- source: https://bbs.robomaster.com/wiki/697214/9606 -->
<!-- section: electrical/power -->
<!-- about: Short slides on safe multi-battery drone packs: TB48S wiring order, matching old and new batteries, and node voltage monitoring. -->

Four slides from an RMU 2024 roundtable, dated 2024-02-07, on why multi-battery drone packs shut down or overheat in flight and how to prevent it. The example is a TB48S pack, two in series by three in parallel. No author team is named; check current drone battery rules before copying it.

[Chinese PowerPoint file](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/RM2024/%E6%97%A0%E4%BA%BA%E6%9C%BA%E7%94%B5%E6%B1%A0%E5%88%86%E4%BA%ABPPT.pptx) · [Forum post](https://bbs.robomaster.com/wiki/697214/9606) · 4 slides · not stated · 2024

## Key points

- Failures reported: packs cutting out in mid-air with charge left in some batteries, protection-board MOSFETs coming off after long flights, smart batteries smoking at rated load, and packs that cannot last a full match.
- Main cause given: uneven discharge. An old battery has higher internal resistance and less capacity, so its output collapses late in the discharge, trips a current protection and shuts the whole pack down.
- Second cause: the battery senses temperature at only two points, both on the cells. The protection board runs hotter than the cells during discharge, so it can overheat without triggering protection.
- Wiring order matters for a 2-series, 3-parallel TB48S pack. Paralleling first and then joining in series gives smaller cross-charging currents and fewer series nodes that can go out of balance than series strings in parallel.
- Do not mix old and new batteries in one pack. The slides advise against combining batteries whose production dates are more than six months apart.
- Capacity test: discharge each battery alone into a constant load close to real use. Keep it off the drone if it delivers under 75% of rated capacity, and keep batteries in one pack within 5% of each other.
- Also measure each battery with a four-wire internal resistance meter and group those with similar values. The slides give no numeric limit for the allowed difference.
- The TB48S does not auto-number itself when used in series, so its BMS cannot see the series node voltage. The drone's own electronics must measure it.
- Have the flight control board monitor bus voltage and as many series node voltages as possible. If a node drifts far from its ideal value, limit maneuvers to cut current, and have the operator fly gently until landing.

## Where to look

| Slides | Topic |
|---|---|
| 1 | Title slide |
| 2 | Reported failures, series-first versus parallel-first wiring, root causes |
| 3 | Sorting old and new batteries: date, capacity and resistance checks |
| 4 | Series node voltage monitoring and in-flight response |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
