# Localization and Navigation Handbook (Chinese textbook, RoboMaster team C-ONE)

<!-- source: https://github.com/TuxMonkey2004/localization-navigation-handbook -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Chinese textbook of about 237 pages from team C-ONE on odometry, SLAM, FAST-LIO2, Nav2, 3D navigation, calibration and tuning, with LaTeX source and a Chinese-English glossary. -->

A Chinese textbook on localization, mapping and navigation, written for new algorithm members of RoboMaster team C-ONE. It ships as a finished PDF of about 237 pages (30 chapters, 2 appendices) with full LaTeX source. It is a document, not robot software.

[Repository](https://github.com/TuxMonkey2004/localization-navigation-handbook) · TeX · C ONE (Dalian Minzu University) · license: CC BY-NC-SA 4.0 (template class file: LPPL 1.3c) · last change 2026-11-07

## What you need

- To read: a PDF viewer and Chinese reading ability or a translation tool
- To rebuild: a LaTeX installation with XeLaTeX and Biber
- ElegantBook 4.7 class (`elegantbook.cls`, included)
- Chinese system fonts, loaded through the ctex package
- Python, only to regenerate the cover and logo

## Build and run

1. To read it, open the PDF in the repository root (it has a Chinese file name). No build is needed.
2. To rebuild, stay in the project root, because all `\input` paths are relative to it.
3. Run `xelatex main.tex`, then `biber main`, then `xelatex main.tex` twice.
4. Or build in one command: `latexmk -xelatex main.tex`.
5. To check one chapter: `xelatex -output-directory=build/ch02 tests/test-ch02.tex`. The `build/` folder is not in the repository listing, so create `build/ch02` first.
6. To change the cover, edit the title and colors in `tools/make_cover.py`, then run `python tools/make_cover.py`.

## Where things are

| Path | What is there |
|---|---|
| `chapters/appB_glossary.tex` | Chinese-English glossary; a useful first stop for a non-Chinese reader |
| `chapters/ch29_rm.tex` | Practical advice for RoboMaster scenarios |
| `chapters/ch01_overview.tex` | Overview of localization, mapping and navigation; ch30 gives a learning path and resource list |
| `chapters/ch05_wheel.tex` | Wheel odometry; ch04 to ch08 cover odometry, including IMU, lidar and visual |
| `chapters/ch10_global_loc.tex` | Global localization and relocalization; ch09 covers multi-sensor fusion |
| `chapters/ch15_cartographer.tex` | 2D lidar SLAM with Cartographer; ch11 to ch14 cover SLAM front end, back end and maps |
| `chapters/ch17_advanced_lio.tex` | FAST-LIO2 and Point-LIO in depth; ch16 covers the path from LOAM to LIO |
| `chapters/ch21_3d_nav.tex` | 3D navigation and the CMU autonomous exploration stack |
| `chapters/ch22_nav2_practice.tex` | Full 2D mapping and navigation workflow; ch18 introduces Nav2, ch19 global planning, ch20 local planning and control |
| `chapters/ch23_zlocalization.tex` | Z-Localization in depth |
| `chapters/ch27_tuning.tex` | Parameter tuning and troubleshooting; ch25 covers ROS 2 practice, ch26 calibration and time synchronization |
| [`main.tex`](https://github.com/TuxMonkey2004/localization-navigation-handbook/blob/main/main.tex) | Main LaTeX file: chapter order, theme colors, cover and bibliography |

## Good to know

- The text is in Chinese. Comments inside code listings are in English, and the glossary in appendix B pairs Chinese and English terms.
- This note is based on the README and file list only. The chapters were not read, so their accuracy and depth are unchecked.
- The top-level listing shows no ROS packages, robot configuration files or launch files. Use it for study and get the actual software from the projects it discusses.
- The README does not say which ROS 2 distribution, lidar, computer or robot the examples assume.
- The README says all illustrations are embedded TikZ/pgfplots, so figure labels can be edited for a translation. The cover and logo are PNG files in `figures/`.
- The book is licensed CC BY-NC-SA 4.0: adaptation is allowed with attribution, for non-commercial use, under the same license. The `elegantbook.cls` template is under LPPL 1.3c.
- The repository was created and last changed on the same day, 2026-11-07, so it shows no record of later corrections.
- `outlines/` holds old writing outlines that the README says can be deleted. `STYLE.md` sets the writing rules, symbol table and LaTeX conventions.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
