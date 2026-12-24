# Friction Wheel Shooter Design Summary, SPR, China University of Petroleum (Beijing), 2015

<!-- source: https://bbs.robomaster.com/article/939 -->
<!-- section: mechanical/shooter -->
<!-- about: Short 2015 paper on a 17 mm friction wheel shooter: polyurethane versus silicone wheels, wheel gap, vibration, inertia and barrel choice. -->

A 4-page paper by the 2015 captain of team SPR on their 17 mm friction wheel shooter: motor, wheel material, gap, inertia and barrel. It is old: later seasons cap muzzle speed, so its 50 m/s target no longer applies, but the reasoning on wheels and vibration still helps.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201508/22/092421t2tzgmq6whxkmwh2.attach/2015%E4%B8%AD%E7%9F%B3%E6%B2%B9%E6%91%A9%E6%93%A6%E8%BD%AE%E5%8F%91%E5%B0%84%E6%9C%BA%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%80%BB%E7%BB%93.pdf) · [Forum post](https://bbs.robomaster.com/article/939) · 4 pages · SPR, China University of Petroleum (Beijing) · 2015

## Key points

- Speed target: about 50 m/s, from a flat shot leaving at 400 mm height and reaching a base 14 m away (half of the 28 m field). Air drag is ignored in this estimate.
- The team chose a single pair of friction wheels after many tests. Belts give longer contact but lose efficiency at high speed; multi-stage wheels would add speed, but one good stage was judged enough.
- Motor: DJI 2312 outrunner, 960 KV, with a 20 A ESC at 11.1 V, for about 10,656 rpm unloaded. With the 35 mm wheel radius we calculate a rim speed near 39 m/s, below the paper's own 50 m/s target.
- The official silicone wheels (about Shore 50-60) swelled at high speed because silicone is too soft, causing vibration and unstable shots. Larger rings came off unless held by steel wire, and wire winding did not work well either.
- Their fix was polyurethane bonded to a metal core, using the process for industrial rubber-covered rollers. It bonds firmly and resists wear and tearing.
- Final setup: Shore 65 polyurethane with 12 mm between the wheels, which implies about 5 mm of compression on a 17 mm projectile. It came from tests of four hardness grades, plotted as range against wheel spacing.
- Vibration: an off-center wheel shakes hard at speed, so symmetry must be precise. The author also blames resonance for projectiles that stall when fed too slowly. Match wheel speed to the mechanism; faster is not always better.
- Wheel inertia should be high enough that a shot barely slows the wheel, but low enough for the motor to start. Theirs is 50 g, 35 mm radius, 12 mm wide: about 3.06e-5 kg m^2.
- Motor check: the propeller this motor normally drives has about 6.24e-5 kg m^2 of inertia, roughly double the wheel's, so the team accepted the motor as strong enough.
- Barrel: a side-vented barrel made of plates was considered to cut drag, but tests showed the airflow effect was negligible, and plates were hard to align and bent easily. They used standard aluminum tube, smoothed inside and black anodized.
- The author admits that theory and test data are thin. No measured muzzle speed or spread is given, and airflow around the wheels was not studied.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Launch methods compared, 50 m/s speed target |
| 1-2 | Friction wheel model, belt and multi-stage options |
| 2 | Motor choice and why silicone wheels swell |
| 3 | Polyurethane wheels, vibration, hardness and spacing tests |
| 3-4 | Wheel inertia calculation and motor check |
| 4 | Barrel options and conclusions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
