# Quality management system for the 2027 season, TARS Go

<!-- source: https://bbs.robomaster.com/wiki//1974237 -->
<!-- section: team-admin/project-management -->
<!-- about: TARS Go's 2027 quality plan: team roles, design standards, test types, problem-closing targets, a 2-week design freeze and a searchable lessons log. -->

A short internal process document from team TARS Go, dated November 2026, setting out how the team will plan, build, test and freeze its robots in the 2027 season. It is a plan, so it has no test results or finished templates.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4c4437ca55614c358ff1bfa41ca87ab41794844055285/%E8%B4%A8%E9%87%8F%E7%AE%A1%E7%90%86%E4%BD%93%E7%B3%BB.docx) · [Forum post](https://bbs.robomaster.com/wiki//1974237) · TARS Go · 2027

## Key points

- The team treats stability as its main competitive strength. Each robot type should get a stated minimum quality target, and faults often seen at matches, such as unreliable data cables, are to be solved at the design stage.
- Work follows a plan, do, check loop. Each robot starts with a functional requirements document covering functions, firing speed, travel speed, impact resistance, failure rate and structural strength, with strength backed by simulation.
- Designs must pass reviews of function, structure and algorithm flow before building. Simulation is mandatory for mechanical structures.
- Quality roles are split among the captain with the project manager, the technical group leads, a test lead who plans and reports tests, and a document keeper who handles versions and archives in Feishu (an online workspace).
- Three written standards are planned: mechanical (materials, fits, threads, anti-loosening), embedded control (PCB layout, cable labels, power redundancy) and software (comments, exception handling). Mechanical files are shared on a NAS, the rest in Git.
- The team admits that last season had too little testing, loose procedures and poor records. The new target is 100% of test records stored in Feishu, with emphasis on photos, video and logs.
- General tests to copy: strength, vibration, assembly accuracy, start-up current, communication packet loss, remote control packet loss inside a closed operator room, and long high-load runs.
- Function tests are set per robot type: shooting accuracy, movement control, automatic recognition, and arm load and positioning accuracy. Simulated matches on the team's own server and friendly matches against other schools follow.
- Problems go in a log graded fatal, serious or general, with root cause analysis. Targets are 100% of fatal and at least 80% of serious problems closed, and an owner named within 48 hours when responsibility is unclear.
- The final design is frozen at least 2 weeks before the competition, with no disruptive changes afterwards. Drawings, parts lists, schematics, PCB files, source code and test reports are then archived.
- Lessons for the next team are filed by robot type, problem type, symptom, root cause, fix, verification and linked documents, so they can be searched.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
