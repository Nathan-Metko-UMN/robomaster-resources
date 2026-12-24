# Engineering log, Group 18 (champion group), RoboMaster 2018 high school summer camp

<!-- source: https://bbs.robomaster.com/article/5548 -->
<!-- section: events/rmyc -->
<!-- about: Two-week build log from the winning group at the 2018 RoboMaster high school camp, with practical lessons on shafts, set screws, relays and overloaded arms. -->

Daily work log (17 to 30 July 2018) of the group that won the RM2018 high school summer camp. Their robot collected and stacked colored toy blocks to build castles, a camp-only game, so the strategy does not carry over to RMUC or RMUL. Text is partly in English.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/112133glgpfyzi5yp7itf2.attach/%E5%B7%A5%E7%A8%8B%E6%97%A5%E5%BF%97-18.pdf) · [Forum post](https://bbs.robomaster.com/article/5548) · 15 pages · Group 18, RM2018 high school summer camp · 2018

## Key points

- Intake: silicone rubber friction wheels grip the blocks. The first design collected fast and stored many blocks but placed them slowly, so the group accepted less storage in exchange for a dedicated placing device.
- A rule change around 22 July made the original robot unusable. The new design used a single swing arm to collect and a rotating frame, turned by an M2006 motor, to tip out a whole load of blocks at once.
- The claw was too heavy: the RM3508 needed about 70% load to lift it. The log later blames the arm's mass and long load arm for overloading the motor, and the group replaced both motor and shaft.
- M5 set screws on the arm shaft kept working loose, and they also deformed the shaft. Fixes were a hardened shaft, an added flange on the timing pulley, and a better ground flat on the shaft.
- Custom D-shafts arrived late, so they ground their own flats with an angle grinder, holding the rod in shaft supports because they had no vise. One shaft took about an hour. They admit losing much time waiting for parcels.
- Motor notes: the C610 ESC with M2006 showed a steady blue light and did not turn on 24 V, but ran on 12 V. It is driven over CAN the same way as the C620. This is one team's observation, so check the ESC manual.
- Small relay modules for the pneumatics sent an abnormal voltage into the controller board at switch-off. It cut external connections for a few milliseconds and killed the debug session, so they dropped the modules.
- A path program worked out the castle building path from a map entered in a desktop UI, passing data through the clipboard. Input, computing and path output usually took under 30 s in total, against a two-minute setup period. The program sometimes crashed without an error message.
- Vision: one member detected and tracked blocks by color, and planned to estimate the facing angle from the aspect ratio. Manual alignment wasted time in the warm-up match, so they added a laser pointer as an aiming aid.
- The block storage module lowered their efficiency in the first two final-day matches. They went back to the simple setup from the warm-up match, whose program kept each grab or place within 1 second. This also let them set a better camera view for the operator.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Concept choice, first CAD model, test chassis, motor and IMU setup |
| 3-5 | Design review, M2006 and C610 tests, block detection |
| 5-8 | Path program and UI, tipping mechanism, homemade D-shafts |
| 8-9 | Redesign after the rule change, arm assembly |
| 9-10 | Claw overload, relay fault, wiring |
| 10-12 | Warm-up match, scouting, alliance choice |
| 13-14 | Set screw, shaft and camera mount fixes |
| 15 | Final day and return to the simpler setup |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
