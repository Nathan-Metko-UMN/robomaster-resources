# Fluorescent 17 mm projectile UV charging device: install guide and FAQ (file dated 2024-08)

<!-- source: https://github.com/Meta-Team/Datasheets -->
<!-- section: parts/referee-parts -->
<!-- about: Official guide to mounting, wiring and troubleshooting the UV lamp kit that charges 17 mm fluorescent projectiles. -->

Official 4-page guide to the UV lamp kit that makes 17 mm fluorescent projectiles glow, needed on every robot with a 17 mm shooter at the finals. Shared in Meta-Team's datasheet repository; the file is dated 2024-08-14 and names no season. Check current rules before relying on it.

[Chinese PDF](https://raw.githubusercontent.com/Meta-Team/Datasheets/master/RoboMaster%20%E8%A7%84%E5%88%99%E4%B8%8E%E8%A7%84%E8%8C%83/%E5%85%85%E8%83%BD%E8%A3%85%E7%BD%AE%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%26FAQ.pdf) · [Repo](https://github.com/Meta-Team/Datasheets) · 4 pages

## Key points

- Why it exists: the finals moved to all-plastic glowing projectiles to improve 17 mm accuracy. They must be lit by UV between the feeder wheel and the friction wheels. This covers infantry, sentry, drone, and any hero with a 17 mm shooter.
- Kit parts: an XT30 power lead, a constant-current LED driver (12-30 V input) and two 390 nm UV lamp boards. A team gets 8 driver sets (6 plus 2 spares), 18 lamp boards, 8 m of wire and 50 projectiles.
- Placement: cut matching slots on both sides of the feed tube, about one projectile (17 mm) before the friction wheels. Each board has four half-round notches, 1.6 mm in diameter, for fixing.
- Tuning: too close to the friction wheels gives too little charge at high fire rate; too far lets the glow fade at low fire rate. Mount the boards as far back as possible while the next projectile to fire still glows clearly.
- Power: ground robots can use the referee system's 24 V Ammo-Booster port, which switches on at match start. On drones the shooter already uses that port, so teams must make a splitter and connect the device in parallel.
- Heat: the back of the board stayed at or below 75 C after 1 h at 24.5 C ambient. A metal feed tube is advised, since printed or plastic tubes may soften or melt. Leave the back of the board uncovered.
- Wiring: do not connect the two lamp boards in parallel, because that lowers their power. The driver holds 210 +/- 20 mA, so raising the input voltage does not make the lamps brighter.
- More than two boards are allowed, but teams must make the extras. Wire four boards in series and feed the driver 24 V, because 12 V cannot hold the set current with that many boards.
- Homemade boards: use an aluminum-core PCB and 2835-package 390 nm LEDs, four in parallel per board. Ordinary FR4 sheds heat poorly and can burn out the LEDs. The guide links an LED that was officially tested.
- Dead LEDs usually mean a bad solder joint. Heat the board from the back with hot air and add solder paste; heating from the front can damage the LEDs. Insulate all joints, since the board is aluminum.
- Safety: do not shine the lamps at people, as long exposure can harm eyesight. Seal the gaps between the lamp boards and the feed tube to limit UV leaks.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose, kit parts, wiring diagram, dimensions |
| 2 | Installation steps, power connection, heat and UV safety |
| 3 | Packing list; FAQ on current, heat, limit switch conflicts, homemade boards, lifetime |
| 3-4 | Fixing LEDs that do not light |
| 4 | FAQ on placement tuning, input voltage, using four boards |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
