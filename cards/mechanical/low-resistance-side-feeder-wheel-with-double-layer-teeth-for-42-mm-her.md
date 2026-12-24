# Low-resistance side feeder wheel with double-layer teeth for 42 mm hero ammo feed (Oct 2025)

<!-- source: https://bbs.robomaster.com/article/815695 -->
<!-- section: mechanical/feeder -->
<!-- about: Design note on a double-layer tooth feeder wheel for 42 mm hero projectiles, with a pressure angle model of jams and motor current results. -->

Design note for an open-source hero feeder wheel, dated 2025-10-28, from an unnamed team. It explains why large projectiles jam and how a double-layer tooth wheel reduces that. The ammo path is improved from the team's 2024 and 2025 heroes; the author claims the double-layer teeth are a first.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ec7205e4d99b4b32b4134df817e216091761650257132/%E4%B8%80%E7%A7%8D%E4%BD%8E%E9%98%BB%E5%8A%9B%E9%AB%98%E5%B0%94%E5%A4%AB%E7%90%83%E8%BE%93%E9%80%81%E6%9C%BA%E6%9E%84.pdf) · [Forum post](https://bbs.robomaster.com/article/815695) · 10 pages

## Key points

- Test result: with a stock 3508 motor and stock gearbox (about 1:19), the feeder normally draws 4 A and jam detection is set at 6 A. The team's previous version, with a modified 1:100 gearbox and a slip ring, drew 6 A with detection at 11 A. The two setups differ in gearing and slip ring, so this is not a clean comparison.
- Jam model: the pressure angle is alpha = 90 deg - arccos(r/(R - r)), with r the projectile radius. The path self-locks by friction once alpha exceeds arctan(1/friction coefficient).
- Four causes of a large pressure angle are listed: bends that are too tight, steps in the ammo path, a path too flexible to keep projectiles in line, and feeder teeth that bend and push the projectile down into the floor.
- Main idea: each tooth contacts the projectile at an upper and a lower point instead of one. Both forces pass through the ball's center, so it self-centers, tooth load is shared, and the lower contact offsets some weight and floor friction.
- The gap between the two tooth layers leaves room for a continuous divider plate at the feed entrance. The older single-layer design needed a notch there to clear the tooth bearing, and projectiles could drop into it and stick.
- The projectile touches the path at four points along its whole length, except at the yaw-axis joint. PTFE plates line parts of the delivery path, and stacked chamfers and fillets smooth out steps.
- Do not put bearings under the projectiles in the circular section: they form a wavy floor that makes the balls bounce and lose alignment. The author suggests dry lubrication such as PTFE tape instead.
- The wheel has 5 teeth and holds 5 large projectiles per turn. In CAD, one ball reached a pressure angle near 90 deg during reversing, so extra bearings were added and their pattern angle was adjusted by trial until alpha was lowest.
- The yaw-axis joint uses a CRBS708AUU crossed roller bearing. It was made for this team's robot, and the author says it will not suit most other teams.
- Admitted limits: this version has no slip ring, so the robot cannot spin continuously. A slip-ring version, quantitative analysis and a more exact math model are still to be done. The author expects the theory to apply to small projectiles too.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Jam problem, improvements and motor current results |
| 2-4 | Pictures, section and exploded views of the teeth, ammo path and yaw joint |
| 5-6 | Pressure angle formula, self-locking and causes of jams |
| 6-7 | How double-layer teeth work and the divider plate fix |
| 7-9 | Five-tooth wheel layout and bearing placement in CAD |
| 9-10 | Delivery path, PTFE plates, smoothed steps and known limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
