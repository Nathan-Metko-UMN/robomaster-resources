# Chapter 5: Move the Chassis, S1 classroom slides on mecanum drive (NYP RoboticsSG repo, 2022)

<!-- source: https://github.com/NYP-RoboticsSG/robomaster -->
<!-- section: s1-ep/teaching -->
<!-- about: Beginner S1 lesson slides on chassis types, mecanum wheel forces, wheel direction patterns and simple motion programming exercises. -->

A 37-page beginner lesson from a RoboMaster robotics and AI course, using the S1 robot to teach chassis types, mecanum wheel forces and simple motion programs. Author not stated; file dated January 2022 in the NYP-RoboticsSG repository. Text is part Chinese, part rough machine-style English.

[Chinese PDF](https://raw.githubusercontent.com/NYP-RoboticsSG/robomaster/main/05%E7%A7%BB%E5%8A%A8%E5%BA%95%E7%9B%98English.pdf) · [Repo](https://github.com/NYP-RoboticsSG/robomaster) · 37 pages · Not stated (hosted by NYP-RoboticsSG)

## Key points

- Level: an introductory class deck, not a competition design document. It has no motor data, dimensions, control code in text form or test results.
- Chassis comparison: legs adapt well but are complex and hard to control; wheels are simple and agile; tracks cross obstacles well but are slow; spherical robots balance well and can work on land and water.
- Suspension: non-independent is cheap and easy to maintain but less stable and absorbs shock poorly; independent lets each side move without disturbing the other and cushions better.
- Mecanum basics: rollers sit at 45 degrees to the hub. The S1 uses two left-hand and two right-hand wheels, which must be mounted in an X pattern to move in every direction.
- Force method: find which way the roller touching the ground pushes, then take friction as the opposite reaction. A right-hand wheel pushed forward gets a friction force 45 degrees to the front left.
- Wheel directions, in the order front left, front right, rear left, rear right: slide right is forward, reverse, reverse, forward. Diagonal front right is forward, stopped, stopped, forward.
- Counterclockwise rotation is listed as reverse, forward, reverse, forward in the same wheel order. These three patterns are a quick sign check for a first mecanum program.
- Programming exercises: drive a heart shape (two half arcs plus two slanted lines, sweeping the translation angle from 0 to 180 degrees in a loop) and a spiral that grows out of spinning in place.
- Dodge exercise: three quick evasive moves (left, right, left), built by adding sideways translation to in-place rotation. The curved path makes the robot harder to aim at.
- Wording trap: the English is unreliable. "Wheat wheel" means mecanum wheel, "brush the pot/pan" means the dodging move, and "scale" means scalar.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | What a chassis is, with a robot vacuum example |
| 8-9 | Legged, wheeled, tracked and spherical robots compared |
| 10 | Independent and non-independent suspension |
| 11-15 | Mecanum wheel origin, structure and S1 layout |
| 17-20 | Scalars, vectors, friction and Newton's laws |
| 21-22 | Forces on a single mecanum wheel |
| 23-24 | Whole-robot forces for translation and rotation |
| 25-27 | Wheel direction exercise and answers |
| 28-30 | Heart-shaped path exercise |
| 31-33 | Dodging exercise |
| 34-36 | Spiral path exercise |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
