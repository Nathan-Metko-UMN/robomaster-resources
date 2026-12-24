# Constant-power supercapacitor power management with a synchronous buck (forum post, 2019)

<!-- source: https://bbs.robomaster.com/wiki/4574/5701 -->
<!-- section: electrical/supercapacitors -->
<!-- about: Design note on a synchronous buck controller that holds battery power constant while supercapacitors feed the chassis directly, with simulation, a hardware test and buck formulas. -->

An 11-page design note shared on the RoboMaster forum in March 2019 by an individual author; no team is named. It explains a supercapacitor controller that holds battery draw constant for an infantry chassis. It is old: check its 80 W figure and capacitor size against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/25/133825pgqvpv0pq0vwpda9.attach/%E4%B8%80%E7%A7%8D%E6%B3%95%E6%8B%89%E7%94%B5%E5%AE%B9%E6%81%92%E5%8A%9F%E7%8E%87%E7%94%B5%E6%BA%90%E7%AE%A1%E7%90%86%E6%96%B9%E6%A1%88.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4574/5701) · 11 pages · 2019

## Key points

- Topology: the supercapacitor bank sits directly across the chassis motor load (3508 and 3510 class motors). A controller between battery and bank keeps input power constant, so peak power is the battery's 80 W plus whatever the bank releases.
- Why it works: the author puts a normal infantry at only about 40-50 W when driving fast on flat ground. Spare power charges the bank, which then covers climbing, acceleration and deceleration with no mode switching.
- Why no boost stage after the bank: the author puts synchronous boost at only about 90% efficiency even in ideal conditions. Motor braking can also pump up the boost output voltage and destroy MOSFETs or ESCs.
- Trade-off: motor voltage sags whenever the chassis exceeds the set power. The author accepts this because the ESC current loops reject slow input voltage changes, and braking current flows straight back into the bank. Long overloads must still be avoided.
- Control: measure input voltage and current, compute power, and adjust the PWM duty of a synchronous buck. The author combines PID, feedforward and sliding mode control. Plain PID can work, but power is nonlinear, so tuning is less steady.
- Simulation: Simulink runs with 24 V input, an 80 W setpoint and a 5 ohm load were stable. Switching the load quickly and repeatedly between 1 and 5 ohm barely moved the input power.
- Hardware test: a real board charged the bank at 30 W and was switched to 70 W mid-charge, with input staying basically stable. The author also reports agile climbing and fast driving on a nearly fully loaded four-mecanum chassis with a bank given as "100F/12".
- Not a build package: the author deliberately hid some part numbers and values in the main circuit. Output shutoff, which the rules required, is left to the reader, and no firmware is printed in the document.
- The appendix derives buck design formulas. To stay in continuous conduction, L x fs must be at least (1 - D) x R / 2. Output ripple ratio is (1 - D) x Ts^2 / (8LC), so switching frequency should be far above the LC corner frequency.

## Where to look

| Pages | Topic |
|---|---|
| 1 | System layout and why the bank connects directly to the load |
| 1-2 | Synchronous buck choice and control method |
| 2-4 | Simulink results at 80 W |
| 4 | Main test circuit, with some values hidden |
| 5 | Measured 30 W to 70 W switch and chassis result |
| 6-10 | Buck formulas: conduction modes, inductor sizing, ripple |
| 10-11 | State-space model of the buck converter |
| 11 | PID, feedforward anti-windup and sliding mode basics |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
