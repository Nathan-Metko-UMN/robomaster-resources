# Robotic Arm Fast Iterators: browser reach and link-length tool for engineer arms, Trident

<!-- source: https://github.com/trident-rm/Mathmatic-Robotic-Arm-Fast-Iterators -->
<!-- section: tools/calculators -->
<!-- about: Offline browser tool that plots an engineer arm's reach within joint limits and checks it against assembly tasks and size limits, with optional MATLAB code and no collision or dynamics checks. -->

Offline single-file web tool from Trident RoboMaster for designing an engineer robot's arm. It models one or two arms as joints and links, plots the reachable space within joint limits, checks it against the rulebook's three assembly levels and size limits, and animates the insertion sequence. It covers kinematics only.

[Repository](https://github.com/trident-rm/Mathmatic-Robotic-Arm-Fast-Iterators) · JavaScript · Trident RoboMaster · license: not stated · last change 2026-10-11

## What you need

- Recent Chrome, Edge or Firefox; no install or network needed
- Node.js, only to rebuild the HTML file or run the headless checks
- MATLAB with Robotics System Toolbox, only for the optional cross-checks and batch calculation

## Build and run

1. Clone the repository and double-click `build/armBuilder.html`.
2. At the prompt choose the example (a 7-segment Tongji arm with rules and chassis sizes filled in), the last session, or a new model. `build/armBuilder.html#demo` opens the example directly.
3. For a new arm, follow the wizard: single or dual arm, base yaw, each joint and link, arm position in the world frame, then the gripper insertion axis.
4. Drag the joint sliders to see poses and reach, read the task results panel, and save the model as JSON.
5. To add a permanent arm or rule set, copy a file in `web/src/configs/`, edit the numbers, and add a line to `index.txt` there.
6. After any source change, run `node web/build.js` from the repository root to regenerate `build/armBuilder.html`.
7. Link-length search has no interface now; run it headless with `node web/checks/t11_search.js`.
8. Optional MATLAB use: run `matlab/setup.m`, then `app = armFeasApp;`. Edit the arm in `matlab/model/armSpec.m`.

## Where things are

| Path | What is there |
|---|---|
| `build/armBuilder.html` | Ready-to-use tool in one file |
| `web/src/configs/` | Arm shapes, competition rules and chassis sizes; includes `tongji.js`, `demo3dof.js` and `dual_demo.js` |
| `web/src/modules/` | Engine: kinematics, task rules, chassis sizes, config layer |
| `web/src/modules/t11_link_mod.js` | Link-length search and re-check engine |
| `web/checks/` | Headless Node.js self-checks, including arm swap and multi-arm tests |
| `web/build.js` | Combines the source modules into the single HTML file |
| `matlab/model/armSpec.m` | Arm definition for the MATLAB version |
| `matlab/core/` | Reachable-set calculation, interface and export |
| `docs/notes/` | Analysis reports on link changes and on the MATLAB frame and unit errors |
| `docs/data/` | Example arm model and check outputs |
| [`HISTORY.md`](https://github.com/trident-rm/Mathmatic-Robotic-Arm-Fast-Iterators/blob/main/HISTORY.md) | Development log, bug reviews and measured data |

## Good to know

- No collision, dynamics or gravity checks, including between two arms. The chassis box is display only, and sampled poses can put the tool tip about 9 mm below ground.
- Size checks use a 1200 x 1200 x 1100 mm box, a 1500 mm diameter limit sphere and a 576.3 mm ground circle. Task poses come from rulebook table 5-10; confirm all of these against your season's rules.
- In the example study, cutting total link length from 1064 to 908 mm raised the strict pass rate from 9% to 20%. Maximum reach fell from 985 to 865 mm and reachable voxels by 20%.
- Strict pass means position error under 3 mm, angle error under 3 degrees, and over 5 degrees of margin at the tightest joint.
- For level 3 assembly over 300 poses, the example arm could assemble 85.7% and also turn the part 90 degrees either way in 77.7%. The main bottleneck is tilting the energy unit upright about the P axis.
- The README says section 6 of the link report is outdated: it locked tool roll, so its claim that link changes cannot achieve level 3 does not hold.
- The solver can stop at local minima, so an 'unreachable' result is less certain than a 'reachable' one. The panel tests only 48 poses in 2.5 s; set `window.__L3OPTS` for a longer run.
- The MATLAB solver check once reported 0/200 because of a 90 degree frame mismatch and mm read as m. After the fix it solved 199/200 with 0.00 mm median position error.
- No license is stated. The README and `HISTORY.md` are in Chinese. `xigongda.js` is still a copy of the Tongji example, not real data for that arm, and wizard-made arms have no rules or chassis sizes until you add them.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
