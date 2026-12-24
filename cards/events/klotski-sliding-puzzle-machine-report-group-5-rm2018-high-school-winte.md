# Klotski sliding-puzzle machine report, Group 5, RM2018 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: Short high school winter camp report on a two-axis stepper machine and search program for solving a Klotski sliding-block puzzle. -->

Five-page report by a seven-person student group at the RoboMaster 2018 high school winter camp. They built a two-axis machine that slides the wooden blocks of a Klotski (Huarong Dao) puzzle. It is a camp challenge, not a competition robot, so it has little direct use for RMUC or RMUL.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155721bgbmbcwaaa8bm3jj.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-%E5%8D%8E%E5%AE%B9%E9%81%93-5%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 5 pages · Group 5, RM2018 high school winter camp · 2018

## Key points

- The group dropped a three-degree-of-freedom arm because it had too many variables and might be mechanically unstable. They built a two-axis frame like a laser engraver, with stepper motors and belt drive.
- A pointed metal rod moves the blocks. The tip fits the gap left by the blocks' rounded corners, so it can pry apart two blocks that touch.
- Travel was calibrated by testing: 335 degrees of stepper rotation moves one block length and 168 degrees moves half a block. The operator had one-key full-step, half-step and fine-adjust moves.
- Control ran on an Arduino Uno, chosen for quick development and because no 8051 board was on hand. Serial commands from a Delphi desktop program replaced the planned four soldered buttons, which allowed live tuning.
- The solver is a breadth-first search in C++. Repeated board states are removed by defining a comparison between two boards and storing them in an STL map (a red-black tree), not a true hash table.
- The system was not automatic. In the match one member set up the blocks, one typed the layout into the solver and read out moves, and an operator sent them to the machine.
- Admitted weaknesses: the puzzle base was fixed to the Makeblock frame with hot glue, which will not last (they would 3D print brackets), and the mechanism mostly followed online examples.
- The belt pulley bore did not match the stepper shaft, so belt load was uneven during motion. They had to align the pulley with the shaft to reduce stretching and slack.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Requirements and two-day work schedule (February 9 to 10, day and night sessions) |
| 2 | Design choice, pointed rod, step calibration |
| 3 | Controller, serial control, solver, assembly problems |
| 4 | Match workflow and technical lessons |
| 5 | Team reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
