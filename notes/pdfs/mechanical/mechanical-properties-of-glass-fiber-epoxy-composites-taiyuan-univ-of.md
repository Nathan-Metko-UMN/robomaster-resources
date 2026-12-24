# Mechanical Properties of Glass Fiber/Epoxy Composites (Taiyuan Univ. of Tech. thesis, 2018)

<!-- source: https://bbs.robomaster.com/article/5464 -->
<!-- section: mechanical/manufacturing -->
<!-- about: 2018 thesis with measured strength of glass fiber/epoxy in tension, compression, heat and impact, useful as background for fiberglass plate parts. -->

A 2018 master's thesis from Taiyuan University of Technology that tests glass fiber/epoxy in compression, tension, impact and nanoindentation. It was attached to a February 2019 forum post on finite element analysis of 3240 epoxy board. It is general materials research, not a RoboMaster design document.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/09/143642t2021af5a2x8858f.attach/%E7%8E%BB%E7%92%83%E7%BA%A4%E7%BB%B4/%E7%8E%AF%E6%B0%A7%E6%A0%91%E8%84%82%E5%A4%8D%E5%90%88%E6%9D%90%E6%96%99%E5%8A%9B%E5%AD%A6%E6%80%A7%E8%83%BD%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/5464) · 69 pages

## Key points

- Samples were machined round bars with 55, 75 and 95 wt.% glass, each grade from a different supplier. Differences between grades may therefore reflect more than glass content.
- Tensile yield strength at 20.3 C rose with glass content: about 297 MPa at 55%, 398 MPa at 75% and 761 MPa at 95%. All three grades broke in a brittle way on reaching it, with no plastic warning.
- Compressive yield strength at 20.3 C did not follow that order: about 431 MPa at 55%, 781 MPa at 75%, but only 234 MPa at 95%. The 95% grade deformed plastically after yield; the other two fractured.
- Heat costs a lot of compressive strength. At 50 C the 55% grade fell from 431 to 270 MPa and the 75% grade from 781 to 508 MPa, more than a third lost. At 110 C the 55% grade kept only 150 MPa.
- Tension was less heat-sensitive in the 75% grade: 398 MPa at 20.3 C, 359 MPa at 50 C and 266 MPa at 90 C. The 55% grade dropped from 297 to 208 MPa at 50 C and 130 MPa at 110 C.
- Impact compression tests on the 75 and 95% grades used a split Hopkinson bar at strain rates of about 280 to 770 per second. The 75% grade stayed near 534 to 563 MPa up to 669/s, then read 1181 MPa at 773/s. The author concludes that rate sensitivity appears only above a threshold.
- Under impact the 75% samples shattered, leaving glass powder, while the 95% samples bulged and sheared. The author reads this as higher glass content adding some toughness.
- Nanoindentation showed stiffness, hardness and creep resistance all improving with glass content. The slope of contact stiffness against depth rose from 93 to 118 to 191 N/m per nm for 55, 75 and 95%.
- Limits for robot design: the thesis never names 3240 board, does not report fiber direction, and shows elastic modulus only in graphs, not tables. Use its numbers for trends, and get plate values from a supplier datasheet or your own test.
- The summary says lower glass content means lower strength, but the thesis's own compression table contradicts this for the 95% grade. Check the tables rather than relying on the conclusions.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | English abstract |
| 11-20 | Background on epoxy, glass fiber types, molding methods and prior studies |
| 21-24 | Room-temperature compression: samples, setup, strength table |
| 24-26 | Compression at 50 to 110 C, strength tables |
| 26-28 | ZWT viscoelastic material model and fitted parameters |
| 29-31 | Room-temperature tension and strength table |
| 31-33 | Tension at 50 to 110 C, strength tables |
| 35-38 | Split Hopkinson bar theory |
| 38-41 | Impact test setup, curves and yield stress tables |
| 41-43 | ZWT model fits for impact data |
| 43-45 | Failure photos and strain-rate sensitivity |
| 47-51 | Nanoindentation theory |
| 51-56 | Nanoindentation stiffness, modulus and hardness results |
| 56-59 | Creep results and chapter summary |
| 61 | Overall conclusions |
| 63-66 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
