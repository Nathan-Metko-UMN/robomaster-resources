# South China University of Technology (South China Tiger): RM2025 drone mechanical design report

<!-- source: https://bbs.robomaster.com/article/803676 -->
<!-- section: mechanical/drone -->
<!-- about: 2025 drone design report covering a six-battery frame, thrust loss tests, 1600-round magazine, two-stage shooter and crash lessons. -->

A 32-page design report on the 2025 season drone: six-battery X4 frame, 1600-round magazine, and single- and two-stage friction wheel gimbals. Written by the team's drone members in August 2025. Weight limit, 1500-round load and support rules are those of 2025, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8b65b95b2f39415e9ddf70df52e860931756038778582/RM2025-%E5%8D%8E%E5%8D%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E5%8D%8E%E5%8D%97%E8%99%8E-%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/803676) · 32 pages · South China Tiger (Huananhu), South China University of Technology · 2025

## Key points

- The drone measures 1688 x 1688 x 727 mm and weighs 13.55 kg empty. It uses four T-Motor U8 II Lite motors, 28 inch carbon propellers and six TB48S batteries. Four batteries were rejected because the team's worn packs risked over-discharge.
- Thrust loss was large. Fully loaded (about 18.7 kg) it needed about 80% throttle at 47 V, and each motor gave about 71% of its bench thrust without netting, or 77% of bench thrust with full 1 cm netting. Suspected causes: arms only 30 mm from the propellers, and rotor interference.
- Center plates are 3 mm plus 2 mm carbon fiber. The lower plate was later cut to 2 mm to free weight for a Guidance positioning module, and stiffness stayed acceptable in loaded flight.
- Carbon near battery terminals is a fire risk: a loose connector end touched a battery rack, sparked and burned the plate. They advise coating plate edges and faces with conformal coating, adding tape, and using fiberglass for the clips.
- Takeoff spin was traced to motors tilted the wrong way; every tilt should face the front or rear of the drone. Carbon square tubes can also be twisted by up to 0.5 degrees, so they measured each motor mount with a level and tuned printed shims, cutting motor output mismatch from over 10% to within 5%.
- The magazine holds about 1600 projectiles and sits low, with a lid that opens for battery access. Projectiles bridging inside it were fixed by reshaping the printed floor and adding PTFE tape. Four screws and one connector release it.
- Separate landing gear legs twisted enough to crack printed joints. Linking them with carbon strips and net tension added stiffness, but the thicker propeller guard from the same change limits upward gimbal pitch and rules out the power rune. Printed and TPU joints break first in a crash to save the tubes.
- The two-stage shooter leaves 3 mm between stages and 14 mm minimum between wheels of one stage. An 18 mm hole between stages ejects stray projectiles. At 13 m most ground-test shots hit a large armor plate, with muzzle speed varying by under 0.5 (unit not given, likely m/s).
- The two-stage gimbal never played an official match. It added nearly 400 g; lighter motors recovered about 330 g (total under 2850 g), but the unbalanced pitch axis overloaded its motor and tracking was too poor for auto-aim. The single-stage gimbal flew at nationals.
- Projectiles pass through the 20 mm bore of the GL60 II yaw motor via printed inserts. The motor can reach 90 C when overloaded, which deformed the inserts and caused jams, so they switched to ABS rated for 92 C.
- Match results: it could destroy the enemy outpost in about 10 s with under 250 projectiles if the small power rune was not active, firing at 25 Hz. Lob shots beyond 13 m and auto-aim on ground targets missed their goals, and hitting spinning robots still needs work.
- Two crashes are admitted: a flight controller signal wire that had not been glued came loose, and a DT7/DR16 remote link was lost the day before regional matches. For the future they suggest moving parts such as the onboard computer to the frame for a smaller gimbal.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Requirements and priorities |
| 6-7 | Frame and gimbal concept choices |
| 8 | Overall specifications, motors and sensors |
| 9-11 | Motor choice, thrust tests and netting losses |
| 11-13 | Center plates, battery rack, fire warning, Guidance mount |
| 13-14 | Motor tilt, takeoff spin and tube twist |
| 14-15 | Quick-release arm clamps |
| 15-18 | Landing gear versions and trade-offs |
| 18-20 | Magazine and projectile bridging fix |
| 20 | One-piece propeller guard and netting |
| 21-23 | Two-stage friction wheel shooter |
| 24-27 | Ammo feed path through the pitch joint |
| 27-30 | Gimbal layout, hard stops and yaw motor feed |
| 30 | Gimbal weight reduction |
| 30-31 | Review, crash causes and match performance |
| 32 | References to other teams' drone releases |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
