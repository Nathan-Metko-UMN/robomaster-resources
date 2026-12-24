# Removing the Motor Mount and ESC from a Hobbywing X6 Plus, MA Team (Univ. of South China), 2025

<!-- source: https://bbs.robomaster.com/article/119919 -->
<!-- section: mechanical/drone -->
<!-- about: Step-by-step teardown of the Hobbywing X6 Plus motor mount and potted ESC to save drone weight under the 13 kg limit of the 2025 season. -->

A photo-based teardown guide by the MA team of the University of South China for the Hobbywing X6 Plus drone power unit. It shows how to free the potted ESC from its housing so the heavy motor mount can be left off a 2025-season drone.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/0d90056204e84dbd9e148bc050cc1001/x6plus_%E6%8B%86%E5%8D%B8%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/119919) · 16 pages · MA Team, University of South China · 2025

## Key points

- Why they did it: the team had already bought X6 Plus units and test-flown a new airframe when the 2025 rules cut the drone weight limit to 13 kg. Even with a very light gimbal they sat at about 13 kg, so they removed the motor mounts and changed to one-piece propeller guards.
- Motor removal: four screws with threadlocker hold the motor to the mount. Heat them with a hot air gun while unscrewing, because a stripped screw causes a lot of trouble.
- Phase wires: the joints sit under glossy black heat shrink, in metal sleeves that release when heated with a soldering iron. Record the wire order first to avoid wrong motor direction later.
- The ESC is potted in silicone that softens above 300 °C. They set the hot air gun above 400 °C and pried off the hardened surface layer with a flat screwdriver or tweezers, since that layer barely dissolves.
- Cut off the LED and signal wires before soaking, because the solvent eats them, and solder them back on at the end. A disposable food container holds one ESC and resists the solvent.
- Solvent: a commercial potting-compound remover (shop link on page 5), about 2 to 3 L for four units. It evaporates fast, smells strong and irritates skin, so use gloves and ventilation. Seal the container with several layers of tape; leftovers can be reused.
- After about 20 hours of soaking the silicone is loose enough to pick off. Take out the capacitor, then clear the front and the gap around the lower board, adding solvent with a syringe as you go.
- The ESC is a two-board stack with the wires soldered underneath, so the wires cannot be detached from above. Four screws without threadlocker hold the lower board.
- The aluminum shell on the back was ground away by hand because the team's CNC router was not accurate enough; an angle grinder and saw can also be used. Rinse off all aluminum chips with running water, then finish with solvent and syringe.
- Check: solder on an electrolytic capacitor rated for 60 V (they used 220 uF and suspect larger is better), then supply 24 V or more. A periodic jump between about -0.6 V and 12.25 V at the LED pads is a good sign. Or solder on the motor and signal wires and test with PWM from a microcontroller.
- Missing information: the text gives no weight saved per unit, no flight or thermal results for the bare ESC, and no replacement mount design.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Reason for the teardown, motor and phase wire removal |
| 2-3 | Silicone potting and hot air removal of the surface layer |
| 4 | Cutting LED and signal wires, choosing a container |
| 5-6 | Solvent choice, quantity, safety, sealing, 20-hour result |
| 7 | Removing the loosened silicone and the capacitor |
| 8 | Clearing the two-board ESC, syringe method, lower screws |
| 10 | Grinding off the aluminum shell, new capacitor, power-on test |
| 11-16 | Photos of the bare ESC from several sides |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
