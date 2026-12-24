# Engineer robot design notes: island climbing and ammo box pickup (RM Roundtable, 2019)

<!-- source: https://bbs.robomaster.com/wiki/697214/5725 -->
<!-- section: mechanical/engineer -->
<!-- about: Short 2019 design notes on an engineer robot's pneumatic island-climbing legs and H-bot ammo box picker, with drawbacks and build advice. -->

Five-page mechanical write-up of a 2019 engineer robot shared in an RM Roundtable forum special; the team is not named. It covers the resource island climbing legs and the ammo box picker. The ammo box task belongs to the 2019-era game, so check current rules before reusing the picker.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/28/195611n0a593x5i55igii0.attach/%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/5725) · 5 pages · 2019

## Key points

- Climbing uses telescopic legs pushed by air cylinders and guided by linear bearings. A pair of small support wheels mid-chassis lets the legs retract early, which makes the climb faster and smoother.
- The climb is automatic: two photoelectric sensors at the front detect the step and a relay fires the cylinders to lift the robot; two at the rear detect the step and retract them.
- Costs of the leg design: it takes up fore-aft chassis length and can leave the wheelbase too short, and it uses a lot of air. A pole-climbing design can share its lift with the ammo picker; legs mostly cannot, which adds weight and complexity.
- The legs carry the whole robot, so they need high strength and stiffness. If you cannot weld aluminum, the authors suggest machined parts or joined plates.
- The two cylinders do not move in sync, so both legs should be tied together into one rigid unit. Air demand was high enough to need two-stage pressure reduction from the bottle.
- Impacts can bend the legs and jam the climb, so run them through a full stroke during the pre-match check.
- The picker moves in X and Y on a printer-style H-bot timing belt frame. Page 4 says it grabs three ammo boxes below the island automatically; page 5 gives the original goal as six. The motors stay fixed, which helps response, and two photoelectric sensors handle alignment.
- Gripping, flipping and ejecting boxes are all done by relay-controlled cylinders. This is quick but needs many tubes and solenoid valves, so leaks and tube routing need attention.
- H-bot was chosen over a Y motor riding on the X axis, which took too much height, and over a Y-axis cylinder, because climbing already used so much air. If you only need one axis, they recommend a plain cylinder.
- The large H-bot frame can deform at its joints if it is not stiff enough. Its long travel also makes wiring and air lines hard, so plan their routes from the start of CAD.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Climbing legs: layout, sensor sequence, advantages |
| 2-3 | Climbing legs: drawbacks, strength, air supply, jamming |
| 4 | Ammo box picker: H-bot layout, advantages, stiffness limits |
| 5 | Picker: air line issues, options compared, build advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
