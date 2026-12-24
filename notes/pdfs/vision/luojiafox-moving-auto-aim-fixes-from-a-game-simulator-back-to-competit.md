# Luojiafox: moving auto-aim fixes from a game simulator back to competition code (Dec 2026)

<!-- source: https://github.com/CHEOUS128/luojiafox -->
<!-- section: vision/auto-aim -->
<!-- about: Handover on porting auto-aim timing, tracking and gimbal fixes from a game simulator to competition code, with test results and a client hit-score design. -->

An 8-page handover dated 2026-12-19 from the CHEOUS128/luojiafox repository. It explains how to port timing, tracking and gimbal fixes tested in a RoboMaster-style game into the virtual-competition auto-aim program, and how to show a hit reference score in the client. Most steps are plans, not finished work.

[Chinese PDF](https://raw.githubusercontent.com/CHEOUS128/luojiafox/main/Custom%20Terminal/whugamaster/autoaim_bridge/migration/%E5%8F%82%E8%B5%9B%E8%BF%81%E5%9B%9E%E4%BA%A4%E6%8E%A5_20261219/%E5%8F%82%E8%B5%9B%E8%BF%81%E5%9B%9E%E4%B8%8E%E7%BB%88%E7%AB%AF%E5%91%BD%E4%B8%AD%E5%8F%82%E8%80%83%E4%BA%A4%E6%8E%A5.pdf) · [Repo](https://github.com/CHEOUS128/luojiafox) · 8 pages · CHEOUS128/luojiafox (team not stated)

## Key points

- Main open bug: the YOLO GPU code returns the previous slot's result, but the tracker pairs it with the current frame's time and pose. A seven-file candidate patch carries frame ID, capture time and pose with each slot. It passed 8,809 CPU assertions but has not been applied or tested on real CUDA.
- Best measured gain: a motion-aware association gate plus midpoint gimbal timing raised hits from 309 to 408 per 1,000 shots on a target shuttling at 5 m. This is a game result with ideal plate corners, older projectile rules and a self-position input that was later removed, not a competition result.
- A separate ablation with 400 shots per version went from 35.5% to 42.25% with midpoint timing, then to 51.25% with the association gate added. The authors warn against using it to split the gain from the 1,000-shot test.
- Letting projectiles inherit the shooter's velocity moved hits from 5,592 to 6,819 per 10,000. That is a change in game physics, not a better algorithm. Hits on a still target while the shooter drove forward and back fell from 970 to 800 per 1,000.
- Already fixed in the original tracker: it now uses the real time between successful observations. Before that, a 1 m/s target was estimated at about 1.67, 5.0 and 8.3 m/s for observation gaps of 20, 60 and 100 ms.
- Compensate each delay once. The original planner can already predict to the current time plus a set delay, while the game code adds observation age first and calls a different overload. Doing both counts the same delay twice.
- Do not copy game settings blindly. The game's 0.6 m position gate is not comparable to the original 0.30 match score, which mixes angle and distance, and its 5 mm and 1 degree noise values assume ideal corners.
- Many research ideas stay off by default because none passed every acceptance check, including IMM, Mahalanobis association, Huber weighting and adaptive process noise. One radius variant helped five weak cases but cut diagonal self-motion hits from 423 to 387 per 600.
- The hit reference is a 0 to 1 score built from aim offset, target translation and target rotation during flight. It is not a calibrated probability: on the 5 m shuttle it averaged 52.38% while real hits were 42.9%.
- Client display plan: send the score as a small versioned message in the custom byte block (300 bytes at most), separate it from video before the H.264 decoder, and blank it after 200 ms or on lost lock. The score and the video each need a source frame ID.
- The old build will not run as is on the Ubuntu PC with an RTX 4060, because the camera libraries and TensorRT paths are tied to aarch64. The full entry program on Ubuntu with CUDA is still unverified.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Status summary, file locations and versions |
| 1-2 | Original program compared with the game version |
| 2-3 | Hit-rate tests, physics comparison and rejected ideas |
| 3-5 | Migration steps M0 to M7, including the frame-slot patch |
| 5 | Ubuntu and RTX 4060 limits; score versus probability |
| 5-6 | Hit reference formula and display rules |
| 6-7 | Client message design, frame identity, clocks and bandwidth |
| 7-8 | Where the raw test data is stored |
| 8 | Acceptance gates and next-step order |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
