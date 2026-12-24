# AlgMaterials: offline HTML programming and vision courses, TUP algorithm group

<!-- source: https://github.com/tup-robomaster/AlgMaterials -->
<!-- section: learning/vision-courses -->
<!-- about: Eight offline HTML beginner courses in Chinese from team TUP, covering C++, Python, OpenCV, ROS 2, machine learning and deep learning, with exercises and sample code. -->

Eight beginner courses from the algorithm group of team TUP (Shenyang Aerospace University): basic C++, advanced C++, other basics, OpenCV, Python, ROS 2, machine learning and deep learning. It is self-study teaching material, starting from no coding experience, not robot code.

[Repository](https://github.com/tup-robomaster/AlgMaterials) · HTML · TUP (Shenyang Aerospace University) · license: MIT · last change 2026-11-20

## What you need

- A web browser to read the lessons; no install or network connection needed
- g++ to compile the C++ sample code
- bash to run the `verify.sh` scripts in the two C++ courses

## Build and run

1. Download or clone the repository and keep the folder structure intact, because the pages share styles and scripts in `assets/`.
2. Open `TUP.html` in a browser and pick a course. The left sidebar tracks your position; the rightmost button in the top bar switches between light, dark and system colors.
3. Type in and run the code from each lesson. Example from the C++ basics course: `g++ -Wall 0.1-hello.cpp -o hello`, then `./hello`.
4. Do each exercise before expanding its answer, then compare your output with the expected output, which should match character for character.
5. To compile all C++ samples at once, go to the sample code folder (Chinese name) inside `lessons/cpp_Basics` or `lessons/cpp_advanced` and run `bash verify.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`TUP.html`](https://github.com/tup-robomaster/AlgMaterials/blob/main/TUP.html) | Main entry page with one box per course |
| `lessons/cpp_Basics` | Course 1: C++ basics |
| `lessons/cpp_advanced` | Course 2: advanced C++ |
| `lessons/other_basics` | Course 3: other basics, 45 lessons in parts 0 to 7 |
| `lessons/opencv` | Course 4: OpenCV, 58 lessons in parts 0 to 10 |
| `lessons/python` | Course 5: Python, 51 lessons in parts 0 to 9 |
| `lessons/ros2` | Course 6: ROS 2, 51 lessons in parts 0 to 10 |
| `lessons/machine_learning` | Course 7: machine learning, 51 lessons in parts 0 to 9 |
| `lessons/deep_learning` | Course 8: deep learning, 62 lessons in parts 0 to 11 |
| [`reference/`](https://github.com/tup-robomaster/AlgMaterials/tree/main/reference) | Lookup appendices for basic C++, advanced C++, OpenCV and machine learning, plus a README |
| [`assets/`](https://github.com/tup-robomaster/AlgMaterials/tree/main/assets) | Shared page styles and scripts, plus a README |
| [`AGENTS.md`](https://github.com/tup-robomaster/AlgMaterials/blob/main/AGENTS.md) | Instructions for AI assistants; the README calls CLAUDE.md the same entry point |

## Good to know

- The README is in Chinese and mentions no English version, so expect to need browser translation for the lessons.
- The README says the courses were made by people working with AI, and warns that some explanations and usage notes may fall short or be hard for beginners. Check important points against official documentation.
- The courses are introductory by design. The authors leave depth to exercises and later material, and say the exercises alone are not enough practice.
- The README gives no versions for the C++ standard, Python, OpenCV, ROS 2 or any deep learning framework, and no setup steps for running those samples.
- The README does not mention RoboMaster tasks such as auto-aim, the power rune or the radar station. Individual lesson topics are not listed, so check the course pages.
- Each course has a sample code folder with example and exercise sources. The README describes the compile-all script only for the two C++ courses.
- The README lists only four appendices. It names none for the other basics, Python, ROS 2 and deep learning courses, and gives no lesson counts for the two C++ courses.
- MIT license. The repository was created on 2026-10-14 and last changed on 2026-11-20.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
