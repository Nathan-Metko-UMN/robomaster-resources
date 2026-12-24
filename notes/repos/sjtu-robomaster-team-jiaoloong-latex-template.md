# Jiao Loong LaTeX Template: technical report template, SJTU, 2023 season

<!-- source: https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template -->
<!-- section: rules/tech-review -->
<!-- about: LaTeX template by SJTU Jiao Loong for RoboMaster project, technical and lessons-learned reports, adapted from SJTUThesis, with 2023 sentry report settings as the sample. -->

LaTeX template from the Jiao Loong team at Shanghai Jiao Tong University for project, technical and lessons-learned reports. It is adapted from the university thesis template SJTUThesis. The sample settings are for the team's 2023 sentry report.

[Repository](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template) · TeX · Jiaoloong (Shanghai Jiao Tong University) · 2023 · license: Apache-2.0 · last change 2023-08-24

## What you need

- Latest TeX Live distribution
- XeTeX or LuaTeX engine (the documented builds use XeLaTeX)
- latexmk
- UTF-8 source files
- Optional editor: VSCode with LaTeX Workshop, or TeXstudio
- make on Linux or macOS; `Compile.bat` on Windows

## Build and run

1. Install the latest TeX Live, then clone or download this repository: `git clone https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template.git`
2. In `main.tex`, set the report type in `\documentclass[type=technical]{sjtuthesis}`: `project`, `technical` or `lessons`. For English as the main language, add `lang=en`.
3. In `setup.tex`, set title, keywords, robot group, leader, project manager, and the mechanical, embedded control and vision member lists. Each has a `zh /` and an `en /` entry.
4. Linux or macOS: run `make all` to build `main.pdf`. `make clean` removes intermediate files, `make cleanall` also removes the PDF, `make wordcount` counts words.
5. Windows: double-click `Compile.bat` or run `.\Compile.bat thesis`. The options `clean`, `cleanall` and `wordcount` also exist.
6. VSCode: install LaTeX Workshop and build with `Recipe: latexmk (xelatex)`. Set `latex-workshop.latex.recipe.default` to `lastUsed` to keep using that recipe.
7. TeXstudio: set the Latexmk command to `latexmk -silent -synctex=1 -xelatex %` and the default compiler to `txs:///latexmk`.
8. Overleaf: upload the repository zip and change the compiler from pdfLaTeX to XeLaTeX.

## Where things are

| Path | What is there |
|---|---|
| [`main.tex`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/blob/master/main.tex) | Main document; report type, font size, language and page layout options |
| [`setup.tex`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/blob/master/setup.tex) | Title, keywords, robot group and member lists |
| [`contents/`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/tree/master/contents) | By its name, the report text; not described in the README |
| [`figures/`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/tree/master/figures) | By its name, images for the report |
| [`bibdata/`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/tree/master/bibdata) | By its name, bibliography data |
| `texmf/tex/latex/sjtutex` | Template code: `sjtuthesis.cls` and the `sjtu-lang-thesis-*.def` files that define the cover |
| [`Makefile`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/blob/master/Makefile) | Build commands for Linux and macOS |
| [`Compile.bat`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/blob/master/Compile.bat) | Build script for Windows |
| [`.latexmkrc`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/blob/master/.latexmkrc) | latexmk configuration |
| [`demo/`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/tree/master/demo) | Not described in the README |
| [`scans/`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/tree/master/scans) | Not described in the README |
| [`LICENSE`](https://github.com/SJTU-RoboMaster-Team/JiaoLoong-Latex-Template/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- This is a document template. The README and file list show no robot code or CAD, and the README does not say whether the sample contains a full sentry report.
- The clone command in the README points to the original SJTUThesis repository, not this one. Use this repository's own URL to get the Jiao Loong version.
- The README gives the lessons-learned type as both `lessons` (option list) and `lesson` (text below it). Try `lessons` first, and check the class file if it fails.
- Another team must replace the cover logos. The README says they are set in `sjtu-lang-thesis-ch.def`: a university badge 3 cm wide and a Jiao Loong badge 5 cm wide.
- The names on the cover come from the `info` block of the same `.def` file: group, leader, manager, mechanical, embedded control and vision members. Edit that block to change the cover text.
- The main language defaults to Chinese. `lang=en` is an option, but the README does not show an English cover or sample output.
- Other options in `main.tex`: body font size, one- or two-sided margins, chapter start page, ISO or TeX math style, and an anonymous review mode.
- The README warns users new to LaTeX not to run the compiler directly. Use the supplied scripts or the documented editor settings.
- The repository was created and last changed on 2023-08-24. The README refers to a manual named `sjtuthesis.pdf`, which is not in the top-level file list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
