# SolveTrajectory: C ballistic solver with air drag for rm_vision auto-aim

<!-- source: https://github.com/CodeAlanqian/SolveTrajectory -->
<!-- section: vision/prediction-ballistics -->
<!-- about: C example that solves gimbal pitch by iterating a gravity and horizontal air drag model, for the embedded control side of chenjunnn's rm_vision auto-aim. -->

Small C example by CodeAlanqian for the embedded control side of auto-aim. Given a target position (x, y, z), it solves the gimbal pitch needed to hit it, allowing for gravity and horizontal air drag. It pairs with chenjunnn's whole-robot state estimator. No robot type or team is named.

[Repository](https://github.com/CodeAlanqian/SolveTrajectory) · C · license: not stated · last change 2024-03-22

## What you need

- Target data from chenjunnn's auto-aim with whole-robot state estimation (rm_vision)
- Muzzle speed v0 as an input to the model
- Drag coefficient k1 for the projectile in use

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/CodeAlanqian/SolveTrajectory/blob/master/readme.md) | Coordinate conventions, drag derivation, iteration method and references, in Chinese with equations |
| [`ECterminal.c`](https://github.com/CodeAlanqian/SolveTrajectory/blob/master/ECterminal.c) | Embedded control side file, the likely starting point for porting to a robot |
| [`SolveTrajectory.c`](https://github.com/CodeAlanqian/SolveTrajectory/blob/master/SolveTrajectory.c) | Debugging file, according to the README |
| [`SolveTrajectory.h`](https://github.com/CodeAlanqian/SolveTrajectory/blob/master/SolveTrajectory.h) | Header file |
| [`SolveTrajectory.exe`](https://github.com/CodeAlanqian/SolveTrajectory/blob/master/SolveTrajectory.exe) | Prebuilt Windows executable; its use is not described |
| [`.vscode/`](https://github.com/CodeAlanqian/SolveTrajectory/tree/master/.vscode) | VS Code settings.json and tasks.json, according to the README file list |
| [`md_pic/`](https://github.com/CodeAlanqian/SolveTrajectory/tree/master/md_pic) | Probably the README pictures; the README file list calls the folder pic/ and lists coordinate, projectile, projectile model and rotation images |

## Good to know

- Method: aim at a temporary point, compute where the projectile really lands, add the height error to the temporary point, and repeat 10 to 20 times. The result is the final pitch angle and height correction.
- Drag acts only on horizontal motion; vertical motion sees gravity alone. The author justifies this by short 1v1 range and small barrel angles, so treat long or steep shots such as lob shots as outside the stated assumptions.
- Flight time is t = (exp(k1*s) - 1) / (k1*v0*cos(pitch)), with s = sqrt(x^2 + y^2). Height is z = v0*t*sin(pitch) - g*t^2/2.
- For the small projectile (3.2 g +/- 0.1 g, 16.8 mm +/- 0.2 mm) the README calculates k1 = 0.038 at 25 C and standard pressure, and says the real value is larger. Tune it by test firing.
- Drag inputs: sphere coefficient 0.47; air density 1.169 kg/m^3 at 25 C or 1.293 kg/m^3 at 0 C. No value is given for the 42 mm projectile, so a hero needs its own k1.
- Axes are right-handed, with yaw about z and pitch about y. The README defines positive rotation as counterclockwise seen from the positive axis toward the origin. Check signs against your gimbal.
- The README section titled as the complete trajectory model is empty. Only the ideal parabola and the horizontal-drag model are covered.
- No build steps, target board, compiler, wiring or accuracy results are given. This note is based on the README and file list; the source code was not read.
- No license is stated, so ask the author about reuse terms. Last change was 2024-03-22; check that the data format still matches your rm_vision version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
