# Friction Wheel Design Guide for 42 mm Hero Shooters, NUAA Changkong Yufeng, 2024

<!-- source: https://bbs.robomaster.com/wiki/91166/54152 -->
<!-- section: mechanical/shooter -->
<!-- about: NUAA guide to accurate 42 mm friction wheel shooters: error sources, wheel spacing, concave wheels, centering, motor choice, fits and wear. -->

A 12-page guide (September 2024) from the NUAA team on what makes friction wheel shooters inaccurate and how to fix it. It is based on a single-stage 42 mm hero shooter. The author says most conclusions come from testing, not strict proof, and multi-stage designs were barely tested.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/b98a53d00cb548a2a3d8346e48439cf0/%E6%91%A9%E6%93%A6%E8%BD%AE%E8%AE%BE%E8%AE%A1%E6%8C%87%E5%8D%97.pdf) · [Forum post](https://bbs.robomaster.com/wiki/91166/54152) · 12 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2024

## Key points

- Error sources for lob shots: front-back spread comes mostly from muzzle speed, and 0.1 m/s of variation moves the impact by over 10 cm. Left-right spread comes mostly from the exit angle set by the wheels. Spin matters little: a 1000 rpm mismatch between wheels shifted hits only about 13 cm at 15 m.
- Momentum exchange fits their tests better than energy exchange. Exit speed variation is about m/(M+m) times entry speed variation (m projectile, M equivalent wheel mass), so add wheel inertia and keep the feed speed steady.
- Wheel spacing is a compromise. Too wide and the projectile slips and never reaches wheel speed; too tight and uneven rebound adds error. Test around a known value, such as the 2021 SJTU hero: 7 mm rubber, 55A hardness, 2.25 mm compression per side.
- Muzzle speed rises with temperature. They found polyurethane friction and hardness almost constant from 10 to 40 C, and blame elasticity: when warm, less energy is lost in compression and the rebound pushes harder. Projectile size also varies (42.5 +/- 0.5 mm); thicker rubber absorbs this better.
- Final design: two concave wheels driven by 3508 motors. A flexible coupling passes torque but not motor runout, and a deep groove ball bearing near the contact zone locates the wheel. A U-groove bearing plus one rubber wheel centers the projectile.
- Reported match results: over 50% lob shot hit rate and horizontal spread of roughly half a small armor plate at 20 m. Muzzle speed range grew to about 0.2 m/s in matches, because a heavily loaded feeder wheel made entry speed unsteady.
- Wear: flat wheels shed powder that can block the speed sensor's optical gates. Their concave wheels (43 mm arc diameter) ran from March through the national finals with no visible wear. If spacing is too wide, though, constant slipping strips the projectile surface.
- Motor control: 3508 speed noise could not be tuned below about +/-10 to 15 rpm. A 5005 motor with sensorless FOC and a larger wheel supported at both ends held +/-3 rpm. A sensorless FOC ESC on the 3508 also helped slightly.
- Fits: do not locate the wheel on the 3508 rotor (about 42 mm, imprecise); bore it 42.2 mm or more. Locate on the 7 mm shaft with a JS or H transition fit. Use transition fits for thin-wall bearings too, since tight fits add drag and heat.
- Centering options compared: V-grooves shift the axis up or down with projectile size, three bearings can land unevenly in surface dimples, and paired U-grooves can seat wrongly. A powered second-stage feed wheel steadies entry speed but needs careful spacing.
- Cheap inertia test: a fully filled 3D-printed flywheel ringed with steel screws survived 9000 rpm behind shielding. A CNC flywheel can exceed five times normal wheel inertia. Printed wheels are for testing only, never for matches.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Scope and limits of the guide |
| 2-3 | Trajectory error analysis for lob shots |
| 3 | Momentum model of muzzle speed variation |
| 3-5 | Compression, rebound, temperature and spread |
| 5-6 | Comparison of other teams' shooter types, 2023 and 2024 |
| 6-7 | The team's final design and match results |
| 7-8 | Motor and wheel wear, concave arc choice |
| 8-9 | Projectile centering and single-shot stops |
| 9 | Motor choice and speed control |
| 10 | Fits, tolerances and flywheel inertia |
| 10-11 | Rubber thickness and hardness, multi-stage wheels, spacing |
| 12 | Barrel, suppliers, 3D printing, where not to save money |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
