# TARS Go 2026 season quality management guide: design reviews, testing, code freeze

<!-- source: https://bbs.robomaster.com/wiki//1297508 -->
<!-- section: team-admin/project-management -->
<!-- about: TARS Go's 2026 quality plan: concept approval, two-week code freeze, test checklist, fault definitions and reliability targets, with candid lessons from past failures. -->

Internal quality management plan (version 1.0, issued 18 August, to be refined) by team TARS Go for the 2026 season. It reviews which quality rules the team broke in the previous season, then sets roles, a plan-do-check process and minimum reliability targets.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fa695321359c4da48828434a6b8557921764148723580/2026Tars-go%E8%B5%9B%E5%AD%A3%E8%B4%A8%E9%87%8F%E7%AE%A1%E7%90%86%E6%8C%87%E5%AF%BC%E6%80%9D%E6%83%B3.docx) · [Forum post](https://bbs.robomaster.com/wiki//1297508) · TARS Go · 2026

## Key points

- Every robot concept needs agreement from the adviser, captain, project manager and supervising teacher. One objection sends it back to discussion, and risky concepts are rejected.
- Code freezes at least two weeks before a competition. Before 2023, embedded control got about 10 days and vision one week, so code went untested, robots failed on the field and the team went out at regionals every year.
- No new robots may compete after regionals, and no major mechanical changes are allowed. In 2024 the team's best embedded and mechanical members built a swerve infantry after regionals and had no time to iterate or test it.
- The review process paid off once: the adviser judged the drone's three-axis gimbal very risky after drawings were done, so the team switched to two axes. This cost time, but the drone was basically ready to compete.
- The team admits it mostly failed its other three rules (full testing, code freeze, no late mechanical changes), with only the hero and sentry as exceptions.
- Dart and engineer concepts skipped proper review because the team trusted a good attitude or a senior member. The dart structure was never validated, it was not finished all season, and its main lead left in May.
- Tests were too ideal: the hero always fired from a fixed spot, never right after driving into position as in a match. Fatigue testing was too short to reveal wires that break from bending, and the drone crew did not know the NUC power joint had been resoldered.
- The test checklist covers strength, vibration, short-circuit protection, EMC, UI status, shooting accuracy and ore pickup time. It adds heat, humidity, a 2-hour continuous run, remote links from a closed operator room, and matches against other schools.
- A fatal fault is a robot immobile or dead for over 30 s, a main function lost, or a rule-breaking hardware fault. A serious fault is auto-aim recognition below 60%, speed down more than 30%, or an off-field repair over 2 min.
- Trial targets, last season to next: fatal faults per match 0.8 to 0.5 (limit 1), serious faults 2.3 to 1.5 (limit 2), test failure rate 7.2% to 5% (limit 8%), rework from design changes 15% to 10% (limit 20%), mean fix time 8 h to 4 h (limit 12 h). The team says the figures are not yet accurate.
- Problems go into a log graded fatal, serious or minor, with root cause analysis, then into a Feishu knowledge base for the next team. Mechanical designs must be backed by simulation; code is managed in Git.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
