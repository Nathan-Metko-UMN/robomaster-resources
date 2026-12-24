# Hobby servo control with an STC12 (8051) microcontroller: ball-dropping robot example, 2013 paper

<!-- source: https://bbs.robomaster.com/article/2171 -->
<!-- section: embedded/drivers -->
<!-- about: Short 2013 article on hobby servo PWM (20 ms period, 0.5 to 2.5 ms pulse) with partial 8051 code for a two-gate ball dropper. -->

Two-page 2013 journal article from a vocational college in Ningxia, reposted for RoboMaster readers in 2016. It explains hobby servo PWM and shows partial 8051 C code for a two-servo ball dropper. It is not about a RoboMaster robot, and the chip is old.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201602/17/103922cf4y9tn289j4s8vy.attach/%E8%88%B5%E6%9C%BA%E5%9C%A8%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E4%B8%AD%E7%9A%84%E5%BA%94%E7%94%A8%E5%8F%8A%E7%BC%96%E7%A8%8B%E6%96%B9%E6%B3%95_%E7%A7%A6%E8%90%8D.pdf) · [Forum post](https://bbs.robomaster.com/article/2171) · 2 pages

## Key points

- Servo signal used: 20 ms period with a high pulse of 0.5 to 2.5 ms for 0 to 180 degrees. Angle = 180 x (pulse in ms - 0.5) / 2, so 1.5 ms is 90 degrees.
- Ball release uses two servo-driven gates, one above the other, for 6 balls. The lower gate opens to drop one ball and closes, then the upper gate opens to let the next ball down and closes. The same idea could suit a simple one-at-a-time feed.
- Example timing: the lower gate blocks at 130 degrees and retracts at 70 degrees. The main program waits 800 to 850 ms after most gate moves, and allows 10 s at the start for loading balls.
- PWM is made in software on an STC12C5A60S2 at 12 MHz. 16-bit timers T0 and T1 each drive one servo, on pins P3.6 and P3.7. With the clock divided by 12, one timer count is 1 us, and each 20 ms period is split into a high part and a low part.
- Our check of the code: the printed T0 interrupt always reloads the low-phase time (20000 - a) and never the high-phase time (a), so as printed it does not repeat a correct 20 ms servo signal. Do not copy it unchanged.
- Our check of the code: 2000/180 is integer division in C and gives 11, not 11.11, so 130 degrees becomes 1930 us instead of about 1944 us. Negating the high and low timer bytes separately also shortens the first pulse by about 256 us.
- The listing is incomplete: the timer 1 interrupt, the second servo's functions, the delay function and the line-following code are not shown. On a modern controller, hardware timer PWM with the same pulse widths is simpler.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Servo structure, working principle and pulse-to-angle formula; the end of an unrelated article on motor energy saving also appears on this page |
| 2 | Timer method, two-gate ball dropper sequence, partial C code and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
