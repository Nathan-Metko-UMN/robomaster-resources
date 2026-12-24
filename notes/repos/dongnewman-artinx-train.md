# ARTINX_Train: embedded control course, ARTINX (SUSTech), 2027 season

<!-- source: https://github.com/dongnewman/ARTINX_Train -->
<!-- section: team-admin/training -->
<!-- about: ARTINX's 2027 embedded control course in Chinese: 16 lessons with notes and offline interactive HTML slides, from C and PID to wiring, debugging and whole-robot tuning. -->

A 16-lesson training course for embedded control recruits by team ARTINX of Southern University of Science and Technology. Each lesson has written notes and an interactive HTML slide deck. Parts 1 and 2 are listed in full; part 3, long-term topics, is still to be written.

[Repository](https://github.com/dongnewman/ARTINX_Train) · HTML · ARTINX (Southern University of Science and Technology) · 2027 · license: not stated · last change 2026-09-08

## What you need

- A web browser for the slide decks, which work offline
- A Markdown reader for the lesson notes
- The README does not name the board, motors or toolchain used in the exercises

## Build and run

1. Clone the repository: `git clone https://github.com/dongnewman/ARTINX_Train`
2. Open `README.md` and use its two lesson tables, which link to the notes and slides of every lesson.
3. Read the Markdown notes in a lesson folder: concepts, hands-on practice, common problems, a self-test with answers, and further links.
4. Double-click the HTML file in the same folder to present the slides. Left and right arrow keys change slides, F is full screen, ? shows help.
5. Work through lessons 1.1 to 1.7 before 2.1 to 2.9. The team runs part 1 from freshman orientation week until before the National Day holiday (1 October), and part 2 from after the holiday to mid-November.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/dongnewman/ARTINX_Train/blob/main/README.md) | Course goal, how to use the files, and linked tables of all 16 lessons |
| Pre-joining training folder (Chinese name), 1.1 to 1.3 | Environment setup, introduction to C, first look at microcontrollers |
| Pre-joining training folder, 1.4 to 1.5 | Motors and basic control, PID and closed-loop control |
| Pre-joining training folder, 1.6 to 1.7 | Git and AI tools, then a combined entry assignment |
| Post-joining training folder (Chinese name), 2.1 to 2.2 | Rules study and requirements analysis, referee system and robot devices |
| Post-joining training folder, 2.3 to 2.5 | Embedded software architecture, kinematics and coordinate frames, PID with feedforward |
| Post-joining training folder, 2.6 to 2.7 | Robot wiring and communication, debugging and fault finding |
| Post-joining training folder, 2.8 to 2.9 | Whole-robot tuning, reliability and fault handling |
| Markdown file at top level starting with 27 | Draft outline of the 2027 embedded control course |
| PowerPoint file at top level | Team slide template that the HTML decks follow in style |

## Good to know

- This is teaching material. The README and top-level file list show no robot firmware project.
- The README and the lesson file names are in Chinese, and no English version is mentioned. Expect to translate the notes and slides.
- The slides contain interactive demos such as sliders and clickable cards, so translating them means editing HTML, not only text.
- Part 3 is planned only: referee system in depth, operator UI, power limit control, advanced motion control, robot arms, deeper embedded topics and engineering tools. The team plans to add these while developing its new robots.
- The team defines the embedded control role as integrating mechanics, vision and whole-robot control, with clear requirements, stable systems and traceable faults, not only writing code.
- The README says all external links were checked by hand and exist.
- No license is stated, so reuse terms are unknown. Ask the authors before redistributing translated lessons.
- This note is based on the README and top-level file list. The lesson contents were not read, so their depth and accuracy are unchecked.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
