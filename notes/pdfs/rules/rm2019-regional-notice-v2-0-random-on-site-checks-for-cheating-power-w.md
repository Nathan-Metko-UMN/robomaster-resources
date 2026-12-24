# RM2019 regional notice V2.0: random on-site checks for cheating, power wiring and private comms

<!-- source: https://bbs.robomaster.com/article/5896 -->
<!-- section: rules/announcements -->
<!-- about: 2019 regional notice on random anti-cheating checks: chassis ground isolation test, supercapacitor charging source, referee links and penalties. -->

Two-page notice from the RoboMaster organizing committee, dated 2019-04-19, on spot checks of robots between inspection and match start at the 2019 regionals. It is old: check the current season's rules before relying on it, though the ground-wiring self-test is still a handy check.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201905/07/203704agz5338anaj4hgxc.attach/%E5%85%B3%E4%BA%8ERM2019%E5%88%86%E5%8C%BA%E8%B5%9B%E7%8E%B0%E5%9C%BA%E9%9A%8F%E6%9C%BA%E6%8A%BD%E6%9F%A5%E6%AF%94%E8%B5%9B%E4%BD%9C%E5%BC%8A%E8%A1%8C%E4%B8%BA%E7%9A%84%E9%80%9A%E7%9F%A5V2.0.pdf) · [Forum post](https://bbs.robomaster.com/article/5896) · 2 pages · 2019

## Key points

- An inspection squad could pick robots at random after they passed inspection and before they played. The list of checks was explicitly not exhaustive.
- Chassis load ground must not be tied directly to the ground of any other power management module output, such as gimbal, shooter or mini PC.
- Self-test: unplug the communication wires between chassis and other modules, then use multimeter continuity mode from chassis load ground to the gimbal, shooter, mini PC and robot frame. Any continuity means rewiring and insulating the mounts.
- If a signal cable links the grounds by accident, the notice gives two fixes: switch to a link that needs no ground wire, such as CAN, or put 0.5 ohm in series in the signal ground (two 1 ohm resistors in parallel work).
- Supercapacitors may only be charged from the power management module's "chassis" output. On robots with a power limit, the chassis itself may not draw energy from any other source.
- Also banned: connecting non-referee devices to referee system communication links other than the user port, and using private communication devices in the operator room.
- Penalty: a team caught cheating loses its eligibility for the whole 2019 season. Teams could report suspected cheating anonymously to the head of inspection, the chief referee or the match's head referee.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Ground wiring rule, multimeter self-test, signal-ground fixes, supercapacitor charging |
| 2 | Chassis power source, referee system links, operator room devices, penalty and reporting |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
