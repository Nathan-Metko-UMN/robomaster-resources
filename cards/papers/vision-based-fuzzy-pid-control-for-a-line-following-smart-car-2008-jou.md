# Vision-Based Fuzzy PID Control for a Line-Following Smart Car (2008 journal paper)

<!-- source: https://bbs.robomaster.com/article/1129 -->
<!-- section: papers/control -->
<!-- about: Short 2008 paper on using fuzzy rules to retune PID gains online for a camera-guided line-following car, with gains, rule table and speed test results. -->

A 3-page 2008 paper from Ordnance Engineering College (Shijiazhuang) on a camera-guided car for China's Freescale Cup, not a RoboMaster robot. Fuzzy logic retunes the steering PID gains online. The Freescale HCS12 hardware is old, but the gain-scheduling method still applies.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/205346y8rpomomm6t7xxox.attach/%E5%9F%BA%E4%BA%8E%E8%A7%86%E8%A7%89%E7%9A%84%E6%99%BA%E8%83%BD%E8%BD%A6%E6%A8%A1%E7%B3%8APID%E6%8E%A7%E5%88%B6%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/1129) · 3 pages · Ordnance Engineering College, Shijiazhuang (not a RoboMaster team)

## Key points

- Reason for the design: fixed PID gains suit a nonlinear, time-varying car poorly, while plain fuzzy control has no integral term, so it leaves steady-state error and can oscillate near balance. The paper lets fuzzy rules set the PID gains.
- Hand-tuned gains by track type (kp, ki, kd): straight 2, 3, 0; large curve 8, 0, 1; tight S-bends 4, 2, 2. Test tracks were a 10 m straight, a 3/4 circle of 50 cm radius, and six 90-degree arcs.
- Tuning logic: small error gets low kp and high ki to remove offset without oscillation. Large error gets high kp and small kd for speed, with ki at 0 to avoid integral windup. In S-bends, kd affects the response most.
- Fuzzy inputs are the absolute error (range 0-32, 5 levels) and its absolute change (0-10, 4 levels). Outputs are kp (2-8), ki (0-3) and kd (0-2), 3 levels each. It uses max-min inference and centroid defuzzification.
- Error is the distance from the left image edge to the line center minus the distance from the right edge. The camera image is thresholded to 64 x 32 pixels, with a linear correction per row for trapezoid distortion.
- Cost on the 16-bit MCU: 18 membership functions take 72 bytes and 60 rules take 420 bytes. Inference runs in 21 microseconds at a 25 MHz bus clock, using the chip's built-in fuzzy instructions, inside a 20 ms control period.
- Results: the car ran smoothly at 1.5 and 1.8 m/s but sometimes left the track at 2.2 m/s. The authors suspect worse car handling at speed, too little path data and late steering. The paper gives no response plots or measured PID comparison.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Motivation, camera setup and image distortion correction |
| 2 | Error definition, controller structure, PID gains for three track types, fuzzy inputs and outputs |
| 3 | Membership functions, kp rule table, defuzzification, MCU implementation, speed tests and limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
