# EasyS1: Sublime Text plugin for writing RoboMaster S1 Python code (2019)

<!-- source: https://github.com/kairo-pi/RoboMaster-Easy-S1 -->
<!-- section: s1-ep/projects -->
<!-- about: Sublime Text 3 plugin from 2019 that completes RoboMaster S1 Python functions, parameters and enum values; finished code must be pasted into the RoboMaster app. -->

A Sublime Text 3 plugin by Sun Jiawei that adds a syntax mode and code completion for the Python functions of DJI's RoboMaster S1 educational robot. It only helps with typing code; it cannot upload to or communicate with the robot.

[Repository](https://github.com/kairo-pi/RoboMaster-Easy-S1) · Python · license: Apache-2.0 · last change 2019-11-01

## What you need

- Sublime Text 3.0
- DJI RoboMaster S1 robot
- RoboMaster app, to upload the finished code

## Build and run

1. Download the repository as a .zip from GitHub and extract it.
2. In Sublime Text, open the Packages folder from the Preferences menu (Browse Packages) and copy the extracted folder there.
3. Create a new `.py` file and open it in Sublime Text.
4. Press `ctrl + shift + P` and type `sss1` (short for Set Syntax S1) to select the S1 syntax, which inherits from Python.
5. Type part of a module and function name, for example `chacmwt` for `chassis_ctrl.move_with_time`, then confirm with Enter or by pressing Tab twice. Do not type the dot, because it interrupts completion.
6. Fill in the first parameter, then press Tab to move to the next one and finally to the end of the call.
7. For an enum parameter, retype part of the enum name shown in the placeholder, for example `arenu` for `armor_enum`, and pick a value from the list.
8. Copy the finished code by hand into the RoboMaster app and upload it from there.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/kairo-pi/RoboMaster-Easy-S1/blob/master/README.md) | Chinese guide: installation, completion shortcuts, module list and enum usage |
| [`README.pdf`](https://github.com/kairo-pi/RoboMaster-Easy-S1/blob/master/README.pdf) | PDF file with the same base name as the README; its contents were not checked |
| [`S1.sublime-syntax`](https://github.com/kairo-pi/RoboMaster-Easy-S1/blob/master/S1.sublime-syntax) | S1 syntax definition, based on Python |
| [`S1Commands.py`](https://github.com/kairo-pi/RoboMaster-Easy-S1/blob/master/S1Commands.py) | Python file of plugin commands, judging by its name |
| [`Main.sublime-menu`](https://github.com/kairo-pi/RoboMaster-Easy-S1/blob/master/Main.sublime-menu) | Sublime Text menu definition; the README mentions links to the official site and forum |
| [`snippets/`](https://github.com/kairo-pi/RoboMaster-Easy-S1/tree/master/snippets) | Completion snippets, judging by the folder name |
| [`libs/`](https://github.com/kairo-pi/RoboMaster-Easy-S1/tree/master/libs) | Supporting files; the README does not describe them |
| [`screenshot/`](https://github.com/kairo-pi/RoboMaster-Easy-S1/tree/master/screenshot) | Screenshots, judging by the folder name |

## Good to know

- It targets the S1 educational robot, not student-built competition robots. The README describes no firmware, vision or control algorithms.
- Eight S1 modules are listed: `robot_ctrl`, `gimbal_ctrl`, `chassis_ctrl`, `armor_ctrl`, `gun_ctrl`, `led_ctrl`, `vision_ctrl` and `media_ctrl`.
- The author states that upload and robot communication are not possible because the plugin has no access to the app's backend interface. He wrote it because DJI had no standalone SDK at the time and the app's editor was limited.
- Completion matches abbreviations typed in order, so `chacmove` lists the chassis functions related to movement. Notes on each function and its parameters appear beside the suggestions.
- Enum values can be completed too. For example, `armor_enum` in `led_ctrl.set_flash()` has 7 choices: six separate LED positions plus all positions.
- The repository was created and last changed on 2019-11-01, so S1 functions added later are not covered. The README does not mention testing with Sublime Text versions after 3.0.
- The README gives the license as Apache 2.0, copyright 2019 Sun Jiawei, but the file list shows no separate license file and GitHub reports none.
- The README links to `sunjiawe/RoboMaster-Easy-S1` as the download source, so this kairo-pi repository appears to be a copy. Check that one for newer changes.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
