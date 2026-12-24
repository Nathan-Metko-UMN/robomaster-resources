# Code tour: SimulatorX: multiplayer RMUC 2023 match simulator in Unity, South China Tiger (SCUT)

<!-- source: https://github.com/scutrobotlab/SimulatorX -->
<!-- section: autonomy/simulation -->
<!-- about: Unity multiplayer game that simulates RoboMaster 2023 matches, with server-run rules, robot driving, auto-aim and replay, by South China Tiger. -->

A Unity 2020.3.22f1 (C#) multiplayer game that simulates RoboMaster matches, with a server that runs the rules and clients that show the result. The README lists Windows and Linux for server and client, plus an Android client. It is a complete game with known physics bugs. Only part of its code was read for this tour.

[Repository](https://github.com/scutrobotlab/SimulatorX) · SouthChinaTiger (South China University of Technology) · 2023 · license: GPL-3.0 · commit `dd6f250` of 2026-11-30 · [README notes](../repos/scutrobotlab-simulatorx.md)

## How it runs

1. Build: open the project in Unity and use the `Build` menu to make a server for the chosen platform, or `Build Windows Client` for the client (`README`).
2. Events: the README describes a Flux design. An `Action` goes through the `Dispatcher` to stores, which hold both state and view. Actions run on the server, and Mirror syncs the results to clients.
3. Subscribe: each store lists its event names in `InputActions()` and handles them in `Receive()`. `Assets/Scripts/Gameplay/RobotSpawner.cs` is the shortest example. It spawns robots from `ActionID.Recorder.RobotSpawn`, only in replay mode.
4. Drive: `GroundChassis.Move()` in `Assets/Scripts/Controllers/Components/GroundChassis.cs` pushes the rigid body along the gimbal axes, scaled by the share of wheels touching the ground. The calling controllers were not shown.
5. Turn: `GroundChassis.Update()` in the same file either spins the chassis at 300 deg/s (times a multiplier) or makes it follow the gimbal yaw with a PID. It returns the angle the gimbal must turn back.
6. Aim: `StartSession<T>()` in `Assets/Scripts/Controllers/Components/Aimbot.cs` picks the visible target nearest the screen center. `Update()` predicts its motion, solves the trajectory and returns a 2D aim command.
7. Rules: `FixedUpdate()` in `Assets/Scripts/Gameplay/RobotStoreBase.cs` runs on the server only. It handles position-jump correction, experience, level-ups, armor plate lights and revival.
8. Health: `ReviveTick()` in `RobotStoreBase.cs` runs once per second. It advances revival for dead robots. Living robots in a healing zone regain 10% of maximum health, or 25% on the RMUC map when `partyTime` conditions are met.
9. Display: `RobotStoreBase.cs` sends `SetLightBarState` to child parts. `Assets/Scripts/Controllers/Child/RobotLightBarController.cs` then shows the health, revival or buff bar.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/README.md) | Dependencies, build steps, architecture with its pros and cons, and known bugs. In Chinese. Links to fuller documents on the `docs` branch. |
| [`Assets/Scripts/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts) | The team's own game scripts. Start here; most other code folders seen are third-party packages. |
| [`Assets/Scripts/Gameplay/RobotStoreBase.cs`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts/Gameplay/RobotStoreBase.cs) | Base class of all robot controllers: health, ammo, level, revival, supercapacitor state, barrel heat, power. |
| [`Assets/Scripts/Gameplay/RobotSpawner.cs`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts/Gameplay/RobotSpawner.cs) | Small store that respawns recorded robots during replay. Good first example of the event pattern. |
| [`Assets/Scripts/Controllers/Components/GroundChassis.cs`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts/Controllers/Components/GroundChassis.cs) | Omnidirectional chassis: drive force, speed limit, gimbal following, spinning, and a balancing infantry mode. |
| [`Assets/Scripts/Controllers/Components/BalancedGroundChassis.cs`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts/Controllers/Components/BalancedGroundChassis.cs) | Separate chassis class for the balancing infantry. Nearly the same code as the balance mode in `GroundChassis.cs`. |
| [`Assets/Scripts/Controllers/Components/Aimbot.cs`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts/Controllers/Components/Aimbot.cs) | Auto-aim: target choice, straight-line and power rune prediction, gravity drop correction. |
| [`Assets/Scripts/Controllers/Components/DroneChassis.cs`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts/Controllers/Components/DroneChassis.cs) | Drone movement class. Its lift and move functions are commented out. |
| [`Assets/Scripts/Controllers/Child/RobotLightBarController.cs`](https://github.com/scutrobotlab/SimulatorX/blob/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scripts/Controllers/Child/RobotLightBarController.cs) | Light bar on each robot: health, revival progress, buff. |
| [`Assets/AdditionalAssets/RobotArm/Scripts/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/AdditionalAssets/RobotArm/Scripts) | Robot arm scripts. `RobotArmBehavior.cs` turns one joint toward a target within limits. |
| [`Assets/AdditionalAssets/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/AdditionalAssets) | Extra models and tools: arm, navigation mesh components, ground, and folders with Chinese names for the ore exchange station and the ring-shaped high ground. |
| [`Assets/Scenes/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/Scenes) | Unity scenes, according to the README. |
| [`Assets/Resources/Language/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/Resources/Language) | Interface language packs, according to the README. Look here for the interface text. |
| [`Assets/Mirror/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/Mirror) | Third-party Mirror networking library, including the Telepathy TCP and SimpleWeb transports. |
| [`Assets/Doozy/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/Doozy) | Third-party Doozy UI package. It accounts for a very large number of files; skip it when reading. |
| [`Assets/Shift - Complete Sci-Fi UI/`](https://github.com/scutrobotlab/SimulatorX/tree/dd6f250825ae94e910757d08952683915b622a5c/Assets/Shift%20-%20Complete%20Sci-Fi%20UI) | Third-party menu package. `MainPanelButton.cs` in it is tied to the `I18N` translation class. |

## To run it on your robot

- Editor: the README names Unity 2020.3.22f1, Blender 2.93 and Rider. Install that Unity version before opening the project.
- Drive feel, `GroundChassis.cs`: force is mass x 12, or mass x 25 with the supercapacitor. Sideways force is 0.7 of forward. The default speed limit is 4 m/s, doubled with the supercapacitor.
- Drag, `GroundChassis.cs`: the drag factor is 3200 (2816 in `BalancedGroundChassis.cs`) and does not scale with mass, while drive force does. Retune it if you change a robot's mass.
- New robot model: the `GroundChassis` constructor needs a `Rigidbody`, a `Collider` and at least one `WheelCollider`, and throws an exception otherwise. Pass the gimbal yaw transform as `ptzYaw` to get gimbal following.
- Gimbal following, `GroundChassis.cs`: PID gains are fixed in code at 0.1, 0.2 and 0.01, repeated in three branches. Change all of them, plus the copies in `BalancedGroundChassis.cs`.
- Auto-aim, `Aimbot.cs`: default muzzle speed is 30 m/s and gravity is -9.8 m/s^2. Call `UpdateAttribute()` with your robot's muzzle speed. Pass your own camera to the constructor.
- New season rules, `RobotStoreBase.cs`: experience every 12 s (0.2 infantry, 0.4 hero), healing of 10% or 25% per second, and revival at 10% health are fixed in code. Maximum health and level-up cost come from `AttributeManager`.
- New field: rules in `RobotStoreBase.cs` branch on `MapType.RMUL2022` and `MapType.RMUC2022`. A new map type needs its own branch for healing, shooter unlock and jump correction.

## Worth reusing

- `Aimbot.cs`: aim point solver with motion prediction. Needs a Unity `Camera`, plus `IfVisualOnTarget` and `RandomAccessQueue` from the project.
- `Circle()` in `Aimbot.cs`: finds the center of a circle through three 3D points, for power rune prediction. It is a private method, so copy it out. Pure math apart from Unity `Vector3`.
- `GroundChassis.cs`: arcade-style omnidirectional chassis with gimbal following and spinning. Depends only on Unity physics.
- `RobotArmBehavior.cs`: single-joint rotation with limits. Needs the `ArmDig` data class, which was not shown.
- Event pattern in `RobotSpawner.cs` and `RobotStoreBase.cs`: useful for recording and replay. Depends on `Dispatcher`, `StoreBase` and Mirror.

## Watch out

- The README admits unsolved bugs: robots flying into the air, shaking ground and unexplained jitter. `RobotStoreBase.cs` works around jumps by moving the robot back to an earlier position.
- The README says clients have no prediction, so play can stutter. Each machine simulates projectiles itself, though results are said to match. Too many actions can stall the server for everyone; 2023 only partly fixes this.
- In `DroneChassis.cs`, the bodies of `Buoyancy()` and `Move()` are commented out, and `Rotate()` has no live input. A comment says the drone is moved by its transform for now.
- In `RobotStoreBase.cs`, the revival bar value adds `requiredAdded` after the division, not to the divisor. After an instant revival adds 20, the value sent goes far above 1.
- In `Aimbot.cs`, `Update()` reads the target position before checking whether the target is null, so a destroyed target can raise an error.
- `RobotArmBehavior.cs` reads `localRotation.x`, `.y` or `.z` as angles. These are quaternion components, not degrees, so joint limits and targets are not in degrees either.
- Map names still say 2022 (`RMUC2022`, `RMUL2022`) in this 2023 version. Do not take rule values from the code without checking the current rulebook.
- The project is GPL-3.0, but Doozy file headers say that code may only be used under the Unity Asset Store license agreement. Check the terms of bundled packages before sharing a copy.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
