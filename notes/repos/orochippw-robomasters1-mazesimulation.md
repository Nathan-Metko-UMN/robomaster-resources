# RoboMaster S1 maze simulation in Webots with a maze generator (team not stated)

<!-- source: https://github.com/OroChippw/RoboMasterS1-MazeSimulation -->
<!-- section: autonomy/simulation -->
<!-- about: Webots R2023b simulation of a DJI RoboMaster S1 in a maze, with a maze generator and a Python controller class that you complete yourself. -->

A Webots simulation in which a DJI RoboMaster S1 model must drive through a maze. By GitHub user OroChippw. It supplies the robot model, one ready-made maze (`Maze01.wbt`) and a depth-first-search maze generator. The maze-solving controller is left for you to write in Python.

[Repository](https://github.com/OroChippw/RoboMasterS1-MazeSimulation) · Python · license: MIT · last change 2024-02-19

## What you need

- Windows (developed on Windows 10 Professional)
- Webots R2023b
- Python 3.7 (the author's version, not stated as a strict requirement)

## Build and run

1. For the ready-made maze, open `Maze01.wbt` in Webots. The README does not give its folder; `worlds/` is the likely place.
2. Complete the `RobotController` class in `controllers/S1_PyController.py`. It must return ASCII key codes, which simulate key presses that drive the S1.
3. Use these keys: W/S forward and back, A/D slide left and right, Q/E turn about the chassis center, up/down arrows gimbal pitch, left/right arrows gimbal yaw.
4. To make a new maze, run `cd maze_generator`, then `python Maze_Generator.py`. Enter the number of rows and columns, each greater than 4.
5. Find the generated `maze.wbt` in `maze_generator/output`. One README line calls it `maze.gbt`, which looks like a typo.
6. Paste the full text of `robot.wbt` at the end of the generated maze file, then assign the controller to the robot by hand.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/OroChippw/RoboMasterS1-MazeSimulation/blob/master/README.md) | English instructions: key table, wheel numbering, maze generation |
| `controllers/S1_PyController.py` | Python controller with the `RobotController` class you must complete (path as given in the README) |
| `maze_generator/Maze_Generator.py` | Depth-first-search maze generator that asks for rows and columns |
| [`worlds/`](https://github.com/OroChippw/RoboMasterS1-MazeSimulation/tree/master/worlds) | Folder name suggests the Webots world files; contents not listed |
| [`protos/`](https://github.com/OroChippw/RoboMasterS1-MazeSimulation/tree/master/protos) | Folder name suggests Webots PROTO model definitions; contents not listed |
| documents/Introduction to Webots.pdf | Webots introduction recommended by the author |

## Good to know

- No maze-solving algorithm is described. The README sets it as the exercise and suggests using the model's sensors and camera.
- The task is to enter at the lower right corner and leave at the upper left. The README says there is exactly one path.
- Mecanum wheel indexes are 0 front left, 1 back left, 2 front right, 3 back right. Each wheel has a motor and a sensor.
- The S1 model has too many points for the generator to import it directly, so each generated maze needs the manual paste step.
- Do not casually edit the WorldInfo part of `_display_maze` in `Maze_Generator.py`. The author warns it can break the coordinate system or stop the mecanum wheels from sliding sideways.
- Only Python controllers are supported. The code was developed and tested only on Windows and may have problems on Linux.
- This simulates the consumer S1 robot in a maze. The README mentions no competition robot, referee system, auto-aim or transfer of code to a real S1.
- The README has a full English version. A PowerPoint guide to the experiment in the top folder has a Chinese file name.
- MIT license. Last change February 2024. The author credits `PeytomX/RoboMasterS1_Webots` and `PriyankaPrakashChand/Micromouse_E-Puck` as references.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
