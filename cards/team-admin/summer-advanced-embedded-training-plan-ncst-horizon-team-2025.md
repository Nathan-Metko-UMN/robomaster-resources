# Summer advanced embedded training plan, NCST Horizon team, 2025

<!-- source: https://github.com/NCST-Horizon-RM/docs -->
<!-- section: team-admin/training -->
<!-- about: Two-week summer plan that takes members with STM32 basics through Git, the Hunan University framework, match equipment and joint debugging. -->

A 4-page, two-week summer training plan from the NCST Horizon RoboMaster team's docs repository, dated June 2025. It is for members who already know basic STM32 development and will work on firmware built on the Hunan University framework.

[Chinese PDF](https://raw.githubusercontent.com/NCST-Horizon-RM/docs/main/readme.pdf) · [Repo](https://github.com/NCST-Horizon-RM/docs) · 4 pages · Horizon, NCST (North China University of Science and Technology) · 2025

## Key points

- The plan covers 10 working days: week 1 is for learning the framework, week 2 for debugging and optimization. Nearly every block ends in something to hand in, such as a merged pull request, a module document or a test report.
- Days 1-2 cover team habits before robot code. Trainees commit, branch and merge in the terminal, resolve conflicts and roll back versions in VSCode, then write a Markdown document for one framework module.
- Days 3-5 go through the Hunan University framework from the hardware up: BSP, MODULE, then APP. Trainees draw the architecture, analyze two peripheral drivers, then change chassis parameters and the gimbal calibration flow.
- Trainees must also switch between development boards using conditional compilation, and show that their function changes work.
- Days 6-7 are hands-on with match equipment: referee system firmware upgrade, video link frequency band setup, the capacitor management module and a UWB positioning accuracy check, plus fault handling.
- Day 8 is a joint task with the mechanical or vision group: take their debugging request, connect a CAN or UART protocol, test together and write an interface document.
- On day 9 each trainee proposes two optimizations; the examples are closed-loop friction wheel control and fast supercapacitor charging. Day 10 is a full demonstration of framework changes and equipment debugging.
- A training day has 1 h of framework reading, 1.5 h of demonstration, 2 h of tasks, a 1 h same-day check and 2 h of evening self-study. The plan is an outline only, with no code, wiring or worked answers.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Git and Markdown tasks, start of the framework task |
| 2 | Framework layers and modifications, equipment operation, cross-group debugging |
| 3 | Day-by-day schedule for days 1-10, optimization proposals, two-week split and daily timetable |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
