# RoboMaster 2026 research report: robots, rules, open source and teams (Scramble, Japan)

<!-- source: https://github.com/Nico-Tech-Shenzhen/robomaster-report -->
<!-- section: events/history -->
<!-- about: Japanese-language report by Scramble on RoboMaster 2026: robot technology, rule changes, open source, team operations, careers and DJI's role; review version, web and PDF. -->

A nine-chapter report in Japanese on the RoboMaster 2026 season, by the Japanese association Scramble. It covers robot technology, rule changes, open source, team operations, hiring, DJI's role and other Chinese contests. The current edition is a review version, not final. The README lists no robot code or CAD.

[Repository](https://github.com/Nico-Tech-Shenzhen/robomaster-report) · HTML · 2026 · license: not stated · last change 2026-08-31

## What you need

- Japanese reading ability or a translation tool
- Web browser or PDF reader
- Python, only to run the validation and PDF scripts (version not stated)
- MkDocs, only to build the website (version not stated)

## Build and run

1. To read online, open https://nico-tech-shenzhen.github.io/robomaster-report/ and use browser translation if needed.
2. To read offline, open `output/pdf/robomaster-report.pdf`.
3. To check an edited copy, run `python scripts/validate_terminology.py` and `python scripts/validate_source_ids.py`.
4. To rebuild the PDF, run `python scripts/build_pdf.py`.
5. To build the website, run `mkdocs build --strict`. The README says to run the other available checks and the PDF build if MkDocs is not available.
6. Before submitting a change, run `git diff --check`.

## Where things are

| Path | What is there |
|---|---|
| `output/pdf/robomaster-report.pdf` | Generated PDF of the full report |
| [`docs/`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/tree/main/docs) | Report text, the source for the website |
| [`research/`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/tree/main/research) | Research material and evidence maps |
| `research/china-2026/` | 2026 research corpus, mainly from Chinese-language sources |
| [`references.md`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/blob/main/references.md) | Reference list, judging by the file name |
| [`dic.md`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/blob/main/dic.md) | Dictionary that keeps terminology consistent |
| [`REPORT_PLAN.md`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/blob/main/REPORT_PLAN.md) | Chapter structure and where evidence is placed |
| [`RULES.md`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/blob/main/RULES.md) | Writing and editing rules for the report |
| [`scripts/`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/tree/main/scripts) | PDF generation and validation scripts |
| [`mkdocs.yml`](https://github.com/Nico-Tech-Shenzhen/robomaster-report/blob/main/mkdocs.yml) | MkDocs website configuration |

## Good to know

- Chapters 1 to 5: scale and overview of the contest; 2026 robots and technology; rule changes and their effect on development; open source and technology transfer; team operations with university teaching and research.
- Chapters 6 to 9: talent, startups and the robot industry; the competition platform DJI provides; how RoboMaster became institutionalized; comparison with other Chinese university contests such as ROBOCON and ROBOTAC.
- For engineers, chapter 2 is the likely starting point. Listed topics include mechanisms, control, perception, localization, autonomous navigation, operator controls and simulation used on 2026 robots.
- Stated sources are official RoboMaster material, university and team documents, the BBS forum, GitHub, Gitee and technical videos. The authors say they check a source for each claim.
- This is a review version for checking inside Scramble. Corrections arrive through GitHub Issues and pull requests, and the final edition will name the contributors, so facts may still change.
- No license is stated. Ask the authors before republishing or distributing a translation.
- The README does not mention an English edition. It also gives no Python or MkDocs versions and no dependency list.
- This note is based on the README and top-level file list only. The chapters were not read, so the report's findings and accuracy are not assessed here.
- The repository was created 2026-08-09 and last changed 2026-08-31.

## Known problems and fixes

- **How do LQR, LESO and MPC split the work in Shandong University of Technology's wheel-legged robot?** A reviewer's reading: LQR+LESO controls pitch, leg angle and forward position/speed through wheel torque and virtual leg torque, while MPC computes left and right leg support forces for body height and roll. The author revised section 2.3 after this comment. ([issue 1](https://github.com/Nico-Tech-Shenzhen/robomaster-report/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
