# Tutorial4New: four-volume vision group training textbook, Chang Kong Yu Feng (NUAA)

<!-- source: https://github.com/nuaa-rm/Tutorial4New -->
<!-- section: learning/vision-courses -->
<!-- about: Chinese LaTeX textbook in four volumes that trains new vision group members, from Linux and C++ to ROS2, auto-aim, radar station and navigation, with runnable examples. -->

LaTeX source of a Chinese course for new vision group members, by the Chang Kong Yu Feng team at Nanjing University of Aeronautics and Astronautics. It runs from Linux and C++ setup to auto-aim, radar station and navigation. It has 24 chapters in four volumes, with examples, exercises and answers. Some hardware checks are still open. It is not robot code.

[Repository](https://github.com/nuaa-rm/Tutorial4New) · TeX · Changkong Yufeng (Nanjing University of Aeronautics and Astronautics) · license: not stated · last change 2026-11-10

## What you need

- To build PDFs: XeLaTeX with a full TeX Live (MacTeX on macOS), including `ctex`, TikZ, tcolorbox, listings
- Python 3 for the export script
- Optional: `latexmk`
- For ROS2 examples: Ubuntu 22.04 with ROS2 Humble (a Distrobox container also works)
- For the IDE chapter: CLion or VS Code
- Other examples have their own dependencies, listed in each example README
- For the open SDR hardware check: a Pluto radio

## Build and run

1. Clone the whole repository. Keep `templates/`, `fonts/` and `assets/`, and preserve symbolic links: volumes 2 and 3 link `elegantbook.cls` to the shared template.
2. Build all four volumes from the root: `python3 scripts/export_volumes.py`. PDFs and copied `examples/` go to a new export folder (Chinese name) in the root, one subfolder per volume.
3. To rebuild over old output, add `--overwrite`. This replaces the exported `examples/`, so save your exercise edits elsewhere first.
4. To choose another output folder, add `--output <folder>`. It must not overlap the source folders.
5. To build one volume, enter its folder and run `xelatex -interaction=nonstopmode -halt-on-error main.tex` at least twice. The result is `main.pdf`.
6. Alternative for one volume: `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`.
7. To run an example, read its README for dependencies, commands and expected results, then copy it to your own practice folder.
8. For ROS2 communication tests on a single machine, set `ROS_LOCALHOST_ONLY=1`.

## Where things are

| Path | What is there |
|---|---|
| Folder starting with 00- | Volume 0, 2 chapters: local IDE setup and debugging, working with AI coding tools |
| Folder starting with 01- | Volume 1, 4 chapters: Linux, modern C++, CMake, deployment to the robot over SSH; appendices on backup and desktop styling |
| Folder starting with 02- | Volume 2, 11 chapters: ROS2, communication, SDR, OpenCV, deep learning, CUDA, cameras, filters, bundle adjustment, MPC, navigation |
| Folder starting with 03- | Volume 3, 7 chapters: vision group duties, auto-aim, navigation, radar station, cameras in matches, engineering practice, resource index |
| examples/ in each volume | Small runnable projects, such as `build-pipeline-demo`, `image-lab-demo`, `lenet-training-demo`, `navigation-lab-demo` |
| chapters/ in volume 2 | Chapter text, such as `A_ros2.tex`, `F_filter.tex` (low-pass, Kalman, EKF, UKF), `H_mpc.tex`, `K_sdr.tex` |
| answers.tex in each volume | Reference answers to the exercises |
| `scripts/export_volumes.py` | Builds all four PDFs and copies the examples |
| `docs/revision/` | Revision history, review results and run evidence; start with `whole-book-audit.md` |
| [`templates/`](https://github.com/nuaa-rm/Tutorial4New/tree/main/templates) | Shared LaTeX class, preamble and cover |
| `.agents/skills/textbook-chapter/SKILL.md` | Rules for writing and reviewing a chapter |

## Good to know

- The README and textbook are in Chinese, and no English version is mentioned. The PDFs are not in the repository, so you must build them before reading or translating.
- No license is stated. Ask the team before you republish or translate the text or reuse the code.
- Reading order: volume 0, then volume 1, then the volume 2 chapters for your track, with volume 3 for the full match system. The tracks are auto-aim, radar station and navigation.
- Volume 2 routes. Auto-aim: ROS2, OpenCV, deep learning, cameras, filters, bundle adjustment, MPC. Radar station: ROS2, communication, SDR, OpenCV, deep learning, cameras. Navigation: ROS2, then navigation and SLAM. Other chapters are read as needed.
- Review status on 2026-09-29: 407 of 420 checks passed, 11 open, 2 not applicable. It covered 21 chapters in three volumes, before the later split into four. It records 234 in-class exercises and 187 end-of-chapter problems.
- Many open checks need hardware: dual-boot installation, a second physical ROS2 host, a real board over USB or serial, Pluto radio reception, and camera calibration and synchronization.
- Navigation is not yet verified with a real field map, robot and lidar. The radar station chapter still lacks high-mounted camera, field calibration and radio data tests.
- Examples use teaching data, software loopback and offline replay. Test on your own devices before relying on them for a robot.
- Some Ubuntu installation pictures are photos of a screen. Replacing them with real screenshots is the first item on the team's to-do list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
