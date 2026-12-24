# 2018 warm-up match review and regional preparation advice (official livestream, session 4)

<!-- source: https://bbs.robomaster.com/article/4470 -->
<!-- section: team-admin/project-management -->
<!-- about: Official 2018 checklist of common warm-up match mistakes, with design, automation, operator and priority advice before regionals. -->

Two-page handout for the fourth 2018 official livestream, dated 2018-04-13. It lists what teams got wrong at the warm-up matches and what to fix before regionals. It is old: the island-climbing, ammo-box and rescue tasks follow 2018 rules, so check current rules first.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201804/16/103519c73k07diz7hm7i7d.attach/%E7%83%AD%E8%BA%AB%E8%B5%9B%E6%80%BB%E7%BB%93%E5%92%8C%E5%88%86%E5%8C%BA%E8%B5%9B%E5%A4%87%E8%B5%9B%E5%BB%BA%E8%AE%AE.pdf) · [Forum post](https://bbs.robomaster.com/article/4470) · 2 pages · 2018

## Key points

- Warm-up problems: most teams were behind and had no mature hero or engineer to test. Some skipped checks such as operator view and firing range from every field position, or did not rehearse the match process.
- Size actuators by calculating accuracy, speed and torque, then test. Choices named as poorly thought out: servos for ammo pickup or gimbals, electric linear actuators for rescue, and a 3508 motor on an infantry gimbal.
- Hero chassis power is limited, so total weight decides whether it can keep its speed.
- Island climbing: clearance between a sleeve and the post tilts the robot. On post-gripping designs, machining error or wear adds play, so the claw may miss its dead-center lock and lose its grip.
- Engineer rescue is rated low cost and high return, so do it early. Tow or push the robot instead of lifting it, and use an active claw with a dead-center lock so the motor or air cylinder carries no load.
- Sentry: use quick-release structures and a magazine that empties fast, since there are only 3 minutes between rounds. Keep the large ammo load off the moving pitch and yaw axes to cut inertia and speed up gimbal response.
- Bottom ammo feed is hard to get reliable; teams without spare capacity are told not to try it. In the last month, stabilize the robots you have instead of changing the design.
- Automate with sensors, vision and mechanical alignment. Only one ammo box could be taken per grab, so manual alignment wasted time, and the narrow two-step island made rollovers very likely.
- Operators should practice first-person driving on complex tasks, report faults such as image shake or firing delay, and handle basic maintenance. Pick them for composure and match awareness, with someone able to command.
- Weaker teams: first get infantry firing steadily within power and heat limits, and drop hero island climbing and drone shooting. For the gimbal, raise stiffness, cut inertia, balance it, and tune PID with J-Scope.
- Faster teams: add one-key action sequences and several control modes, measure performance, make camera exposure quick to adjust for venue lighting, and consider aim assist on infantry and drones.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Warm-up match problems |
| 1 | Design advice: hero, engineer, sentry, island climbing, rescue |
| 1 | Automation and operator training |
| 2 | Separate advice for weaker and faster teams |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
