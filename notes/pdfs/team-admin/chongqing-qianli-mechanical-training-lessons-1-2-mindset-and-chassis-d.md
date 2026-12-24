# Chongqing Qianli mechanical training, lessons 1-2: mindset and chassis design (2026 season)

<!-- source: https://github.com/peiyuwang1018/cquqianli-team -->
<!-- section: team-admin/training -->
<!-- about: Training slides for new mechanical members: team workflow, design priorities, how to study open-source robots, and chassis, shell and yaw axis design patterns. -->

Slides from two sessions (30 Nov and 14 Dec 2025) for trainee members of the Qianli mechanical group, by a retired member who is now an adviser. The first covers how the group works and learns; the second studies two open-source robots from Shanghai Jiao Tong University (SJTU).

[Chinese PDF](https://raw.githubusercontent.com/peiyuwang1018/cquqianli-team/main/assets/documents/training/mechanical/qianli-mechanical-lesson-01-watermarked.pdf) · [Repo](https://github.com/peiyuwang1018/cquqianli-team) · 39 pages · MechaX (Chongqing University) · 2026

## Key points

- Schedule: once rules are released, the mechanical group rushes a first full prototype before winter break, including machining, assembly and testing. That leaves embedded control and vision time to work. Joint tuning and iteration then fill the second half of the season, and testing may take more time than design.
- Trainees grow in four steps: read and modify open-source models; finish one full project through machining and testing; design a complete module top-down; then plan multi-module systems including wiring and control.
- Design priorities are ranked. Completeness and function are the pass mark, strength and stiffness are key, low weight and compact size come next, then cost, reliability, easy assembly and easy wiring. If goals conflict, drop the minor ones.
- Build a minimum viable product first. A robot that meets the complete-form requirements and runs reliably comes before any novel mechanism, and early perfectionism only costs iteration time.
- Experience leads the design, hand calculation gives rough checks, and simulation mostly compares options. The slides warn that wrong boundary conditions or guessed loads give results that look scientific but mean nothing.
- Study an open-source robot module by module with three questions: why does this part exist, what is it made of and how do the pieces connect, and why this shape, size, material and process?
- Do not copy open-source CAD blindly. Teams may simplify or hide key details, and dimensions may differ from the match robot, especially in shooters and feeder wheels. SJTU, for example, left its early adaptive suspension out of the released model.
- SJTU robots studied: the 2020 top-fed infantry (clamp couplings for 3508/2006 motors, 6x6x40 aluminum bars, crossed-roller yaw bearing) and the 2021 bottom-fed hero (light gooseneck gimbal, 42 mm tangential feed, adaptive suspension).
- Chassis frame: closed grid of aluminum square tube, with 2040 tube set upright to resist bending. Carbon tube is avoided because it needs metal clamps, is sensitive to holes and fails by brittle cracking.
- Put inserts inside thin-wall tube at bolted joints so preload does not crush the wall. Aluminum inserts also give enough thread depth; printed ones suit through-bolts because plastics resist compression better than tension.
- Shells must keep 17 mm projectiles out. Failures listed: a dropped screw shorted a PCB, a projectile hit loosened a battery switch and wiring, and a gimbal nut fell into the magazine and jammed the feeder wheel.
- Use crossed-roller bearings for high tipping loads (yaw, swerve steering, serial leg side axes) and four-point contact thin-section bearings for lighter loads. A flexible spiral plate passes torque without passing on runout.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Team history 2021-2026 and handover problems |
| 6-9 | Mechanical group work, resources, workflow, season timeline |
| 10-14 | Skills and attitudes expected by industry and the team |
| 15 | Four-step growth path for trainees |
| 17-18 | Ranked design criteria and trade-offs |
| 19-20 | Minimum viable product and good CAD habits |
| 21-23 | Experience, calculation and simulation compared |
| 24-28 | Mistakes, teamwork and learning methods |
| 30-31 | How to study open-source designs, and their risks |
| 32-33 | SJTU 2020 infantry and 2021 hero, module breakdown |
| 34-36 | Chassis frame: tubes, inserts, guide rollers, weight reduction |
| 37-38 | Protective shells, failure cases, joining plates at angles |
| 39 | Yaw axis bearings, flexible parts, mass placement |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
