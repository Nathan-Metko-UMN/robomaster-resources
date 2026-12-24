# HUST LangYa 2024 hero robot auto-aim

<!-- source: https://github.com/HUSTLYRM/HUST_HeroAim_2024 -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of HUSTLYRM/HUST_HeroAim_2024. -->

C++ auto-aim for 42 mm heroes: outpost, robots and green-light lob shots (lob aid never used in a match). OpenVINO on a NUC11, drag ballistics and calibration explained. Outpost hits: 91% in matches, 81.5% at 7 m. 2024 open-source merit prize.

[Repository](https://github.com/HUSTLYRM/HUST_HeroAim_2024) · C++ · LANGYA (Huazhong University of Science and Technology) · 2024 · license: MIT · last change 2025-10-25 · **[Code tour](../code-tours/hustlyrm-hust-heroaim-2024.md)**

## Known problems and fixes

- **Which OpenVINO version does the hero auto-aim need?** 2023.0 or newer; the project itself uses OpenVINO 2024. The version is set in src/armor_detector/CMakeLists.txt: find_package(OpenVINO 2024 REQUIRED). Change that line if you have another version. ([issue 2](https://github.com/HUSTLYRM/HUST_HeroAim_2024/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
