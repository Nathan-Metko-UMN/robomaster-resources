# Mecanum wheel roller profile derivation, Sichuan University Huoguo team, RM2018

<!-- source: https://bbs.robomaster.com/article/4795 -->
<!-- section: mechanical/chassis -->
<!-- about: Derives the exact roller profile of a 45-degree mecanum wheel and gives parametric equations to enter in SolidWorks. -->

A 5-page geometry note by Sichuan University's Huoguo (Hotpot) team, dated 17 November 2017 and shared with its RM2018 sentry mechanical release. It derives the exact curve of a mecanum wheel's small rollers and shows how to draw it in SolidWorks. The math does not depend on season rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201808/25/161801pzx3x3dgxughyfnv.attach/%E9%BA%A6%E5%85%8B%E7%BA%B3%E5%A7%86%E8%BD%AE%E5%8F%82%E6%95%B0%E6%8E%A2%E7%B4%A2.pdf) · [Forum post](https://bbs.robomaster.com/article/4795) · 5 pages · Huoguo (Hotpot) team, Sichuan University · 2018

## Key points

- Purpose: get a correct roller shape for CAD or for 3D printing your own mecanum wheels. The hub is left out because the author considers it easy.
- Inputs are the wheel radius R and the distance H between the wheel axis and the roller axis, with rollers at 45 degrees. The output is the roller radius r at distance s from the roller's middle.
- Ready-to-use result, with t as the parameter: s = (R sin t + H tan t)/sqrt(2) and r = sqrt(1 + cos^2 t) * (R - H/cos t)/sqrt(2). The limit is t_max = arctan(sqrt(R^2 - H^2)/H), where r reaches zero.
- Common mistake it corrects: a wheel model from a forum took the roller outline from where a plane through the roller axis cuts the 45-degree cylinder. The true radius at each section is that of the circle tangent to the cut outline, which is smaller.
- The author accepts the simpler, incorrect outline as an approximation for small model wheels only.
- Two derivations are given, one using a length b along the wheel axis and one using the ellipse angle. The author states that they give the same answer.
- Worked example: R = 125 and H = 100 give t_max = 0.6435 rad. The curve is drawn from -0.6 to 0.6 with SolidWorks' parametric equation-driven curve, then closed and revolved. The range must stay within t_max or the model fails.
- Check: a circle of diameter 250 is sketched on a plane at 45 degrees to the roller, centered 100 from the origin. The roller outline matches it when zoomed in. This is a CAD check only; no printed wheel or load test is reported.
- Limits: there is nothing on roller count, end gaps, bearings, rubber material or hub design. The ellipse and tangent-line equations on page 3 appear to contain typos, so rely on the final formulas.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Definitions of R and H, and the common outline mistake |
| 2 | Geometry figures |
| 3 | Intersection proof and first derivation |
| 3-4 | Second derivation and final formulas |
| 4 | SolidWorks equation entry with example values |
| 5 | CAD check against the wheel circle |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
