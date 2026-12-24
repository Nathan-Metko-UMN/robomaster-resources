# Dalian University of Technology hero: light chassis layout and two-wheel shooter tests (RM2025)

<!-- source: https://bbs.robomaster.com/article/803404 -->
<!-- section: mechanical/hero -->
<!-- about: Dalian University of Technology's 2025 hero: carbon plate chassis using armor brackets as structure, plus detailed two-friction-wheel lob shot tests on spread, wear and muzzle speed. -->

Open-source mechanical write-up by the Ling BUG team of Dalian University of Technology on its 2025-season hero robot. The first third covers a carbon plate chassis that uses armor plate brackets as structure; the rest is a detailed test log of a two-friction-wheel 42 mm shooter for lob shots.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d17813f06d7b4b978b90f05c2c54f6e41755670369524/%E5%88%9B%E6%96%B0%E9%9B%86%E6%88%90%E8%BD%BB%E9%87%8F%E5%8C%96%E8%BD%A6%E8%BA%AB%E5%B8%83%E5%B1%80%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E5%8F%8A%E5%8F%8C%E6%91%A9%E6%93%A6%E5%8F%91%E5%B0%84%E6%B7%B1%E5%85%A5%E6%B5%8B%E8%AF%95.pdf) · [Forum post](https://bbs.robomaster.com/article/803404) · 32 pages · Ling BUG, Dalian University of Technology · 2025

## Key points

- Robot figures: 19.5 kg, center of mass 230 mm above ground, 560 x 460 x 450 mm, 4 m/s top speed, pitch from -18 to 52 degrees, 80 projectiles, 18-wire slip ring. The 3 Hz maximum lob rate is listed for a three-friction-wheel version.
- The chassis drops the usual aluminum square tube frame, which splits up the interior. Three carbon plate layers form a box so bending loads become tension and compression in the plates, and round carbon tubes take the sideways bending.
- Armor plate brackets are mandatory weight with spare strength, so they serve as uprights between the plate layers. The rear suspension and the ramp-jump anti-tip wheels also feed their loads into them.
- Service access: armor plates held by two screws, plus 1 mm carbon panels, act as a removable skin over the electronics. Detailed models of nearly all electronics were in the CAD assembly, with power and signal wires routed on separate layers.
- Smooth feeding is treated as a must for steady two-wheel muzzle speed. The team packed the ammo path with the smallest bearings it could, put self-lubricating PTFE pieces at bends and gaps, and added a guard so projectiles do not wedge against the sloped armor plate.
- For lob shots the feeder turns as slowly as is acceptable. It first reverses to a hard stop and then advances, which gives a repeatable preload position without a dual-encoder motor and fixed double shots and varying delay.
- Temperature matters: with the same settings, muzzle speed was 14.8 at 20 C and 16.3 at 24 C (presumably m/s). They test at 20-23 C to match the venue and carry a digital thermometer on the robot.
- Projectile condition matters: worn ones varied by about +/-0.1 in muzzle speed, new degreased ones stayed within +/-0.05. Golf balls leave heavy residue and fly differently, so the team rejects them for lob tests.
- Sideways spread was traced to wheel runout from poor clamping during turning, uneven rubber hardness (up to 5A around one wheel) and off-center preload. Two wheels of different but uniform hardness only gave a constant offset.
- Straight wheels wore in a W shape, blamed on too small a wheel gap and soft rubber. Concave wheels spread the pressure evenly; a softer set showed no wear after 5000 shots when the other parameters suited it.
- Rubber that is too hard strips projectile skin onto the wheel, so the advice is softer, thicker rubber. A two-layer wheel, hard inside and soft outside, cut residue but was hard to make evenly and spread about 1.5 m at 17 m.
- Result: 18.8 +/-0.1 muzzle speed at 20 C with wheels 6 mm smaller in diameter than at the start. The single-shot stop is retracted for lob shots so a V-groove alone centers the projectile; the groove is hand-sanded until drag on both wheels matches.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Design idea and robot specification table |
| 2-5 | Carbon box chassis, armor bracket structure, suspension |
| 6-8 | Magazine, wiring layout and quick-service panels |
| 9-10 | Ammo path bearings and self-lubricating inserts |
| 10-11 | Two-axis sight with 6x telescope for lob shots |
| 12-15 | Feeder smoothness, jams, preload position and speed |
| 15-18 | Test stand, chassis play, temperature and projectile condition |
| 19-22 | Causes of sideways spread |
| 22-23 | Causes of muzzle speed variation |
| 23-26 | W-shaped wear and the case for concave wheels |
| 26-29 | Projectile residue, rubber softness, two-layer wheels |
| 29-31 | Tuning hardness, diameter, single-shot stop and V-groove |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
