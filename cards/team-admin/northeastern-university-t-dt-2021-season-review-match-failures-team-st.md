# Northeastern University T-DT 2021 season review: match failures, team structure, R&D management

<!-- source: https://bbs.robomaster.com/article/8531 -->
<!-- section: team-admin/project-management -->
<!-- about: T-DT's 2021 season review: what failed on each robot at competition and why, plus candid lessons on team structure, tools and progress tracking. -->

End-of-season review by team T-DT of Northeastern University (Shenyang, China), dated August 2021. It covers robot failures at competition, team organization and how R&D was run. The match analysis relies on 2021 rules, which later seasons changed; the management lessons still apply.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/31/011345m8x3t1ltwwu8w11c.attach/东北大学%2BTDT%2B总结文档.pdf) · [Forum post](https://bbs.robomaster.com/article/8531) · 19 pages · T-DT, Northeastern University (China) · 2021

## Key points

- The swerve infantry moved extremely slowly on the competition field. Its homemade wheels slipped because the floor mat differed in hardness and friction from the lab's batch. Knurling the wheel surface helped only a little, so the team advises testing on matching material.
- Venue lighting upset vision on several robots: an infantry gimbal kept jerking after false power rune detections, the sentry fired toward the rune at random, and the hero's aim at the outpost wobbled. Fixes were retuned parameters, a revised rune model, and manual correction by the hero operator from a firing table.
- A new gyro improved gimbal control but sometimes dropped its data to zero under high-frequency vibration, making the infantry gimbal spin wildly. A forced restart on bad data shortened the spin; the team says the root problem was not solved.
- The engineer tipped over when turning after catching ore: two ores (1.2 kg in total) sat on top of a fully raised lift. In later matches the lift had to come down before the chassis was allowed to move.
- Opponents pushing the engineer shifted its suction cup mechanism, so falling ore bounced off. Vision tracking let the upper translation stage re-center under the ore, but only within the stage's limited travel.
- The sentry stopped mid-match when its chassis control board froze and the watchdog did not recover it. The team rewrote and repeatedly tested the restart logic, and later matches had no repeat.
- Scope was too wide for a team that had lost many veterans. Work on both an automatic infantry and a balancing infantry left the basic robots weak before the University League, and the automatic infantry was finally dropped.
- Early on the captain was also project manager and got buried in detail while group leads focused on their own designs. Adding a separate project manager once veterans returned mid-season improved coordination.
- Shared tools: a PDM server on the local network ended USB-stick CAD merging, and a Synology NAS holds past files. Git without review hurt the vision group: 7 or 8 poorly described uploads a day, and leftover test edits once broke vision on every robot.
- The detailed ONES project tracker fell out of date under heavy workload. Most robot groups moved to a shared Tencent document: named tasks set on Monday, checked on Saturday, green for done, red with a reason for not done.
- Members can propose innovation projects through five stages: application, review, development, acceptance and close-out. The lab pays for materials, spending above 200 yuan needs approval, and a technical document is required before any reward.
- Other habits the team criticizes: polishing details before a first test, and switching designs four or five times instead of tuning one. It concludes that execution matters more than finding the best concept.

## Where to look

| Pages | Topic |
|---|---|
| 3 | 2021 rule analysis and robot performance goals |
| 3-4 | Infantry problems and fixes |
| 4 | Hero lob shot problem |
| 4-5 | Engineer ore catching and tip-over |
| 5 | Sentry problems and fixes |
| 6-9 | Team structure and role descriptions |
| 9-10 | Management and R&D problems |
| 10-11 | Improvements and how the team developed |
| 12-13 | PDM, Git, Altium 365 and NAS use |
| 13-15 | Attendance, progress tracking and member evaluation |
| 15-17 | Robot life cycle, design review and testing |
| 17-18 | Member-proposed project scheme |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
