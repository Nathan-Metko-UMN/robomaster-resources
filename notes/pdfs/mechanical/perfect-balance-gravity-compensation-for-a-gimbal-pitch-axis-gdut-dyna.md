# Perfect-Balance Gravity Compensation for a Gimbal Pitch Axis, GDUT DynamicX, 2021

<!-- source: https://bbs.robomaster.com/wiki/4571/8561 -->
<!-- section: mechanical/gimbal -->
<!-- about: How GDUT DynamicX cancelled gravity torque on a hero gimbal's pitch axis with a zero-free-length spring, including the spring rate formula and parts used. -->

A 6-page design paper by the DynamicX team of Guangdong University of Technology, dated 31 August 2021. It shows how a zero-free-length spring cancels the gravity torque on a hero gimbal's pitch axis at every angle, with theory and a built example.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/31/224030a0tzjjta7z0w05jy.attach/%E5%AE%8C%E7%BE%8E%E5%B9%B3%E8%A1%A1%E9%87%8D%E5%8A%9B%E8%A1%A5%E5%81%BF.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4571/8561) · 6 pages · DynamicX, Guangdong University of Technology · 2021

## Key points

- Problem: the hero's pitch assembly weighs 1.701 kg with its center of mass 0.103 m from the pitch axis. Held level by one 6020 motor, the motor overheats within two minutes and may burn out, and simple PID control performs poorly.
- The team sees this mostly on heroes with ammo feed from below and on the lower gimbal of sentries.
- Design rule: k = m*g*L / (h1*h2). L is the distance from pitch axis to center of mass; h1 and h2 are the distances from the axis to the spring's anchor on the pitch link and its anchor on the yaw link. Angle drops out, so balance holds at any pitch.
- Worked from the paper's figures (our arithmetic): 1.701 kg at 0.103 m gives about 1.7 N*m of gravity torque with the gimbal level. The paper does not state the spring rate or anchor distances it used.
- The rule needs a spring whose force is zero when its two anchors coincide and grows in proportion to their distance. The team builds this from compression springs on a central shaft, so pulling the anchors apart compresses the springs.
- They chose die springs because sellers give accurate spring rates. No standard die spring was long enough at the needed rate and compression, so two are stacked in series.
- Parts: two press-fit graphite-copper bushings cut shaft friction. The fixed-end pivot, spring connector and end cap can be 3D printed. The shaft is aluminum tube, 6 mm outside and 2.5 mm inside (units implied), tapped at both ends.
- Both spring anchors can be rotated about the pitch axis by the same angle without changing the balance. The team used this to keep the mechanism clear of other gimbal parts.
- Drawbacks it lists for other fixes: counterweights add inertia and can raise the center of mass; torque feedforward improves control but leaves motor heating; rubber bands work only when the gimbal looks down; Northeastern University's 2019 linkage feed is complex and long.
- The authors report stable, maintenance-free use on their hero at the 2021 Guangdong RMUL, the RMUC southern regional and a national technical exchange. They give no before-and-after data on motor temperature, current or tracking.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Problem, definitions and hero pitch assembly data |
| 2-3 | Other balancing methods and their drawbacks |
| 3-4 | Mechanism diagram, force analysis and spring rate formula |
| 4 | Equivalent anchor layouts |
| 5 | Building the zero-free-length spring, with section view |
| 6 | Installed design, photo and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
