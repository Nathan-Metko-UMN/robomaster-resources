# RMCV_Tutorial: RoboMaster computer vision textbook, Aurora (Jiangsu University), 2026

<!-- source: https://github.com/Aurora-UJS/RMCV_Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Chinese-language computer vision textbook for new RoboMaster vision members by Aurora (Jiangsu University), in six parts, with online reader, PDF and Typst source. -->

A free textbook for new vision group members by team Aurora of Jiangsu University. Its six parts run from development basics and math theory to RoboMaster applications and open-source project analysis. It is a book, not robot software, and was still being updated in August 2026.

[Repository](https://github.com/Aurora-UJS/RMCV_Tutorial) · Typst · AURORA (Jiangsu University) · 2026 · license: GPL-3.0 · last change 2026-08-31

## What you need

- To read: a web browser or PDF viewer
- To build: Typst 0.15.x
- Fira Mono font (included in fonts/)
- LXGW WenKai font (apt package fonts-lxgw-wenkai)
- Noto CJK fonts (apt packages fonts-noto-cjk and fonts-noto-cjk-extra)

## Build and run

1. To read online, open https://aurora-ujs.github.io/RMCV_Tutorial/ (PDF viewer with a clickable table of contents).
2. To download the PDF, use https://aurora-ujs.github.io/RMCV_Tutorial/main.pdf
3. To build it yourself, install Typst 0.15.x with `cargo install typst-cli` or from the Typst GitHub releases page.
4. Install the Chinese fonts: `sudo apt install fonts-lxgw-wenkai fonts-noto-cjk fonts-noto-cjk-extra`
5. From the repository root, run `typst compile --font-path fonts main.typ`

## Where things are

| Path | What is there |
|---|---|
| [`main.pdf`](https://github.com/Aurora-UJS/RMCV_Tutorial/blob/main/main.pdf) | PDF copy of the book stored in the repository |
| [`main.typ`](https://github.com/Aurora-UJS/RMCV_Tutorial/blob/main/main.typ) | Entry point of the book: part titles and includes for each part |
| [`chapters/`](https://github.com/Aurora-UJS/RMCV_Tutorial/tree/main/chapters) | Book text, one folder per part; each has an index.typ with chapter titles and one file per chapter |
| [`examples/`](https://github.com/Aurora-UJS/RMCV_Tutorial/tree/main/examples) | Not described in the README; the name suggests example material |
| `template/template.typ` | Global layout: fonts, page setup, code block style, theorem environments |
| [`fonts/`](https://github.com/Aurora-UJS/RMCV_Tutorial/tree/main/fonts) | Bundled Fira Mono font |
| `web/index.html` | Online reader page based on pdf.js |
| `.github/workflows/deploy-pages.yml` | CI job that compiles the PDF and publishes it to GitHub Pages |

## Good to know

- The README is in Chinese, the body font is a Chinese one, and no English edition is mentioned. Expect to need translation; the Typst source files are plain text, which makes that easier than working from the PDF.
- The six parts are: development basics, math theory, practical techniques, RoboMaster applications, advanced topics, and open-source project analysis. The README names Linux and toolchain basics as the starting point.
- The README does not list individual chapters, page count, or which parts are finished. Check the table of contents in the PDF before planning a course around it.
- The project treats the CI-built PDF on GitHub Pages as the official release. The main.pdf in the repository may differ from it.
- Typeface selection depends on the Typst version and installed fonts. To match the official PDF, use the Typst version pinned in the CI workflow and install all listed fonts.
- To add a chapter, put a `==` title and an `#include` in that part's index.typ, then start headings inside the chapter file at `===`.
- The book text is licensed under GPL-3.0. The bundled Fira Mono font is under SIL OFL 1.1, with its own license file.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
