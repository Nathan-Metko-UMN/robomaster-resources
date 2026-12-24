# SolidWorks Simulation training, part 2: size and topology optimization (RM2020 livestream 4)

<!-- source: https://bbs.robomaster.com/article/6883 -->
<!-- section: mechanical/design-skills -->
<!-- about: Short official RM2020 slides on size optimization, topology optimization and report export in SolidWorks Simulation. -->

Slides (21 pages) for the second finite element analysis lesson in the official RoboMaster 2020 livestream series, given on 2 January 2020 by a trainer from a SolidWorks reseller in Shenzhen. It teaches general CAD skills, not a specific robot, so rule changes do not affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202001/06/111558wzzi5o355j792j2z.attach/RoboMaster2020%20%E7%9B%B4%E6%92%AD%E7%AC%AC%E5%9B%9B%E6%9C%9F%EF%BC%9A%E4%BB%BF%E7%9C%9F%E5%88%86%E6%9E%90%E5%9F%B9%E8%AE%AD%EF%BC%88%E4%B8%8B%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/6883) · 21 pages · 2020

## Key points

- A SolidWorks design study needs three inputs: variables (dimensions allowed to change), constraints (limits on results such as stress or deflection) and one goal. Each study can have only a single goal.
- The worked sizing example is a press: make it as light as possible while von Mises stress stays at or below 100 MPa, deflection at or below 1 mm, and first natural frequency at or above 80 Hz.
- The starting press design peaks at 63 MPa and 0.33 mm, well inside the stress and deflection limits, so there is room to remove mass. The slide text gives no value for its starting natural frequency.
- One slide introduces response surface methodology: run a planned set of trials, fit a quadratic regression, then find the best parameters from the fit. It names central composite and Box-Behnken designs.
- The topology example is a bridge under a 1000 N load, introduced by asking why most bridges are arched.
- The last section shows where to set report options and export a study report from SolidWorks Simulation.
- The slides are mostly headings and screenshots. The optimization steps, final press result and topology settings have almost no text, so the spoken lesson is needed for the full method.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Why optimize, and the three inputs: goal, variables, constraints |
| 7 | Response surface methodology |
| 8-11 | Press example: limits, starting results, setup steps, optimized result |
| 13-16 | Bridge topology optimization and practice question |
| 18-19 | Report options and export |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
