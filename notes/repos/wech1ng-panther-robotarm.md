# Panther: low-cost 6-axis sheet-metal robot arm on Damiao motors (team not known)

<!-- source: https://github.com/wEch1ng/Panther_RobotArm -->
<!-- section: mechanical/engineer -->
<!-- about: Low-cost six-axis arm using Damiao motors and about 250 RMB of sheet metal, with CAD, BOM, URDF export and a ROS Noetic workspace with MoveIt. -->

A six-axis robot arm built from Damiao joint motors and sheet-metal parts, aimed at students and RoboMaster labs that already own the motors. It includes the CAD model, BOM and a ROS Noetic workspace with basic control functions. It is a general arm, not a finished engineer robot.

[Repository](https://github.com/wEch1ng/Panther_RobotArm) · C++ · license: MIT · last change 2025-07-27

## What you need

- Damiao joint motors (models and quantity not given in the README; check `4.bom/`)
- Sheet-metal parts, about 250 RMB, plus small hardware
- ROS 1 Noetic
- MoveIt

## Where things are

| Path | What is there |
|---|---|
| [`1.Model/`](https://github.com/wEch1ng/Panther_RobotArm/tree/main/1.Model) | Mechanical model of the arm |
| [`2.ROS1_workspace/`](https://github.com/wEch1ng/Panther_RobotArm/tree/main/2.ROS1_workspace) | ROS Noetic workspace: gravity compensation, drag teaching, MoveIt planning |
| [`3.sw2urdf/`](https://github.com/wEch1ng/Panther_RobotArm/tree/main/3.sw2urdf) | URDF export of the arm from SolidWorks |
| [`4.bom/`](https://github.com/wEch1ng/Panther_RobotArm/tree/main/4.bom) | Bill of materials |
| [`README.md`](https://github.com/wEch1ng/Panther_RobotArm/blob/main/README.md) | Short Chinese overview with a demo video link and the follow-up project |
| [`LICENSE`](https://github.com/wEch1ng/Panther_RobotArm/blob/main/LICENSE) | MIT license text |

## Good to know

- The README has no steps for assembly, wiring, motor setup, building the workspace or launching it. Expect to work these out from the files.
- The README puts the sheet metal at about 250 RMB, with small materials extra. It assumes you already have the Damiao motors, so their cost is not included.
- Three functions are listed: gravity compensation, drag teaching (move the arm by hand to teach it), and MoveIt trajectory planning over ROS action communication. Demo video: https://www.bilibili.com/video/BV1w6dBYxEPu
- The author warns that `catesian_plan.cpp`, which uses MoveIt to draw a circle in Cartesian space, may have problems and needs your own testing.
- The README gives no payload, reach, repeatability, weight or joint torque figures, so check the model and BOM before judging it for ore handling.
- No RoboMaster integration is described: nothing on the referee system, a custom controller or mounting on a chassis.
- This repository holds only the original Panther arm. Later work is directed to https://github.com/Ragtime-LAB/Ragtime_Panthera.
- Plans listed for the follow-up project: control in pure Python without ROS, MuJoCo simulation and digital twin, Pinocchio, diffusion policy imitation learning, reinforcement learning, and joint control with a Unitree Go2.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept. Last change was 2025-07-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
