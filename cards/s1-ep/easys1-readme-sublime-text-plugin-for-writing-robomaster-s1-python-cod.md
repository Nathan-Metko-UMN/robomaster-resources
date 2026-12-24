# EasyS1 README: Sublime Text plugin for writing RoboMaster S1 Python code (2019)

<!-- source: https://github.com/kairo-pi/RoboMaster-Easy-S1 -->
<!-- section: s1-ep/projects -->
<!-- about: README of a 2019 Sublime Text plugin that autocompletes RoboMaster S1 Python functions and enum values; code must still be pasted into the app. -->

README for EasyS1, a one-person Sublime Text plugin from 2019 that adds code completion for the DJI RoboMaster S1 Python functions. It was written when DJI had no standalone S1 SDK, so check for newer official tools first. It covers the S1 education robot, not competition robots.

[Chinese PDF](https://raw.githubusercontent.com/kairo-pi/RoboMaster-Easy-S1/master/README.pdf) · [Repo](https://github.com/kairo-pi/RoboMaster-Easy-S1) · 5 pages

## Key points

- The plugin completes S1 function names, lists the allowed values of enum parameters, and links to the official site and forum.
- Main limit: it cannot talk to the robot. The author had no access to the app's backend, so finished code must be copied by hand into the RoboMaster app to upload it.
- Install: with Sublime Text 3, download the GitHub zip and unpack it into the Packages folder (Preferences menu, Browse Packages).
- For each new .py file, press Ctrl+Shift+P and type sss1 to set the syntax to S1, which extends the Python syntax.
- Completion covers eight modules: robot_ctrl, gimbal_ctrl, chassis_ctrl, armor_ctrl, gun_ctrl (shooter), led_ctrl, vision_ctrl and media_ctrl (camera and speaker).
- Type abbreviations without a dot, because a dot breaks the completion. Example: chacmwt finds chassis_ctrl.move_with_time, and chacmove lists all chassis movement functions.
- After a completion, the cursor sits on the first parameter; Tab moves to the next one and finally to the end of the call.
- For enum parameters, retype the enum's name or a short form in place to get its values. Example: arenu for armor_enum in led_ctrl.set_flash offers 7 choices, six LED positions plus all.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose, limits, installation and setting the S1 syntax |
| 2 | Code completion and the list of S1 modules |
| 3 | Abbreviation habits and filling in function parameters |
| 3-4 | Enum parameters, with the LED flash example |
| 4-5 | Apache 2.0 license notice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
