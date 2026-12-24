# Vision-Based Fuzzy PID Control for a Line-Following Smart Car (journal paper, 2008)

<!-- source: https://bbs.robomaster.com/article/1129 -->
<!-- section: papers/control -->
<!-- about: Short 2008 paper on retuning PID gains online with fuzzy rules for a camera-guided car, with gains, rule design and speed test results. -->

A 3-page 2008 paper from Ordnance Engineering College, Shijiazhuang, on a camera-guided car for the Freescale Cup, shared in a 2015 post of collected PID material. It is not about a RoboMaster robot; the hardware is dated, but the gain-scheduling method still applies.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/205341em3i9r6e7br60msi.attach/PID%E6%8E%A7%E5%88%B6%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/1129) · 3 pages · Ordnance Engineering College, Shijiazhuang (paper authors, not a RoboMaster team)

## Key points

- Core idea: a fuzzy controller retunes the PID gains online instead of using one fixed set. The authors argue fixed gains suit a nonlinear, time-varying car poorly, while fuzzy control alone lacks an integral term and leaves steady-state error.
- Error E is the distance from the left image edge to the black line minus the distance from the right edge to the line. EC is the difference between two successive E values. Control runs once every 20 ms.
- Gains found by testing: 10 m straight kp=2, ki=3, kd=0; large curve (3/4 circle, 50 cm radius) kp=8, ki=0, kd=1; small S-curves (six 90-degree arcs) kp=4, ki=2, kd=2.
- Tuning logic: small error gets low kp and high ki to remove offset without oscillation. Large error gets high kp, low kd and no integral, which speeds response and avoids integral windup. Medium error gets medium gains.
- Fuzzy setup: |E| spans 0-32 with 5 levels and |EC| spans 0-10 with 4 levels. Outputs are kp 2-8, ki 0-3 and kd 0-2 with 3 levels each, giving 60 rules. It uses MAX-MIN inference and centroid defuzzification.
- It is cheap to run: the HCS12 chip has built-in fuzzy instructions, membership functions take 72 bytes and rules 420 bytes of flash. One inference takes about 21 microseconds at a 25 MHz bus (the unit is garbled in the text).
- Track tests at 1.5 and 1.8 m/s ran smoothly, but at 2.2 m/s the car sometimes left the track. The authors blame worse car behavior at speed, too little path data, and late steering.
- The car won a national second prize among 242 teams in the second Freescale Cup. The paper claims less overshoot than plain PID and less steady-state error than plain fuzzy control, but the text gives no comparison data.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Motivation, camera setup and trapezoid distortion correction |
| 2 | Road types, controller structure, PID gains for each road type, fuzzy inputs and outputs |
| 3 | kp rule table, membership functions, defuzzification, chip implementation, speed tests, conclusions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
