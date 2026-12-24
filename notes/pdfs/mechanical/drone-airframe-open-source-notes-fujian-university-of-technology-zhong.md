# Drone airframe open-source notes, Fujian University of Technology (Zhongwei Dongli), RM2019

<!-- source: https://bbs.robomaster.com/article/6171 -->
<!-- section: mechanical/drone -->
<!-- about: Design notes for a 9.6 kg RM2019 drone airframe, covering propulsion choice, three-layer body, propeller guards, safety-rope bar and known faults. -->

Short design notes, dated 2019-06-12, that go with the open-source airframe of the Fujian University of Technology drone for the 2019 season. They explain hardware choices, frame layout and known faults. The design follows 2019 rules, so check size, weight and safety limits against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201906/12/161423cnmhnuewmfq7u49h.attach/%E7%A6%8F%E5%BB%BA%E5%B7%A5%E7%A8%8B%E5%AD%A6%E9%99%A2%202019%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%20%E5%BC%80%E6%BA%90%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/6171) · 8 pages · Zhongwei Dongli, Fujian University of Technology · 2019

## Key points

- Size is 1190 x 1190 x 700 mm with propeller guards. Weight is 9.6 kg with four TB47D batteries and the full referee system. Flight time is about 12 min without projectiles.
- Electronics: DJI E2000 standard propulsion, A3 flight controller with Guidance vision sensors, and LightBridge 2 video link. The Guidance and LightBridge 2 entries are marked as borrowed. The gimbal uses a 6020 yaw motor and a 2006 pitch motor; the friction wheels use Snail 2305 motors.
- They chose the E2000 standard kit over the Pro. The Pro's combined motor and ESC saves wiring, but needs 28 mm tube with few off-the-shelf mounts, and an ESC fault disables the whole arm. The standard kit fits common 25 mm parts but needs more careful layout and wiring.
- The center body has three layers: magazine on top to offset the gimbal's weight, electronics and wiring in the middle, and batteries at the bottom, in the same layer as the yaw motor. The middle layer uses a 2 mm upper and a 1.5 mm lower carbon plate, with standard parts adding stiffness.
- Magazine, feeder wheel, feed path and gimbal run vertically through the frame. This keeps the frame compact, balances mass above and below, and speeds loading in the three-minute setup. Only the magazine and outer feeder parts were released; the rest was promised after the finals.
- Propeller guards use interlocking fiberglass plates, nylon 3D-printed parts and carbon tube to save cost. The three L-shaped plates stand upright so they block less propeller airflow than a flat sheet.
- Retractable landing gear was the first choice because splayed legs block the gimbal's view and line of fire. They settled on four fixed corner legs, joined to the arms with 25 mm aluminum tees, to protect the gimbal in a mishap.
- The safety-rope bar is carbon tube, 16 mm outside diameter with a 2 mm wall. Printed nylon mounts spread the rope load into a 2 mm carbon plate, which four aluminum parts fix to the upper center plate.
- Flat-head screws were used for accurate assembly, clearance and lower weight. To avoid stripped heads, they advise grade 12.9 screws and good hex drivers. Threadlocker is needed because screws loosened during long flight tests.
- Admitted faults: printed guard parts break on impact, so carry spares; the refill opening was put at the front and must move to the rear; the tightly packed center body needs a cooling plan; and the E2000 is not an ideal match for the competition.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Render and photo of the drone |
| 4 | Size, weight, flight time, materials and requirements |
| 4-5 | Hardware selection and E2000 version comparison |
| 5-6 | Weight-saving approach, arms and tube size |
| 6 | Screw choice |
| 6-7 | Three-layer center body |
| 7 | Magazine, ammo feed, guards, legs and safety-rope bar |
| 8 | Internal photo, part search terms, known faults and fixes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
