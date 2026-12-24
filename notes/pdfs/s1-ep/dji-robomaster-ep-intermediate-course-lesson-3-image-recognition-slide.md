# DJI RoboMaster EP Intermediate Course, Lesson 3: Image Recognition (slides, 2022)

<!-- source: https://github.com/NYP-RoboticsSG/robomaster -->
<!-- section: s1-ep/teaching -->
<!-- about: Second-stage slide lesson on making a RoboMaster EP recognize arrow markers and drive in the direction they show. -->

A 24-page classroom slide deck, partly in English, that teaches students to make a RoboMaster EP read arrow markers and drive the way they point. It is lesson 3 of the second-stage course. Shared in the NYP-RoboticsSG repository; file dated January 2022. It covers the EP education robot, not competition robots.

[Chinese PDF](https://raw.githubusercontent.com/NYP-RoboticsSG/robomaster/main/DJI%E4%BA%8C%E9%98%B6%E7%AC%AC3%E8%AF%BE%28ENGLISH%29.pdf) · [Repo](https://github.com/NYP-RoboticsSG/robomaster) · 24 pages

## Key points

- Main exercise (20 minutes): the EP recognizes an arrow marker and the chassis pans 0.5 m in the arrow's direction, without turning.
- Extension task: start at (0, 0) and follow arrow markers to an end point at (0.6, 0.75) as fast as possible.
- Smart recognition is off by default on the EP. The program must switch it on first, or the robot will not react to any marker.
- Two smart-module blocks are introduced: one turns recognition of markers, poses, pedestrians or similar robots on or off; the other returns true or false depending on whether the target is seen.
- The direction markers covered are forward arrow, left arrow, right arrow and stop.
- Four causes of failed recognition are listed: a marker tilted at a large angle, motion blur from driving too fast, dim light that makes red look too dark, and a marker that is partly hidden.

## Where to look

| Pages | Topic |
|---|---|
| 3-7 | Lesson scenario and guiding questions |
| 9-11 | What image recognition is and how the EP does it |
| 12 | Direction markers |
| 13 | Factors that hurt recognition |
| 14-15 | Smart-module programming blocks |
| 17 | Safety rules |
| 18-20 | Main exercise: plan, flowchart, reference program |
| 21-22 | Extension task and reference program |
| 23 | Lesson summary log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
