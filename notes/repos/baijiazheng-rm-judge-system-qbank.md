# Referee system basic test question bank: 49 questions with answers, 2027 season

<!-- source: https://github.com/baijiazheng/rm-judge-system-qbank -->
<!-- section: rules/referee-system -->
<!-- about: Question bank for the 2027 referee system basic test: 49 questions with answers, 42 with official explanations, as a searchable HTML page, XLSX, JSON and DOCX, in Chinese. -->

A study set for the official online referee system basic test that RoboMaster teams must pass. It holds 49 questions with answers, 42 of them with official explanations, plus a searchable web page. Compiled by one student, Bai Jiazheng; the team is not named. It contains no robot code.

[Repository](https://github.com/baijiazheng/rm-judge-system-qbank) · HTML · 2027 · license: not stated · last change 2026-12-11

## What you need

- A web browser for the HTML page
- A spreadsheet program for the XLSX table
- A word processor for the DOCX paper
- A translation tool if you do not read Chinese; no English version is listed

## Build and run

1. Download the repository and double-click the only `.html` file in the top level. The README describes no installation or server.
2. Type the first few characters of a question to search, or use the filters. Correct options are marked green.
3. Use the XLSX file to see all 49 questions as a table with answer, explanation and source.
4. To add a question, add a row to the XLSX with answer, explanation and source, then export the JSON again and refresh the page. The export command is not given.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/baijiazheng/rm-judge-system-qbank/blob/main/README.md) | Sources of the questions, common trick patterns, test limits, list of official reference documents |
| HTML file (Chinese file name) | Searchable, filterable question page; the author recommends starting here |
| XLSX file (name starts with RMUL) | Table of 49 questions with answers, explanations and sources |
| DOCX file (name starts with RMUL_2026) | Official combined paper with answers, 48 questions |
| JSON file (Chinese file name) | Data source for the web page |

## Good to know

- 48 questions come from an official combined paper merging 2026 and 2027 material without duplicates. One more was met by the author in the test. 7 questions have an answer but no explanation.
- The bank does not cover the whole test. The author estimates 26 to 30 of the 35 test questions are in it, and 5 to 9 are not, so the rules still need to be read.
- Reported results: the author scored 26/35 without preparation on 2026-12-09. After the bank was compiled, all 5 team members reportedly scored 35/35.
- Q42, on precautions when installing the onboard referee system modules: the official explanation says A, B, D, but the author reports that the test accepts A, B, C, D, checked by 5 team members.
- The test allows at most 4 attempts per hour on the same phone or computer.
- Tricks: swapped module names, wrong day counts (acceptance is within 7 days, not 10), unofficial download sources. "All" can be true: all ground robots need a supercapacitor management module, even without capacitors (rule S158).
- The author could not find four official documents: competition engine networking, loan application, material purchasing and Q&A channels. Answers to Q22 (returns) and Q27 (competition engine) are less certain.
- The JSON export step is unfinished: the README shows a placeholder command and points to `docs/update.md`, which it says is not written yet.
- No license is stated. The official manuals used as references are not all included because the PDFs are large; no PDF appears in the file list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
