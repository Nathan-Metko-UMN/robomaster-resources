# Source-code review of T-DT sentry navigation and TCR radio radar station (RM2026)

<!-- source: https://github.com/MIEOEMI/rm-radar-sentry-analysis -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Nine AI-written Chinese reports reviewing the source code of T-DT's RM2026 sentry navigation planner and TCR's RM2026 radio radar station, with adoption and license notes. -->

Nine AI-written reports in Chinese that review two open-source RM2026 projects: T-DT's sentry navigation planner (tdt-nav-kit, Northeastern University, China) and TCR's radar station (Xiamen University Tan Kah Kee College). Text only, no code. Published by GitHub user MIEOEMI; the team is not named.

[Repository](https://github.com/MIEOEMI/rm-radar-sentry-analysis) · 2026 · license: CC BY 4.0 · last change 2026-11-13

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/MIEOEMI/rm-radar-sentry-analysis/blob/main/README.md) | Scope, report index, method, AI models used, and stated limits |
| [`reports/`](https://github.com/MIEOEMI/rm-radar-sentry-analysis/tree/main/reports) | All nine reports, numbered 00 to 08 |
| reports/ (file 00) | Combined report: conclusions by topic, re-check of points where the models disagreed (section 5), final recommendations. Read first |
| reports/ (file 01) | T-DT planner front end: YAstar, KinodynamicAstar, main |
| reports/ (file 02) | T-DT planner back end: MinimumSnap, the OSQP solver, SFC |
| reports/ (file 03) | TCR radio protocol, access codes, soft-decision decoding |
| reports/ (file 04) | TCR fusion input, state machine, hardware parameters |
| reports/ (file 05) | License chain and compliance review of the analyzed projects |
| reports/ (file 06) | Which parts to adopt, plus cross-checking for errors |
| reports/ (files 07 and 08) | Baseline full-stack read-throughs: 07 for T-DT, 08 for TCR |

## Good to know

- Nothing here can be built or run. The code is in the two reviewed repositories: github.com/T-DT-Algorithm-2026/tdt-nav-kit and github.com/coach114514/TCR-RM2026-Radar-OpenSource.
- The reports were produced by AI models: DeepSeek-V4.1-Flash (4 groups), GLM-5.3 (1), Qwen3.8-Max (1, cross-reference) and hy4free (2, baseline). Check a claim against the source before relying on it.
- Each conclusion is meant to cite a file and line number. Points the models agreed on were accepted; disagreements were checked again in the source. No reviewed commit is given in the README, so line numbers may not match newer upstream code.
- Timing, accuracy and match results are quoted from the upstream READMEs and technical reports and were not reproduced. The only local checks were the CRC check values and 9 unit tests in report 03, which the author says passed.
- The README lists tdt-nav-kit as MIT and the TCR repository as mixed license. The license review used text in the reviewed repositories, such as `NOTICE.md`, and did not check online whether a LICENSE file was added later.
- The README states CC BY 4.0 for the analysis text, although GitHub shows no license for this repository. That license does not cover the T-DT or TCR code.
- The README gives topics but not the findings or the final recommendations. Those are in the Chinese reports, which were not read for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
