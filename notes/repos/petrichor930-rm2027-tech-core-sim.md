# rm2027-tech-core-sim: MuJoCo sim of the RMUC 2027 tech core and energy unit assembly

<!-- source: https://github.com/Petrichor930/rm2027-tech-core-sim -->
<!-- section: autonomy/simulation -->
<!-- about: MuJoCo practice simulation of the RMUC 2027 tech core and energy unit assembly, levels L1 to L3, with a drivable engineer robot and distance tool. -->

Interactive MuJoCo simulation of the 2027 tech core task for the engineer robot: six-axis tech core arm, assembly column, energy unit and a drivable engineer with its own arm. It covers the six-step assembly of rule 5.4.3 at levels L1 to L3. L4 is not implemented. Team not stated.

[Repository](https://github.com/Petrichor930/rm2027-tech-core-sim) · Python · 2027 · license: not stated · last change 2026-11-21

## What you need

- Windows 10 or later (the on-screen display uses the Microsoft YaHei font)
- Python 3.9+ in PATH
- mujoco 3.2.3, glfw, PyOpenGL, numpy, Pillow (installed by `setup.bat`)
- Optional, only for STEP to STL conversion: separate Python 3.12 with cadquery 2.8.0 and cadquery-ocp 7.9.3
- Optional, only to rebuild the meshes: the official 653 MB STEP assembly, plus the engineer robot's arm and full-assembly STEP files

## Build and run

1. Install once: double-click `setup.bat`, or run `powershell -ExecutionPolicy Bypass -File setup.ps1`. It creates `.venv`, installs dependencies and runs a headless self-check.
2. Start the simulation: double-click `run.bat`, which is the same as `.venv/Scripts/python.exe src/assemble_view.py`.
3. Check the setup: `.venv/Scripts/python.exe src/verify_steps.py`. Every line should show `[OK]`, and images go to `output/`.
4. Quick L3 run: `3` (level), `F` (start), `G` (align), `W` (insert 100 mm), `W` (raise 100 mm), `D` (P axis to 90 deg), `D` (Q axis to target), `Enter` (confirm). L1 needs only the insert; L2 adds the raise.
5. `Tab` switches control: energy unit, tech core arm, engineer arm, drive mode or camera. In drive mode, `I`/`K` drive, `J`/`L` turn and `U`/`O` lift. `Backspace` resets everything except the arm angles.
6. In arm mode, arrow keys select and jog joints by 1 deg, `T` types six joint angles, and `C`/`O` close and open the gripper.
7. `M` toggles the distance tool: click two surface points to get the straight distance and the x, y, z offsets.
8. Test driving with `python src/verify_climb.py --flat` (flat ground) or without the flag (climbs two 200 mm steps).

## Where things are

| Path | What is there |
|---|---|
| `src/assemble_view.py` | Main interactive program: arm jogging, six-step assembly state machine, distance tool, Chinese on-screen display |
| `models/tech_core_joints.xml` | Main MuJoCo model: tech core arm, assembly column, energy unit and full engineer robot |
| `models/robot_full.xml` | Generated engineer model: chassis, four mecanum wheels, lift legs and arm |
| `models/terrain.xml` | Generated terrain: visual field mesh plus box colliders for the steps |
| `src/robot_ik.py` | Damped least squares inverse kinematics for the engineer arm, and grasp detection |
| `src/verify_steps.py` | Headless check of zero pose, joint motion, insertion lock and following |
| `src/verify_robot.py` | Headless check of engineer arm grasping and assembly following |
| `tools/split_arm.py` | Splits the tech core mesh into base, five arm links and drum, and fits the joint axes |
| `tools/split_column.py` | Splits the assembly column into carriage and pin, and saves the geometry constants |
| `tools/gen_fullrobot_xml.py` | Generates the full engineer robot model |
| [`assets/`](https://github.com/Petrichor930/rm2027-tech-core-sim/tree/main/assets) | STL meshes and geometry constants |
| [`requirements.txt`](https://github.com/Petrichor930/rm2027-tech-core-sim/blob/main/requirements.txt) | Python dependencies |

## Good to know

- L4 needs two cores synchronized within 5 s. This is not implemented, so selecting L4 runs the L3 flow.
- The assembly is posed kinematically. Torques are display values only: spring parameters are in the model, but no real dynamics are computed for them. Do not use it to size motors.
- Joint limits of both arms and the gripper travel are estimates, because the source CAD has no motion data. About 180 small arm parts were grouped by proximity and some may be on the wrong link.
- The energy unit is modeled as a 95 mm diameter, 150 mm long spool with a 40 mm opening. Its inner L-shaped slot is approximated by alignment tolerance and travel depth.
- The engineer arm's inverse kinematics has no obstacle avoidance. The tech core arm has forward kinematics only. In steps 4 and 5 the engineer arm may not reach the full motion.
- The engineer model weighs 48.9 kg. Wheels are plain cylinders with uniform friction; mecanum rollers and suspension are not modeled, so driving behavior is approximate.
- The engineer comes from one specific robot CAD. Another robot needs its own STEP file run through `tools/robot_step_export.py`, the split scripts and the model generators.
- On old AMD drivers, use the project's own viewer. The README warns that `python -m mujoco.viewer` shows a black screen.
- No license is stated. The README says the meshes come from DJI's official RMUC 2027 assembly and are only for RoboMaster study and exchange. The README and on-screen display are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
