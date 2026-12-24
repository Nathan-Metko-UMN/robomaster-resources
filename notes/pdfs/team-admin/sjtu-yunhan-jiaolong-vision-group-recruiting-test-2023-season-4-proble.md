# SJTU Yunhan Jiaolong vision group recruiting test, 2023 season (4 problems)

<!-- source: https://github.com/alfayoung/RMCV -->
<!-- section: team-admin/recruiting -->
<!-- about: Four-problem programming test used by the SJTU team to recruit vision members for 2023, covering algorithms, object-oriented design, threads and OpenCV. -->

Written test the Shanghai Jiao Tong University team used to recruit vision group members for the 2023 season. Four programming problems cover algorithms, object-oriented design, multithreading and OpenCV armor plate detection. No answers are included.

[Chinese PDF](https://raw.githubusercontent.com/alfayoung/RMCV/main/RM%E7%AC%94%E8%AF%95/problems.pdf) · [Repo](https://github.com/alfayoung/RMCV) · 8 pages · Yunhan Jiaolong, Shanghai Jiao Tong University · 2023

## Key points

- Answers may be in C++ (C++17 default) or Python (3.9 default). Eigen and OpenCV are free to use; any other library needs a note and an environment setup file.
- Grading rewards partial work: there is no standard answer, and a written approach or unfinished code still earns some credit. Problems A, B and D each have three difficulty tiers.
- Problem A (algorithm): a robot on an n by m grid with k obstacles starts at (1,1) facing right. It can only go straight or turn right, at most once per cell. Decide if it can visit every free cell exactly once. Limits: 2 s, 256 MB.
- Problem A scales from sizes up to 10, to 100,000, to a top tier where the grid sides reach 1e9 with up to 1e5 obstacles, so simulating cell by cell fails at the top. (The top-tier limits are garbled in the extracted text; check the PDF.)
- Problem B (object-oriented design): build a text-mode layout tool with nested boxes in three border styles. Tier 1 needs create; tier 2 adds delete, move and change type; tier 3 adds undo and redo. Invalid commands must be handled sensibly.
- Problem B is tested by hand and scored on completeness, running speed and how easily the code can be extended. Visual polish of the output matters little.
- Problem C (multithreading): fill in a publisher-subscriber queue between a neural network armor plate detector and a motion predictor. Each thread sleeps or wakes depending on whether the queue holds a result. C++ and Python skeletons are supplied.
- Problem D (OpenCV): tier 1 boxes the center armor plate in a very low exposure photo; tier 2 boxes every visible plate, at most two per frame, in a video; tier 3 computes the angular speed of the spinning robot from that 60 fps video.
- Problems C and D link to beginner tutorials, so applicants with no threading or OpenCV background can still try them. A team could reuse this idea in its own test.
- The PDF alone is not enough for C and D: they rely on separate folders with c.cpp, c.py, d.jpg, d.mp4, a reference photo and an OpenCV install guide.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Test rules, allowed languages and libraries |
| 1-2 | Problem A: grid path algorithm, samples and limits |
| 2-6 | Problem B: nested box layout tool, commands and scoring |
| 6-7 | Problem C: publisher-subscriber threads for auto-aim |
| 7-8 | Problem D: armor plate detection and spin speed with OpenCV |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
