# Quadrotor power supply design, thesis excerpt (Shanghai University, 2001-intake master's)

<!-- source: https://bbs.robomaster.com/article/54 -->
<!-- section: electrical/power -->
<!-- about: Short thesis excerpt on the 7.5, 5.0, 3.3 and 2.5 V supplies of a tethered quadrotor control board, with regulator choices and reasons. -->

Three-page excerpt (section 3.2.2) of a Shanghai University master's thesis by a student of the 2001 intake, on the power rails of a small four-rotor aircraft's control board. It is not a RoboMaster document; it was shared in a 2015 forum post of quadrotor papers. The parts and approach are dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/16/182358qychgycvvc8xaif5.attach/3.2.2%E7%94%B5%E6%BA%90%E5%8A%9F%E8%83%BD%E6%A8%A1%E5%9D%97%E8%AE%BE%E8%AE%A1.pdf) · [Forum post](https://bbs.robomaster.com/article/54) · 3 pages · Shanghai University (master's thesis, not a RoboMaster team document)

## Key points

- Four rails are defined: 7.5 V for the motors, 5.0 V for the angle and rate sensors, receiver and LEDs, 3.3 V for the microcontroller and LEDs, and a 2.5 V comparison voltage for the LM324 amplifier.
- Each motor was measured at 30 W. The author found no regulator chip able to supply that, and motor power tolerates poor regulation, so the 7.5 V comes over a cable from an external supply. The aircraft is therefore tethered.
- 5.0 V rail: L7805 linear regulator fed from 7.5 V, rated 5.0 V +/-0.2 V and up to 1.5 A, with temperature compensation and short-circuit protection. Decoupling capacitors sit on input and output (values appear to be 0.33 uF and 0.1 uF; the scan is unclear).
- 3.3 V rail: AS1117 (800 mA) in SOT-223, chosen over AS2830 (3 A) and S818A33AMC (200 mA) because the load is only the microcontroller and LEDs. It runs directly from 7.5 V with 10 uF on both input and output.
- 2.5 V reference: MC1403, quoted at 1% accuracy, 4.5 to 40 V input and 10 mA output, fed from the 5 V rail. The DIP8 package was used only because the surface-mount version was hard to buy.
- The control electronics are split over two stacked boards joined by 20 connections to save space, with a serial port and three analog inputs kept free for debugging and expansion.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Control board layout, rail requirements, start of 5.0 V design |
| 2 | L7805 and AS1117 circuits, 3.3 V regulator comparison, start of 2.5 V reference |
| 3 | MC1403 reference circuit; start of the four-channel remote control receiver section |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
