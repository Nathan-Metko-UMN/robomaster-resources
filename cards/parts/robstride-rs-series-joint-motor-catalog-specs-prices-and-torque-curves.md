# RobStride RS series joint motor catalog: specs, prices and torque curves (December 2026)

<!-- source: https://github.com/RobStride/Product_Information -->
<!-- section: parts/motors -->
<!-- about: RobStride catalog of nine integrated joint motors from 5.5 to 120 N.m peak, with prices, weights, torque-speed curves and overload times. -->

Manufacturer catalog from RobStride Dynamics (Beijing) for nine integrated joint motors: RS00, 01, 02, 02 IP67, 03, 04, 05, 06 and 10P. Each has a list price, dimension drawing, spec table, torque-speed curves and overload times. It is not RoboMaster-specific. The file name is dated 2026-12-08.

[Chinese PDF](https://raw.githubusercontent.com/RobStride/Product_Information/main/%E7%81%B5%E8%B6%B3%E6%97%B6%E4%BB%A3RS%E7%B3%BB%E5%88%97%E4%BA%A7%E5%93%81%E8%A7%84%E6%A0%BC%E4%BB%8B%E7%BB%8D%282026.12.08%29.pdf) · [Repo](https://github.com/RobStride/Product_Information) · 38 pages

## Key points

- Small models, price and rated/peak torque: RS05 499 yuan, 1.8/5.5 N.m, 243 g. RS00 598 yuan, 5/14 N.m, 310 g. RS01 599 yuan and RS02 699 yuan, both 7/17 N.m, 395 g and 418 g.
- Large models, price and rated/peak torque: RS06 849 yuan, 11/36 N.m, 615 g. RS10P 859 yuan, 14/42 N.m, 460 g. RS03 999 yuan, 21/60 N.m, 928 g. RS04 1199 yuan, 40/120 N.m, 1510 g.
- RS10P has the highest peak torque per mass of the range, about 91 N.m/kg by our math, against about 79 for RS04. The cost is speed: its 25:1 reduction ratio limits it to about 125 rpm with no load.
- RS05 and RS06 are the fastest at about 480 rpm no-load. RS02 reaches 410 rpm, RS00 and RS01 315 rpm, RS04 200 rpm and RS03 195 rpm. RS06 still turns at 280 rpm under its full 36 N.m peak load.
- RS01 and RS02 share the 7.75:1 ratio, winding data and torque. RS01 is rated at 36 V (15-48 V range) with one encoder; RS02 is rated at 48 V (15-60 V) with two. All other models are also 48 V rated, 15-60 V, with two encoders.
- Rated torque assumes the motor is bolted to an aluminum heat-sink plate, from 150 x 150 mm on small models to 345 x 345 mm on RS04. RS04 drops from 40 to 35 N.m on a 220 x 200 mm plate, so a poorly cooled mount will give less.
- Continuous stall torque is well below the rated figure: RS00 3.6, RS01 and RS02 6, RS03 13, RS04 28.5, RS05 1.2, RS06 8 and RS10P 9.5 N.m. Use these numbers for joints that hold a load still, such as arms or legs.
- Peak torque at stall lasts about 1 s on RS03, RS04, RS05, RS06 and RS10P, 1.5 s on RS00, and 6 s on RS01 and RS02. While turning, peak lasts longer: 13 s on RS03, 5 to 10 s on RS04, 4 s on RS06 and RS10P.
- All models speak CAN 2.0, and all except RS01 also support CAN FD. All use FOC drive and machined steel planetary gears. The IP67 version of RS02 costs 300 yuan more (999) and weighs about 100 g more (520 g).
- The last-page comparison table disagrees with the spec pages. It lists a newer RS00 with 6/17 N.m at 330 g, and lighter weights for several models, such as RS05 at 191 g instead of 243 g. Confirm the version and weight with the seller.

## Where to look

| Pages | Topic |
|---|---|
| 2-5 | RS00: drawing, specs, curves |
| 6-9 | RS01: drawing, specs, curves |
| 10-13 | RS02: drawing, specs, curves |
| 14-17 | RS02 IP67: drawing, specs, curves |
| 18-21 | RS03: drawing, specs, curves |
| 22-25 | RS04: drawing, specs, curves for two heat-sink sizes |
| 26-29 | RS05: drawing, specs, curves |
| 30-33 | RS06: drawing, specs, curves |
| 34-37 | RS10P: drawing, specs, curves |
| 38 | Comparison table: size, torque, speed, weight, voltage, CAN type |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
