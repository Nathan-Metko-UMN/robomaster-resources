# Alliance Simulator (ASTROBOTMaster): Unity manual-aim trainer for infantry operators, 2025

<!-- source: https://github.com/HoujiaZhou/ASTROBOTMaster -->
<!-- section: strategy/operator-training -->
<!-- about: Unity 6 trainer for infantry operators to practice manual aim on spinning targets and power runes, with steps for importing your own robot model. -->

Unity 6 simulator by an infantry operator for practicing manual aim before a match: shooting spinning targets and small and large power runes, and driving your own robot model on the field. Referee system modeling and game logic are unfinished, and there is no networked play.

[Repository](https://github.com/HoujiaZhou/ASTROBOTMaster) · C# · 2025 · license: not stated · last change 2025-08-01

## What you need

- Unity 6000.1.9f1 or newer (README says lower versions also work)
- The project's unitypackage (not visible in the top-level file list)
- Your robot model as FBX, ideally with chassis and gimbal as separate files
- Blender or another modeling tool to set the gimbal pivot points
- A field model to import
- Keyboard and mouse

## Build and run

1. Install Unity 6000.1.9f1 or newer and import the unitypackage. To try it without your own model, use the omni wheel robot or hero prefab that the README says is in the archive.
2. For your own robot, export FBX with chassis and gimbal separate. Set each origin on the yaw or pitch axis in the modeling tool first, or the gimbal will move wrongly.
3. Assemble the model under one parent object at the chassis, with the gimbal inside it. Add `normalRobotControl` and a `Rigidbody` to the parent and set the mass. The README says the unit is g, but Unity normally treats mass as kg.
4. Give each wheel a collider, a `Rigidbody`, a `WheelCheck` component and a `Fixed Joint` linked to the parent `Rigidbody`. Add one large collider for the body.
5. In `normalRobotControl`, assign Gimbal, Chassis, Movebody (parent `Rigidbody`) and the four `WheelCheck` entries. Set MaxSpeed and PID, and leave `WheelAnimationEnable` unchecked.
6. Bind the yaw and pitch axes in the Gimbal settings, set the supercap values for the speed you want with Shift held, assign 17 mm or 42 mm spheres as projectiles, then import the field model.
7. TrainMode: pick a target, then a robot. Press P to change shooting parameters and the target's spin speed, translation speed and health.
8. FreeMode: pick a robot. T/G start the red small/large power rune, Y/H the blue small/large. In general: C toggles spinning, left mouse fires, Shift uses the supercapacitor, Esc then exit lets you choose again.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HoujiaZhou/ASTROBOTMaster/blob/master/README.md) | Purpose, controls, robot import steps and to-do list (Chinese) |
| [`Scenes/`](https://github.com/HoujiaZhou/ASTROBOTMaster/tree/master/Scenes) | Unity scenes, by folder name; contents not listed |
| [`Script_`](https://github.com/HoujiaZhou/ASTROBOTMaster/blob/master/Script_) | Listed without a trailing slash, unlike the folders; by name the C# scripts, but contents are not shown |
| [`resource/`](https://github.com/HoujiaZhou/ASTROBOTMaster/tree/master/resource) | Project resources, by folder name; contents not listed |
| [`Settings/`](https://github.com/HoujiaZhou/ASTROBOTMaster/tree/master/Settings) | Unity project settings assets, by folder name; contents not listed |
| [`InputSystem_Actions.inputactions`](https://github.com/HoujiaZhou/ASTROBOTMaster/blob/master/InputSystem_Actions.inputactions) | Unity Input System action definitions |

## Good to know

- It trains the human operator. The README describes no auto-aim code, camera output or interface for testing vision software.
- The author built it because their team rarely managed to use auto-aim in matches. Multiplayer was dropped as the main goal after another simulator, RoboSoul, was announced.
- The author reports an average hit rate of about 30% with manual aim in matches, apart from some affected by jams. There is no before-and-after comparison showing what the simulator contributed.
- The simulated fire rate is 20 Hz. The README does not mention barrel heat or power limit simulation.
- If an imported robot will not move, the README's advice is to raise the P gain in `normalRobotControl`. It gives no reference PID, mass or supercapacitor values.
- The top level looks like the contents of a Unity Assets folder: no `Packages` or `ProjectSettings` folder is listed. Cloning alone may not give a project that opens directly.
- The README gives no download link for the unitypackage or archive and mentions no prebuilt executable. Check the repository's releases page or ask the author.
- Still on the to-do list: the remaining referee system models, game logic, and networked play for simple matches only.
- No license is stated, so ask the author about reuse terms. The team is not named. Last change was 2025-08-01, so check field and power rune behavior against current rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
