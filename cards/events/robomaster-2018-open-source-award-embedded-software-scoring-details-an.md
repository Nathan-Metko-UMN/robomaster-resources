# RoboMaster 2018 Open-Source Award: Embedded Software Scoring Details and Judge Comments

<!-- source: https://bbs.robomaster.com/article/4858 -->
<!-- section: events/awards -->
<!-- about: Organizer scoring rules, ranking and judge feedback for the four embedded software entries in the RoboMaster 2018 open-source award, including UIUC's top-ranked firmware. -->

Scoring sheet and judge feedback from the RoboMaster organizers for the four embedded software entries in the 2018 open-source award, dated 2018-09-30. It is old: this was the award's first year, so check current criteria and prize amounts before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201809/30/224857fqeqxvmufuvmkkxf.attach/RoboMaster%202018%E6%8A%80%E6%9C%AF%E5%BC%80%E6%BA%90%E5%A5%96%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%AE%97%E6%B3%95%E6%96%B9%E5%90%91%E8%AF%84%E5%A5%96%E6%98%8E%E7%BB%86.pdf) · [Forum post](https://bbs.robomaster.com/article/4858) · 11 pages · RoboMaster Organizing Committee (DJI) · 2018

## Key points

- Entries were scored out of 21: 6 points for basic format and 15 for content, with 5 each for technical difficulty, usefulness to other teams, and innovation.
- The format points covered a GitHub repo (0.5), a README (0.5), README content such as architecture, build method, dependencies and environment (up to 3), an open-source license (0.5), clear file names (1) and a RoboMaster forum post (0.5).
- Pre-tax prizes by score: first, above 19, 100,000 yuan; second, above 17 up to 19, 50,000 yuan; third, above 14 up to 17, 30,000 yuan; merit, above 11 up to 14, 10,000 yuan. Only the top entry scored high enough for any tier.
- Illinois (UIUC, team iRM) ranked first with its robot control firmware. The ranking table says 14.5 but the detail section says 15 (6 format + 9 content); both fall in the third-prize range.
- Judges praised the iRM code for separating low-level and upper layers so one control codebase runs on two boards, for a CMake build with no IDE dependency, for its debug data output, and for comments on nearly every function and struct. They found little that was new in function.
- Dalian Jiaotong University (TOE) scored 10 for hero chassis power control that needs no external circuit, which judges saw as useful for low-budget teams. It lost points for a messy README, no build or environment notes, and no license.
- Judges faulted TOE for not deriving its key rule, that the total output of the four motors equals the square of the remaining energy. They said the harder problems are using power efficiently and splitting it sensibly among the four motors.
- Xidian University (IRobot) scored 9 for a LabVIEW desktop tuning program. Judges wanted documentation for its many on-screen parameters and suggested making it extensible, with matching debug hardware.
- Northeast Forestry University (Ares) released code for all its robots but scored 3.5. Its README was one sentence, so judges could not rate difficulty or innovation. It also lost the file-name point for unclear pinyin folder names.
- Judges ranked reusability ahead of development difficulty and said most entries lacked detailed documents and code comments. They asked future entries for more tuning interfaces, PC-based tuning, cheap and reliable wireless flashing and debugging, and trials of new sensors.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Judges' overall comments and what they want from future entries |
| 3-4 | Scoring criteria, prize tiers and final ranking |
| 4-6 | UIUC iRM: embedded control firmware |
| 6-8 | Dalian Jiaotong TOE: hero chassis power control |
| 8-10 | Xidian IRobot: LabVIEW tuning program |
| 10-11 | Northeast Forestry Ares: code for all robots |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
