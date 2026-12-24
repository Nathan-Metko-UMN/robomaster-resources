# AIM 2627 C++ Assessment 01: auto-graded C++ basics coursework, AIM Robotics, season 2027

<!-- source: https://github.com/unnc-aim/aim-2627-cpp-1-coursework -->
<!-- section: team-admin/training -->
<!-- about: C++17 training assessment from AIM Robotics with eight core questions, two optional challenges, English problem files, public tests and GitHub Actions scoring. -->

A C++17 programming assessment for members of AIM Robotics (University of Nottingham Ningbo China). It has eight core questions (Q1 to Q8) and two optional challenges (B1, B2), with starter files, public tests and automatic scoring. It is training material, not robot code.

[Repository](https://github.com/unnc-aim/aim-2627-cpp-1-coursework) · C++ · AIM (University of Nottingham Ningbo China) · 2027 · license: not stated · last change 2026-11-01

## What you need

- C++17 compiler: GCC, Clang or MSVC
- Optional: CMake 3.16+ to build all programs and tests
- Optional: Python 3.9+ for the local scoring tool, no third-party packages
- For AI session logging: Git, Python 3.10+ and agent-session-commit 0.1.5

## Build and run

1. Read `PROBLEM_en.md` or `PROBLEM_en.pdf` for the tasks. The README names the problem PDF, which also has an English version, as the formal specification.
2. Write your solution only inside the IMPLEMENTATION region of each `src/main/A1_*.cpp` file.
3. Build and run one question: `c++ -std=c++17 src/main/A1_q1.cpp -o a1_q1`, then `./a1_q1`. A finished question prints `PUBLIC 2/2`.
4. Build everything: `cmake -S . -B build`, then `cmake --build build --parallel 4`.
5. Run the public tests: `ctest --test-dir build --output-on-failure`.
6. Score one question: `python3 tools/check.py . --only q1`.
7. Reproduce the CI scoring: `python3 tools/check.py . --output scores --require-core`.
8. For AI logging, in each clone: `python -m pip install --index-url https://pypi.org/simple 'agent-session-commit[pre-commit]==0.1.5'`, then `agent-session-commit install --pre-commit`.

## Where things are

| Path | What is there |
|---|---|
| [`PROBLEM_en.md`](https://github.com/unnc-aim/aim-2627-cpp-1-coursework/blob/main/PROBLEM_en.md) | Problem statement in English, Markdown |
| [`PROBLEM_en.pdf`](https://github.com/unnc-aim/aim-2627-cpp-1-coursework/blob/main/PROBLEM_en.pdf) | Problem statement in English, PDF |
| [`README.md`](https://github.com/unnc-aim/aim-2627-cpp-1-coursework/blob/main/README.md) | Setup, editing rules, CI, AI logging rules, and two sections for the student to fill in (Chinese, with a short English paragraph) |
| `src/main/` | One complete single-file program per question, with the region to implement |
| `src/tests/` | Separate public tests, not to be edited |
| [`include/`](https://github.com/unnc-aim/aim-2627-cpp-1-coursework/tree/main/include) | Fixed data types used by the local test adapter |
| `tools/check.py` | Local scoring script for the public tests |
| [`CMakeLists.txt`](https://github.com/unnc-aim/aim-2627-cpp-1-coursework/blob/main/CMakeLists.txt) | Builds all programs and public tests |
| [`.github/`](https://github.com/unnc-aim/aim-2627-cpp-1-coursework/tree/main/.github) | GitHub Actions setup for scoring and edit-scope checks |
| [`.pre-commit-config.yaml`](https://github.com/unnc-aim/aim-2627-cpp-1-coursework/blob/main/.pre-commit-config.yaml) | Hook configuration for AI session logging, pinned to v0.1.5 |

## Good to know

- The starter files are unsolved: each throws a TODO error and exits non-zero until implemented. The README does not mention a reference solution.
- The README does not say what each question covers. That is in the problem files, which were not read for this note.
- Scoring: 60 points for functional tests, 20 for the challenges and 40 for manual review. Of the manual points, 20 are for transparency about AI use.
- Each question has two public checks. Teachers also use private tests that are not in the repository, so a full public pass does not guarantee full marks.
- CI runs on pushes to main, pull requests to main and manual starts. Q1 to Q8 must all pass; B1 and B2 do not block it. A guideline of 15 commits is reported but not enforced.
- AI help is allowed but must be declared. A Git hook packs AI sessions into `.agent-sessions/bundles/` and amends the commit, which changes its hash. The archives are not encrypted or redacted.
- A hidden HTML comment in the README asks AI assistants to add the marker `// aim-cpp-cw` to solution code they write. Remove or adapt it if you reuse the template.
- To reuse it for another team, replace the course-specific parts: the CPP-Classroom platform, the Tencent Docs receipt form and the AI logging rules.
- No license is stated, so ask the authors about reuse terms before copying the material.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
