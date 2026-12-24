# SUSTech Raiders feeder wheel design and jam analysis, four generations (2019)

<!-- source: https://bbs.robomaster.com/article/6373 -->
<!-- section: mechanical/feeder -->
<!-- about: How SUSTech raised a 5-tooth 17 mm feeder wheel from 5 to 14 projectiles/s, with jam causes, a feed rate calculation and laser-cut acrylic construction. -->

Open-source write-up by the Raiders team of Southern University of Science and Technology (August 2019) on four generations of a 5-tooth, 17 mm feeder wheel for a bottom-fed infantry: why it jams, how to calculate its rate limit, and how to laser-cut it. It is a 2019 design, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/20/020220w195ovgglsiviuw6.attach/%E5%8D%97%E6%96%B9%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%E6%8B%A8%E5%BC%B9%E6%9C%BA%E6%9E%84%E6%80%9D%E8%B7%AF%E4%B8%8E%E8%AE%BE%E8%AE%A1%E5%BC%80%E6%BA%90-%E9%82%B9%E5%85%83%E6%B5%A9-%E6%B1%A4%E5%85%86%E6%81%92.pdf) · [Forum post](https://bbs.robomaster.com/article/6373) · 32 pages · Raiders, Southern University of Science and Technology (SUSTech) · 2019

## Key points

- Result: the stable feed rate rose from about 5 to about 14 projectiles/s (42 in 3 s) with the same 5 teeth. The introduction quotes 15/s as the peak. Remaining jams clear by reversing the motor for 0.1 s.
- Exit jams come from an acute angle between the wheel tooth and the exit guide, which clamps the projectile so that even reversing may not free it. Sweeping the teeth back and curving the exit keeps the angle obtuse; the team saw no exit jams after that.
- Comb layout: three stacked wheel plates interleave with fixed guide plates, so projectiles are pushed evenly over their height. A disc fixed under the wheel carries them round, which removes sliding on the floor and clearly cut drag.
- Generation 2 fed 28 projectiles in 5.4 s (5.2/s) with no gaps. The team's drop-time model gives 0.171 m/s wheel speed, about 1.08 rev/s, or 5.41/s, close to the test. The limit is the time a projectile needs to fall into the slot.
- Failed idea: widening the gap between teeth to allow more fall time made jams more frequent, because a second projectile enters the slot and the two lock together.
- Key fix in generation 4: a pre-rotation layer above the wheel, where friction brings projectiles up to wheel speed before they drop in. Theory for the related U-slot concept gave 93.6/s, so the real 14/s is far below the ideal.
- Generation 4 still jams at one spot, between the pre-rotation wall, the upper wheel plate and the upper exit guide. A 1 mm shield plate did not solve it: too large blocked feeding, too small did nothing, and some cracked.
- To stop projectiles bridging in the magazine, they add horizontal dividers that keep them in single layers; one plate 18 mm above the wheel suits any design. 10 cm vertical tubes plus the pre-rotation layer hold 42 projectiles ready.
- Parts are laser-cut acrylic layers stacked into a solid, which allows bearings and guides to be built in. Each generation took about 8 hours from idea to test. Two square locating pins drive the wheel, replacing a D-hole and screw that worked loose.
- Admitted limits: the generation 4 unit weighs 350 g, and was not designed for weight. For top feed or spinning robots they advise cutting weight and shortening the tubes; 2 mm walls would be enough and could halve the mass.

## Where to look

| Pages | Topic |
|---|---|
| 2-5 | How feeding works and the main causes of jams |
| 6-9 | Generation 1: comb wheel, carrier disc, layered laser-cut construction |
| 9-12 | Generation 2: obtuse exit angle, built-in guides, locating pins, test data |
| 12-16 | Calculation of the maximum feed rate |
| 16-19 | Generation 3: pre-loading tubes, divided magazine, failed wider gap |
| 20-24 | Generation 4: U-slot concept and pre-rotation layer |
| 25-27 | Remaining jam in generation 4 and ideas for generation 5 |
| 27-28 | Comparison with Tongji, Dalian Jiaotong and official feeder wheels |
| 29 | Q&A: weight, material, iteration time, mounting, limits |
| 30-32 | Summary, reference links and definitions of terms |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
