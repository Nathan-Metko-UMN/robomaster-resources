# RoboMaster EP course project brief: autonomous line following and target recognition

<!-- source: https://github.com/ogusukunitoki989-svg/robomaster-ep-autonomous-driving -->
<!-- section: s1-ep/teaching -->
<!-- about: Course project brief for the RoboMaster EP: follow a track by camera, recognize 3 of 5 targets with YOLO and hit them with infrared, with full scoring rules. -->

A 6-page assessment brief for a 3-week student course project on the RoboMaster EP robot, found in a GitHub repository for EP autonomous driving. The school is not named. It is a class assignment, not a RoboMaster competition document, and it contains no code or solution.

[Chinese PDF](https://raw.githubusercontent.com/ogusukunitoki989-svg/robomaster-ep-autonomous-driving/main/%E5%AE%9E%E8%B7%B5%E9%A1%B9%E7%9B%AE%E4%B8%80%EF%BC%9A%E6%99%BA%E8%83%BD%E9%A9%BE%E9%A9%B6%E4%B8%8E%E8%AF%86%E5%88%AB.pdf) · [Repo](https://github.com/ogusukunitoki989-svg/robomaster-ep-autonomous-driving) · 6 pages

## Key points

- Task: a mecanum-wheel EP, controlled from a PC in Python through the SDK, follows a track by camera, stops at target zones, recognizes the picture, fires its infrared emitter at it, then drives on to the finish.
- Track: 20 to 40 m long, only 25 to 35 cm wide, laid flat on the floor, with 5 fixed target stands holding A4 pictures. Teaching assistants place the pictures at random before the assessment starts.
- Target choice is part of the task: the robot must pick 3 of the 5 targets on its own. Weights are tent 1, bunker 2, bridge 3, armored vehicle 4, tank 5.
- Each shot scores ring value times picture weight. The center ring is worth 5 and each ring outward loses 1. The last infrared position before the robot drives away counts. The worked example on page 2 gives the third ring 2 points, which does not fit this rule (it should be 3).
- The 100 points split into 10 for starting and following the track, 15 for recognition (5 per target, printed on the PC), 60 for shooting and 15 for stopping inside the finish area.
- Penalties: no start within 30 s gives zero for that run. Leaving or touching the track edge costs 2 points each time, up to 10, if the robot recovers alone; if it cannot, the run ends. The better of two runs counts.
- Expected software: an Anaconda environment with the EP SDK, PID line following, any YOLO version for the pictures, and ring detection to correct the infrared aim. The road detection method is free.
- Reuse idea: teams of two, 3 weeks and a ready-made two-page score sheet make this a good model for a vision and control training exercise for new members.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Goals, schedule, robot, track size and track drawings |
| 2 | Task flow, target weights, scoring and penalties |
| 3 | Required skills and assessment rules |
| 4 | SDK documentation link and target picture types |
| 5-6 | Score sheet for two runs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
