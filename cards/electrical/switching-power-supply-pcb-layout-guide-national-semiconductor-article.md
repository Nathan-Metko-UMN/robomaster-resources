# Switching Power Supply PCB Layout Guide (National Semiconductor article, file dated 2018)

<!-- source: https://bbs.robomaster.com/article/5243 -->
<!-- section: electrical/design-skills -->
<!-- about: Short article on buck converter PCB layout: high di/dt loops, star grounding, feedback routing and a reviewed sample layout. -->

A 4-page general electronics article by a National Semiconductor engineer, shared in a RoboMaster post on PCB routing. It explains buck converter layout using a 24 V to 3.3 V, 3 A example. It is not about a specific robot or season, and no rules affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201812/23/090729poss1xtyase1jv5e.attach/%E5%A6%82%E4%BD%95%E5%88%9B%E5%BB%BA%E4%BC%98%E7%A7%80%E7%9A%84%E5%BC%80%E5%85%B3%E7%94%B5%E6%BA%90PCB%E7%89%88%E5%9B%BE%E8%AE%BE%E8%AE%A1.pdf) · [Forum post](https://bbs.robomaster.com/article/5243) · 4 pages

## Key points

- The example is a 10 W buck regulator, 24 V in and 3.3 V out at 3 A, built on the LM25576 (42 V input, built-in 3 A FET, TSSOP-20 with thermal pad) picked with the Webench tool. Best listed efficiency is 84%, and two cascaded stages would not improve it.
- Picking the highest switching frequency gives the smallest board but is also the choice most likely to cause layout trouble.
- To find the risky copper, mark the current loop with the FET on and the loop with it off. Segments used in only one state switch between zero and full current, so their high di/dt makes them the main noise source.
- Bring the output and ground copper straight to the output capacitor terminals instead of branching thin traces to the capacitor. The alternating current then stays at the capacitor and the other traces carry nearly constant current.
- Do not simply drop every ground pin into a layer 2 plane. Up to 3 A of return current causes ground bounce, which shifts the feedback divider's reference and hurts regulation accuracy; vias carrying high current add more noise.
- Use the input capacitor's ground as a star point for all high-current grounds, with short, thick traces on the top layer. The star point then connects to the ground plane and to the low-current grounds of the IC and divider.
- The feedback pin is high impedance and the most sensitive node. Put the divider right by it with a short trace from the divider midpoint; the trace from the output to the divider is low impedance and may be longer.
- Keep the loop area of the feedback trace and its return small, since an open loop acts as an antenna. Run it over a quiet ground on layer 2, not layer 4, or route the trace and its return side by side on layer 1.
- The traces from the switch output and from the diode to the inductor node see high di/dt, so make them as short and thick as possible. The inductor-to-output-capacitor trace is less critical and only needs low resistance.
- The sample good layout uses an MSOP-8 controller with an external FET. The input capacitor ground sits right at the diode anode, and signal and power grounds each connect through their own three vias, so signal ground does not see power ground bounce.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Example regulator specs, Webench options, efficiency and frequency choice |
| 2 | Current loops, high di/dt areas, output capacitor connection, ground bounce |
| 3 | Star ground at the input capacitor, feedback pin and divider routing, loop area |
| 4 | Switch node traces and review of a good sample layout |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
