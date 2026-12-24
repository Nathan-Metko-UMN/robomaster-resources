# DreamTeam (North China University of Technology) C/C++ code style guide for new members

<!-- source: https://bbs.robomaster.com/article/857264 -->
<!-- section: embedded/tutorials -->
<!-- about: Short C/C++ style guide for new team programmers: layout, comments, naming, function design and readability, with good and bad examples. -->

An 8-page C/C++ style guide that the DreamTeam team at North China University of Technology gives its new programmers. It was posted in November 2025 as part of the team's open-source embedded control training set, which runs three months from zero to chassis control.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbf4eb3ba24d4cffa45328434280a15c1763883490819/IFR%E6%96%B0%E7%94%9F%E4%BB%A3%E7%A0%81%E8%A7%84%E8%8C%83.pdf) · [Forum post](https://bbs.robomaster.com/article/857264) · 8 pages · DreamTeam, North China University of Technology · 2026

## Key points

- Layout: indent by one tab, write one statement per line, leave a blank line between functions and separate blocks, and keep lines under about 80 characters.
- Braces: the embedded control group must put each opening brace on its own line, to match the vendor libraries it uses. The perception group may choose its own brace style.
- Comments: the guide asks for effective comments on at least 20% of the source, and a comment block above every function giving purpose, parameters, return value and a summary.
- A worked example documents a 13-parameter function for drawing referee system UI graphics. It lists the codes for operation, shape, layer and color, puts 0 degrees at 12 o'clock, and sets the screen from (0,0) bottom left to (1920,1080) top right.
- Comments go above or to the right of the code they describe, never below it. They must be updated with the code and deleted once they no longer apply. Chinese is preferred unless the writer's English is fluent.
- Names: no single-character names except loop counters such as i and j, and even flags need a real name. Common short forms such as tmp, flg, stat, inc and msg are fine; unusual ones need a comment.
- Functions: each does one job, has a verb-object name and takes few parameters. A small, unclear helper with only one caller should be merged into that caller.
- Readability: replace bare state numbers with macros or enums, and split clever one-line pointer expressions into plain steps. The team is relaxed about the macro rule as long as the code is easy to follow.
- The basic requirements are mandatory for new members. The rest is offered as reference, and members may use another style if it reads better.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Layout, braces, spacing and line length |
| 3-5 | Comment rules and function header templates |
| 3-4 | Commented example: referee UI graphics function |
| 6 | Variable naming and abbreviations |
| 7 | Function design |
| 7-8 | Readability: named constants, simple expressions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
