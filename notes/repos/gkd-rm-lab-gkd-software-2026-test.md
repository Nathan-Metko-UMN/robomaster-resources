# GKD-Software-2026-Test: C++ digit recognition recruiting test (GKD, UCAS, 2026)

<!-- source: https://github.com/GKD-RM-Lab/GKD-Software-2026-Test -->
<!-- section: team-admin/recruiting -->
<!-- about: GKD's 2026 software recruiting test: six briefs for building a handwritten digit inference framework in C++, with a demo video and no linked solution. -->

Final assessment for software recruits of team GKD (University of Chinese Academy of Sciences), season 2026. Candidates build a handwritten digit inference framework in C++ in six parts. The repository holds a Markdown brief for each part, a demo video and three folders the README does not describe. The README links no solution code.

[Repository](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test) · GKD (University of Chinese Academy of Sciences) · 2026 · license: not stated · last change 2025-05-09

## What you need

- C++ (compiler and language version not stated)
- OpenCV, for the drawing front end in part 6 (version not stated)
- A GitHub account, since submissions are accepted only as GitHub repositories

## Build and run

1. Watch `show.mp4` to see the finished program. The README says parts 1, 2 and 6 alone are enough to reach that result.
2. Read the Markdown brief for each part in `parts/`.
3. Do part 1 first: a matrix class, a model class and some small extras.
4. Do the other five in any order: 2 reads matrix parameters from binary files, 3 adds templates and polymorphism, 4 multithreads matrix multiplication, 5 adds sockets, 6 is an OpenCV window for drawing digits.
5. Commit as you go, at least once per part, in a new GitHub repository, then send the link to the organizer.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/blob/main/readme.md) | Overview of the six parts, submission rules and AI policy, in Chinese |
| [`parts/`](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/tree/main/parts) | One Markdown brief per part with the detailed requirements |
| [`show.mp4`](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/blob/main/show.mp4) | Video of the finished project |
| [`mnist-fc/`](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/tree/main/mnist-fc) | Not described in the README; the name suggests a fully connected MNIST model |
| [`mnist-fc-plus/`](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/tree/main/mnist-fc-plus) | Not described in the README; the name suggests a variant of the model in `mnist-fc/` |
| [`nums/`](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/tree/main/nums) | Not described in the README; the name suggests digit samples |

## Good to know

- The main use for another team is as a template for a recruiting or training exercise. The README mentions no auto-aim, control or other robot code.
- The author's own solution to all six parts is about 350 lines in total. The README does not link to it.
- No deep learning background is required; the README says each step explains what to implement.
- Parts 2 to 5 each roughly match one earlier GKD training exercise. Those exercises are not linked in the README.
- Grading rules: time taken does not count, and work left incomplete at the deadline is still scored. A single commit holding all the code is treated as fully AI-generated.
- AI may assist, but pasting generated code is banned, and extensive signs of it lead to disqualification.
- The README gives no build system, compiler, operating system or OpenCV version, and does not explain the model file format. Check the briefs in `parts/`, which were not read for this note.
- No license is stated, so ask the team before reusing the briefs or data. The repository was created 2025-05-04 and last changed 2025-05-09.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
