# Ball-Grabbing Mechanism for a DJI Matrice 100, Group 1 Mechanical Report, RM2015 Summer Camp

<!-- source: https://bbs.robomaster.com/article/2189 -->
<!-- section: mechanical/drone -->
<!-- about: 2015 summer camp report on a light golf-ball grabber for a DJI Matrice 100, with weight budget, cord-driven slide, pickup tube and balance choices. -->

Mechanical technical report by Group 1 of the RoboMaster 2015 university summer camp, on a device that lets a DJI Matrice 100 pick up and drop golf balls. It is old, and the task was a camp exercise, not a RMUC match, so use it only for payload and mechanism ideas.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201602/22/102900jl6zzqzi69o3sfzo.attach/%E7%AC%AC%E4%B8%80%E7%BB%84%E6%9C%BA%E6%A2%B0%E7%BB%84%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/2189) · 12 pages · RM2015 Summer Camp Group 1 · 2015

## Key points

- Weight budget: the team capped takeoff mass at 3400 g plus 150 g. After the aircraft, Guidance sensor, onboard NUC and five golf balls (225 g), about 425 to 651 g was left for the mechanism, its control, the DC-DC module and the RGB camera, depending on the battery.
- Endurance: with a TB47D battery, Guidance sensor and NUC mounted (NUC not running), the drone made 5 takeoff-landing cycles in about 18 min with 35% charge left. The design target was more than 10 min.
- Layout: the battery and NUC were moved above the center plate to free the underside for the grabber. The team set a smaller Z value for the center of gravity in the flight controller and left X and Y unchanged, since tests showed off-center load had little effect.
- They limited the mechanism to three degrees of freedom. Their estimates per driven axis were about 60 g for a servo, 50 g for a lead screw with driver and 100 g for a timing belt with driver, and more axes also meant more feedback and lower reliability.
- Horizontal slide: a servo converted to 360-degree rotation turns a 1 cm radius spool with two nylon cords wound on it, with hard stops at both ends of the rail. The servo is rated 21 kg-cm, so the team calculates about 21 kg of pull.
- Play in the slider was kept on purpose as a passive rotation joint. It gives about 5 degrees of angle correction each way when the drone lands crooked, and lets the structure take knocks without breaking.
- Pickup tube: an inner tube rotates inside an outer tube to sweep in the balls and close. The final version uses 2 mm wall acrylic (outer tube 56 mm inside diameter, inner tube 54 mm outside diameter) because 3D prints were too weak and machined parts too heavy.
- The inner tube could run off center and jam, so the non-driven end got three safeguards: a fixing bracket, a center plate and a retaining ring.
- Balance: they compared equal torque before and after pickup with minimum torque, and chose the second. The tube is pulled fully inward for takeoff and flight, and extended only while grabbing.
- Positioning margin: Guidance is listed at 0.05 m accuracy at 2 m height, so the mechanism had to tolerate more than twice that error, and three times if possible.
- Strategy: they aimed only at the easier nine-square target for a maximum of 3000 points, giving up a realistic best of 4600, because the outer ring of the circular target scored just 5 points.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Takeoff mass budget and endurance |
| 4 | Equipment placement and center of gravity |
| 5-6 | Degrees of freedom, scoring strategy, accuracy needs |
| 6-7 | Size limits and camera bracket |
| 8 | Standard part sizes |
| 8-9 | Cord-driven horizontal slide |
| 9 | Passive rotation joint from slider play |
| 10 | Pickup tube design |
| 11 | Balance options and materials |
| 12 | Division of work and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
