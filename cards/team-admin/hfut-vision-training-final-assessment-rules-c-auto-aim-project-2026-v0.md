# HFUT vision training: final assessment rules, C++ auto-aim project (2026, v0.2)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: team-admin/training -->
<!-- about: Final project rules and a 100-point scoring sheet for vision trainees who build a C++ and OpenCV armor plate and number detector. -->

Rules and scoring sheet for the final project that vision group trainees must pass, from a training repository labelled hfut_rm (likely Hefei University of Technology). Each trainee builds an OpenCV armor plate and number detector in C++. Version 0.2, file dated January 2026.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/%E7%AE%97%E6%B3%95%E7%BB%842026%E7%BB%88%E6%9C%9F%E8%80%83%E6%A0%B8.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 14 pages · HFUT (likely Hefei University of Technology) · 2026

## Key points

- Task: find light bars, pair them into armor plates, read the center number (1, 2, 3, 4 or 7) and draw all of it on the video. The program must let the user set the enemy color by parameter or config; automatic color detection is not required.
- Acceptance uses three videos: a basic clip, a calmer in-match recording from the blue side, and a more chaotic one from the red side. High accuracy is not demanded, but the full pipeline must run without unhandled crashes.
- Score is 100 points: 60 for vision (light bars 20, pairing and plate geometry 20, number reading 15, display and stability 5) and 40 for engineering (class design 15, CMake and structure 10, README and comments 10, Git 5).
- Full marks need geometric filtering by aspect ratio, angle and area, pairing checks on angle difference, height difference and distance ratio, a number crop that adapts to the plate, and a CNN, SVM or other clear recognition method.
- Up to 10 bonus points: PnP distance and pose +4, feature matching for stability +2, tracking and prediction with a Kalman or alpha-beta filter +2, telling large from small armor plates +2.
- Engineering minimums: at least two real classes with a relationship between them, separate src and include folders, a CMake build, a README with build and run steps, and at least 5 meaningful single-purpose commits in a public repository.
- Open-source references, third-party libraries and ChatGPT are allowed, but trainees must write the main functions themselves and defend the code orally. Failing to explain it can bring a score of 0.
- Deep learning models such as YOLO are welcome only on top of a working OpenCV version. A project without the OpenCV part scores 0.
- The project counts for 40 to 60% of the total training grade. Other teams could reuse the scoring sheet for their own vision recruiting.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Purpose, grade weight, what to submit |
| 3-4 | Required functions and test videos |
| 4-5 | C++ class requirements with examples |
| 5-7 | CMake and folder structure |
| 7-8 | README, comments and Git commit rules |
| 9-10 | Vision scoring sheet (60 points) |
| 10-12 | Engineering scoring sheet (40 points) |
| 12 | Bonus items and score summary |
| 12-13 | Rules on outside code, AI tools and the oral defense |
| 14 | Armor plate parameter figure |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
