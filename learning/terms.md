<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Terms and translation help

[Home](../README.md) › [Learning paths](README.md) · 11 links

Chinese RoboMaster sources use game words that general translators often miss. These links help you match them to English: robot types such as infantry, hero, engineer and sentry, field parts, and values tracked by the referee system (the official electronics and software that enforce the rules), such as barrel heat. Choose one English name per term and keep it across your team's notes and code. Field names change between seasons, so check older lists against the official 2027 RMUC and RMUL manuals, which exist in English.

## Open first

1. **[Chinese-English table of common RoboMaster terms (2019)](https://robomaster-oss.github.io/rmoss_tutorials/developer_guides/rm_terms.md)** `EN`: Short Chinese-English tables of robots, game terms and code abbreviations. Start here if you read no Chinese; field names are from 2019.
2. **[Arena-1 glossary: match, field and strategy terms in plain Chinese (2027 rules)](https://rm-arena.github.io/Arena-1/guide/glossary)**: One-line explanations of 2027 game terms, in Chinese. For rules readers; some notes describe the Arena-1 simulator, not the real game. ([Repo notes: Arena-1](../notes/repos/rm-arena-arena-1.md) · [Code tour: Arena-1](../notes/code-tours/rm-arena-arena-1.md))
3. **[Chinese-English translation skill for AI assistants with a RoboMaster glossary](https://github.com/CompPsyUnion/translate-skill)** `EN`: Translation skill and copy-paste prompt for AI assistants, with a RoboMaster term file. For anyone translating Chinese documents. ([Repo notes](../notes/repos/comppsyunion-translate-skill.md))
4. **[RM Translations: RoboMaster term map on Notion](https://app.notion.com/p/rm-translations-320ea4cb0e8880528ea2e97f927e5209)** `EN`: Notion map of RoboMaster terms in both languages. A second source when the 2019 tables lack a word.
5. **[RoboGrinder embedded manual (English) and STM32 VS Code setup guide](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme)** `EN`: English STM32 setup guide for VS Code and an embedded robot manual from Virginia Tech. For new embedded members; not a word list.

## Read and compare

- Chinese search terms: 裁判系统 (referee system (official electronics and software that enforce the rules)) · 枪口热量 (barrel heat (value that rises with each shot and limits how fast a robot can fire)) · 允许发弹量 (projectile allowance (shots the referee system lets a robot fire)) · 缓冲能量 (buffer energy (small reserve used up when the chassis exceeds its power limit)) · 规则手册 (rules manual) · 参赛手册 (participant manual) · 步兵机器人 (infantry robot) · 工程机器人 (engineer robot)

Jump to: [Term lists and translation tools](#term-lists-and-translation-tools) (6) · [Manuals and rules in English](#manuals-and-rules-in-english) (2) · [Venue wording and team names](#venue-wording-and-team-names) (2) · [More links](#more-links) (1)

## Term lists and translation tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Chinese-English table of common RoboMaster terms (2019)](https://robomaster-oss.github.io/rmoss_tutorials/developer_guides/rm_terms.md) `EN` | article | Short lookup tables pairing Chinese terms with English names and code abbreviations. Covers robot types and ID numbers, game terms such as barrel heat and buffer energy, field parts and robot parts. Field names date from 2019. | RoboMaster OSS (RMOSS) · 2019 | [RMOSS docs home](https://robomaster-oss.github.io/rmoss_tutorials/) |
| [Arena-1 glossary: match, field and strategy terms in plain Chinese (2027 rules)](https://rm-arena.github.io/Arena-1/guide/glossary) | wiki | One-line explanations of terms used in the 2027 game, such as control points, buff cards, the fortress, tech core assembly, heat and weakened state. Written for the Arena-1 simulator, so some notes describe its version of the rules. | RM-Arena · 2027 | [Repo notes: Arena-1](../notes/repos/rm-arena-arena-1.md) · [Code tour: Arena-1](../notes/code-tours/rm-arena-arena-1.md) · [Illustrated 2027 RMUC rules](https://rm-arena.github.io/Arena-1/guide/rules-2027) · [2027 vs 2026 season comparison](https://rm-arena.github.io/Arena-1/guide/seasons) · [Source repo](https://github.com/RM-Arena/Arena-1) |
| [Chinese-English translation skill for AI assistants with a RoboMaster glossary](https://github.com/CompPsyUnion/translate-skill) `EN` | tool | Agent skill for Claude Code or Cursor, plus a copy-paste prompt for other chatbots. Translates both ways and keeps code and links intact. glossary_aim.csv maps RoboMaster terms: robot classes, field elements, referee system, match stages. | Computer Psycho Union (University of Nottingham Ningbo China) · MIT | [Repo notes](../notes/repos/comppsyunion-translate-skill.md) |
| [RM Translations: RoboMaster term map on Notion](https://app.notion.com/p/rm-translations-320ea4cb0e8880528ea2e97f927e5209) `EN` | wiki | Notion page that maps RoboMaster terms for translation. The RMSearch project credits it in its README. |  | Needs a browser with JavaScript; contents not checked |
| [Japanese RoboMaster viewer's guide and unofficial glossary](https://note.com/trickdream/m/md2d5f4b8f9c2) | article | Two Japanese note.com articles from about 2019: a guide to watching RoboMaster matches and an attempt to standardize unofficial RoboMaster terms. Game details are dated. |  |  |
| [Topic list of 170 basic robotics terms from RoboMaster](https://bbs.robomaster.com/article/4038) | article | Organizer's 2018 call for short beginner-friendly explanations of robotics terms. Submissions closed in April 2018, but the attached spreadsheet still lists the terms in three topic levels. The finished explanations are not included. | 2018 |  |

## Manuals and rules in English

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RoboGrinder embedded manual (English) and STM32 VS Code setup guide](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme) `EN` | manual | Markdown guide to setting up an STM32 development environment in VS Code, plus a separate embedded robot manual file. JLinkARM.dll is included; the other installers come from the web or the team's Google Drive. | RoboGrinder (Virginia Tech) | [Embedded robot manual](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md) · [VS Code STM32 environment setup](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embed-envir-setup.md) |
| [RM2016 rules, unofficial English draft of chapters 1 and 2](https://bbs.robomaster.com/article/1068) `EN` | rules | English PDF of the first two chapters of the RM2016 rules, translated by a forum user for a team meeting. First draft, not official, and the later chapters are not included. | 2016 | [RM2016 rules English first draft (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/10/011845hdse63d05xr6a67e.attach/RoboMasters2016InternationalCompetitionRulefirstdraft.docx.pdf) |

## Venue wording and team names

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [How to read the venue section of the 2027 participant manual](https://bbs.robomaster.com/wiki/103459077/2256293) | article | Guide to reading the venue section of the participant manual: exact area names that are easily confused, separate entry and exit routes, and restricted passages. Suggests a team briefing and printed maps before the event. | DJI RoboMaster (official) · 2027 |  |
| [RM2019 single-event entry lists with school and team names](https://bbs.robomaster.com/article/5402) `EN` | report | Official entry lists for four 2019 skill events: infantry racing and smart shooting (81 teams), hero long-range shooting (83), engineer island climbing and ammo pickup (87), infantry duel (66). Schools are named in Chinese and English. | 2019 |  |

## More links

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Game Manual 0: robot building handbook from the FTC community](https://gm0.org/en/latest/) `EN` | wiki | Handbook for FIRST Tech Challenge teams. Covers drivetrains, power transmission, linear motion, turrets, materials, machining, wiring, motors, odometry and team organization, with glossaries for each area. |  | [Common mechanisms](https://gm0.org/en/latest/docs/common-mechanisms/index.html) · [Custom manufacturing](https://gm0.org/en/latest/docs/custom-manufacturing/index.html) · [Wiring guide](https://gm0.org/en/latest/docs/power-and-electronics/wiring.html) · [Design glossary](https://gm0.org/en/latest/docs/design-skills/design-glossary.html) |
